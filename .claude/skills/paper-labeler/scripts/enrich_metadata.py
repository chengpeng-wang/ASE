#!/usr/bin/env python3
"""
Check and repair paper metadata in data/labeldata/labeldata.json.

Every entry should carry: title, author, venue, year, url, abstract, type, labels.
This script

  1. back-fills author and key (ACL Anthology id) from the raw proceedings in
     data/rawdata/ (ACL/EMNLP/NAACL and NDSS listing pages carry author lists);
  2. fetches what the raw files lack from the web, when the network allows it:
       - arXiv entries: title, authors, abstract (export.arxiv.org API)
       - NDSS entries: full title, authors, abstract (paper page)
  3. aligns `year` with the year in `venue` and fills a missing `type`;
  4. merges duplicate entries (same normalized title, or a truncated NDSS title
     that is a prefix of the full one), keeping the richer record;
  5. prints a report of what is still missing, and of suspected duplicates whose
     titles differ (same URL or very similar abstract) for manual review.

Usage:
    python .claude/skills/paper-labeler/scripts/enrich_metadata.py            # repair and write
    python .claude/skills/paper-labeler/scripts/enrich_metadata.py --check    # report only
    python .claude/skills/paper-labeler/scripts/enrich_metadata.py --offline  # no web requests
"""

import argparse
import glob
import html
import json
import math
import os
import re
import sys
import time
import urllib.request
import xml.etree.ElementTree as ET
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from extract_papers import parse_acl_html, parse_ndss_html, _ndss_authors  # noqa: E402

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))))
DATA_PATH = os.path.join(REPO_ROOT, "data", "labeldata", "labeldata.json")
RAW_DIR = os.path.join(REPO_ROOT, "data", "rawdata")

REQUIRED = ["title", "author", "venue", "year", "url", "abstract", "type", "labels"]
UA = "ASE-paper-database/1.0 (metadata maintenance script)"


def norm(s):
    return re.sub(r"[^a-z0-9]", "", (s or "").lower())


def venue_year(venue):
    m = re.search(r"(\d{4})$", venue or "")
    return m.group(1) if m else ""


def get(url, timeout=30):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read().decode("utf-8", errors="replace")


# ---------------------------------------------------------------- raw files

def raw_index():
    """venue label -> {normalized title: extracted entry} for every HTML proceedings file."""
    index = {}
    for path in sorted(glob.glob(os.path.join(RAW_DIR, "*", "*.html"))):
        label = os.path.basename(path)[:-5]
        try:
            with open(path, errors="ignore") as f:
                head = f.read(4096)
            parsed = parse_ndss_html(path) if "ndss" in head.lower() or label.startswith("NDSS") else parse_acl_html(path)
        except Exception as e:  # keep going on a malformed file
            print(f"  warn: cannot parse {path}: {e}", file=sys.stderr)
            continue
        index[label] = {norm(t): e for t, e in parsed.items()}
    return index


def backfill_from_raw(data, index, log):
    for title, e in data.items():
        table = index.get(e.get("venue", "")) or index.get(e.get("booktitle", ""))
        if not table:
            continue
        src = table.get(norm(title))
        if src is None:
            continue
        for field in ("author", "key"):
            if not e.get(field) and src.get(field):
                e[field] = src[field]
                log.append(f"{field} from raw: {title[:70]}")


# ---------------------------------------------------------------- web

def arxiv_id(url):
    m = re.search(r"arxiv\.org/(?:abs|pdf)/([0-9]{4}\.[0-9]{4,5})", url or "")
    return m.group(1) if m else None


def fetch_arxiv(ids):
    out = {}
    ns = {"a": "http://www.w3.org/2005/Atom"}
    for i in range(0, len(ids), 50):
        chunk = ids[i:i + 50]
        xml = get("https://export.arxiv.org/api/query?max_results=100&id_list=" + ",".join(chunk))
        root = ET.fromstring(xml)
        for entry in root.findall("a:entry", ns):
            aid = re.sub(r"v\d+$", "", entry.find("a:id", ns).text.rsplit("/", 1)[-1])
            out[aid] = {
                "title": " ".join(entry.find("a:title", ns).text.split()),
                "author": " and ".join(a.find("a:name", ns).text.strip() for a in entry.findall("a:author", ns)),
                "abstract": " ".join(entry.find("a:summary", ns).text.split()),
            }
        time.sleep(3)  # arXiv API etiquette
    return out


def fetch_ndss(url):
    page = get(url)
    title = re.search(r"<h1[^>]*>(.*?)</h1>", page, re.DOTALL)
    paras = re.findall(r"<p[^>]*>(.*?)</p>", page.split("paper-data", 1)[-1], re.DOTALL)
    paras = [html.unescape(re.sub(r"<[^>]+>", "", p)).strip() for p in paras]
    paras = [p for p in paras if p]
    if not paras:
        return {}
    return {
        "title": html.unescape(re.sub(r"<[^>]+>", "", title.group(1))).strip() if title else "",
        "author": _ndss_authors(paras[0]),
        "abstract": " ".join(" ".join(p.split()) for p in paras[1:] if len(p) > 80),
    }


def backfill_from_web(data, log):
    need_arxiv = {arxiv_id(e.get("url")): t for t, e in data.items()
                  if arxiv_id(e.get("url")) and (not e.get("abstract") or not e.get("author"))}
    if need_arxiv:
        try:
            got = fetch_arxiv(sorted(need_arxiv))
        except Exception as ex:
            print(f"  warn: arXiv not reachable ({ex}); skipping", file=sys.stderr)
            got = {}
        for aid, meta in got.items():
            e = data[need_arxiv[aid]]
            for field in ("author", "abstract"):
                if not e.get(field) and meta.get(field):
                    e[field] = meta[field]
                    log.append(f"{field} from arXiv {aid}")

    for t, e in data.items():
        if "ndss-symposium.org/ndss-paper/" not in (e.get("url") or ""):
            continue
        if e.get("author") and e.get("abstract") and not t.endswith("..."):
            continue
        try:
            meta = fetch_ndss(e["url"])
        except Exception as ex:
            print(f"  warn: NDSS page not reachable ({ex}); skipping the rest", file=sys.stderr)
            break
        for field in ("author", "abstract"):
            if not e.get(field) and meta.get(field):
                e[field] = meta[field]
                log.append(f"{field} from NDSS page: {t[:60]}")
        if meta.get("title") and norm(meta["title"]).startswith(norm(t)) and norm(meta["title"]) != norm(t):
            e["full_title"] = meta["title"]  # renamed in fix_titles()
        time.sleep(1)


# ---------------------------------------------------------------- cleanup

def score(e):
    """How complete a record is; used to pick the survivor among duplicates."""
    s = sum(1 for f in REQUIRED if e.get(f))
    s += 2 if not e.get("venue", "").startswith("arXiv") else 0  # prefer the published version
    s += 1 if e.get("title") and e["title"] != e["title"].lower() and not e["title"][1:].islower() else 0
    s += 1 if "doi.org" in (e.get("url") or "") else 0
    s += 1 if e.get("key") else 0
    return s


def merge_into(keep, drop):
    for f, v in drop.items():
        if f == "labels":
            continue
        if not keep.get(f) and v:
            keep[f] = v


def dedupe(data, log):
    groups = {}
    for t in list(data):
        groups.setdefault(norm(re.sub(r"^(poster|demo)\s*:\s*", "", t, flags=re.I)), []).append(t)
    # truncated NDSS listing titles: a title that is a prefix of another title at the same venue
    keys = sorted(groups)
    for i, k in enumerate(keys):
        if len(k) < 25:
            continue
        for k2 in keys[i + 1:i + 4]:
            if k2.startswith(k) and k2 in groups and k in groups:
                v1 = {data[t]["venue"] for t in groups[k]}
                v2 = {data[t]["venue"] for t in groups[k2]}
                if v1 & v2:
                    groups[k2] += groups.pop(k)
                    break
    for titles in groups.values():
        if len(titles) < 2:
            continue
        titles.sort(key=lambda t: (score(data[t]), len(t)), reverse=True)
        keep = titles[0]
        # best-written title: the longest (untruncated), then the one with the most capitals
        best = max(titles, key=lambda t: ("artifact" not in t.lower(), len(norm(t)), sum(c.isupper() for c in t)))
        if re.match(r"^(poster|demo)\s*:", best, re.I):
            best = keep  # keep the published title as is
        for t in titles[1:]:
            merge_into(data[keep], data[t])
            del data[t]
            log.append(f"merged duplicate: '{t[:60]}' -> '{best[:60]}'")
        if best != keep:
            e = data.pop(keep)
            e["title"] = best
            data[best] = e


def fix_titles(data, log):
    for t in list(data):
        full = data[t].pop("full_title", None)
        if full and full not in data:
            e = data.pop(t)
            e["title"] = full
            data[full] = e
            log.append(f"full title: {full[:70]}")


def fix_fields(data, log):
    for t, e in data.items():
        if not e.get("title"):
            e["title"] = t
        y = venue_year(e.get("venue"))
        if y and e.get("year") != y:
            log.append(f"year {e.get('year')} -> {y}: {t[:60]}")
            e["year"] = y
        if not e.get("type"):
            e["type"] = "ARTICLE" if e.get("venue", "").startswith(("arXiv", "TSE", "TOSEM", "TMLR", "TKDD")) else "INPROCEEDINGS"
            log.append(f"type set: {t[:60]}")


def suspected_duplicates(data, threshold=0.35):
    """Pairs that share a URL or have very similar abstracts under different titles.

    Papers are often renamed between the preprint and the published version, so title
    matching alone misses them. Words are weighted by rarity; pairs are only reported.
    """
    titles = list(data)
    words = [set(re.findall(r"[a-z0-9]{3,}", (data[t].get("abstract") or "").lower())) for t in titles]
    freq = Counter(w for ws in words for w in ws)
    weight = {w: math.log(len(titles) / c) for w, c in freq.items()}
    total = [sum(weight[w] for w in ws) for ws in words]
    urls = [arxiv_id(data[t].get("url")) or data[t].get("url") for t in titles]
    pairs = []
    for i in range(len(titles)):
        for j in range(i + 1, len(titles)):
            shared = words[i] & words[j]
            sim = 0.0
            if len(shared) >= 25:
                common = sum(weight[w] for w in shared)
                sim = common / (total[i] + total[j] - common)
            if sim > threshold or (urls[i] and urls[i] == urls[j]):
                pairs.append((sim, titles[i], titles[j]))
    return sorted(pairs, reverse=True)


def report(data):
    missing = {f: [t for t, e in data.items() if not e.get(f)] for f in REQUIRED}
    print(f"{len(data)} papers")
    for f, ts in missing.items():
        if ts:
            print(f"  missing {f}: {len(ts)}")
            for t in ts[:5]:
                print(f"    - {t[:90]}")
    pairs = suspected_duplicates(data)
    if pairs:
        print(f"  suspected duplicates (check by hand): {len(pairs)}")
        for sim, a, b in pairs:
            print(f"    - {sim:.2f} {a[:70]} [{data[a]['venue']}] <> {b[:70]} [{data[b]['venue']}]")
    return sum(len(v) for v in missing.values())


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true", help="only report missing fields")
    ap.add_argument("--offline", action="store_true", help="do not fetch from the web")
    args = ap.parse_args()

    data = json.load(open(DATA_PATH, encoding="utf-8"))
    if args.check:
        sys.exit(1 if report(data) else 0)

    log = []
    backfill_from_raw(data, raw_index(), log)
    if not args.offline:
        backfill_from_web(data, log)
    fix_titles(data, log)
    dedupe(data, log)
    fix_fields(data, log)

    with open(DATA_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
        f.write("\n")
    print(f"{len(log)} changes")
    for line in log:
        if not line.startswith(("author from raw", "key from raw")):
            print("  " + line)
    print(f"  ({sum(1 for l in log if l.startswith(('author from raw', 'key from raw')))} author/key fields back-filled from raw files)")
    report(data)


if __name__ == "__main__":
    main()
