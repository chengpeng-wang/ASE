#!/usr/bin/env python3
"""
Refresh the generated parts of README.md from data/taxonomy.json and
data/labeldata/labeldata.json:

  - the total paper count in the opening paragraph (**N** research papers)
  - the Taxonomy section between <!-- TAXONOMY:START --> and <!-- TAXONOMY:END -->
  - the Tracked Venues section (venue list and per-venue/per-year paper counts)
    between <!-- VENUES:START --> and <!-- VENUES:END -->

Usage:
    python .claude/skills/paper-labeler/scripts/update_readme.py
"""

import json
import os
import re

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))))
README = os.path.join(REPO_ROOT, "README.md")
TAXONOMY_PATH = os.path.join(REPO_ROOT, "data", "taxonomy.json")
DATA_PATH = os.path.join(REPO_ROOT, "data", "labeldata", "labeldata.json")

START, END = "<!-- TAXONOMY:START -->", "<!-- TAXONOMY:END -->"
VSTART, VEND = "<!-- VENUES:START -->", "<!-- VENUES:END -->"
VENUES_PATH = os.path.join(REPO_ROOT, "data", "venues.json")

# Venue tracks shown in the README. Anything else is counted under "Other sources".
TRACKS = [
    ("Software Engineering (SE)", "🔧", ["ICSE", "FSE", "ASE", "ISSTA", "TSE", "TOSEM"]),
    ("Programming Languages (PL)", "🔬", ["PLDI", "OOPSLA", "POPL", "CC", "CAV"]),
    ("Security", "🔒", ["S&P", "USENIXSec", "CCS", "NDSS", "RAID"]),
    ("Natural Language Processing (NLP)", "💬", ["ACL", "EMNLP", "NAACL", "COLM"]),
    ("Machine Learning (ML)", "🧠", ["ICML", "NeurIPS", "ICLR"]),
]
DISPLAY = {"USENIXSec": "USENIX Security"}
BAR = 20

GROUP_BLURB = {
    "Agents for Program Analysis": "LLMs and agents that analyze, verify, test and secure programs. This is the primary focus of the database.",
    "Program Analysis for Agents": "Program-analysis techniques applied to LLM agents: runtime verification, testing, debugging, repair, optimization and security. This is the second focus of the database.",
    "Agents for Software Development": "LLMs and agents that write, transform and maintain software.",
    "AI Foundations": "How agents and code models are built, and the security of the models themselves.",
    "Evaluation": "Benchmarks, empirical and human studies, and surveys.",
    "Program Domains": "An orthogonal dimension: the kind of program a paper targets.",
}


def taxonomy_section(spec, data):
    counts = {}
    for e in data.values():
        for lab in e.get("labels", []):
            counts[lab] = counts.get(lab, 0) + 1
    cats = spec["categories"]
    n_top = len(cats)
    n_sub = sum(len(v["subs"]) for v in cats.values())
    out = [
        f"Papers are classified using a two-level taxonomy with {n_top} top-level categories and {n_sub} "
        "sub-categories (defined in [`data/taxonomy.json`](data/taxonomy.json)). A paper may carry multiple labels. "
        f"The taxonomy is organized into {len(spec['super_groups'])} super-groups and centres on **agentic program "
        "analysis in both directions**: agents that perform program analysis, and program analysis for agents.",
        "",
    ]
    for group, tops in spec["super_groups"]:
        out += [f"### {group}", "", GROUP_BLURB.get(group, ""), "",
                "| Category | Sub-Categories | Papers |", "|----------|---------------|--------|"]
        for top in tops:
            subs = ", ".join(f"{s} ({counts.get(s, 0)})" for s in cats[top]["subs"])
            out.append(f"| **{top}** | {subs} | {counts.get(top, 0)} |")
        out.append("")
    return "\n".join(out).rstrip() + "\n"


def split_venue(v):
    """'EMNLP-findings2024' -> ('EMNLP', '2024'); 'S&P2025' -> ('S&P', '2025')."""
    m = re.match(r"^(.*?)(\d{4})$", v or "")
    if not m:
        return v or "?", ""
    name = re.sub(r"-(main|findings|short|long|demo|industry)$", "", m.group(1), flags=re.I)
    return name, m.group(2)


def year_ranges(years):
    years = sorted(int(y) for y in years)
    out, start, prev = [], None, None
    for y in years:
        if start is None:
            start = prev = y
        elif y == prev + 1:
            prev = y
        else:
            out.append((start, prev))
            start = prev = y
    if start is not None:
        out.append((start, prev))
    return ", ".join(str(a) if a == b else f"{a}--{b}" for a, b in out)


def venues_section(data):
    counts = {}
    for e in data.values():
        name, year = split_venue(e.get("venue"))
        counts.setdefault(name, {}).setdefault(year, 0)
        counts[name][year] += 1
    processed = {}
    if os.path.exists(VENUES_PATH):
        for v in json.load(open(VENUES_PATH, encoding="utf-8")):
            name, year = split_venue(v)
            processed.setdefault(name, set()).add(year)
    tracked = {v for _, _, vs in TRACKS for v in vs}
    all_years = sorted({y for e in data.values() for y in [split_venue(e.get("venue"))[1]] if y})

    out = [
        f"Papers are **systematically** collected from the full proceedings of the tracked venues listed below "
        f"(years whose proceedings have been processed). The database also includes selected papers from other venues, "
        f"industry reports and arXiv preprints on a best-effort basis. Covered years: {all_years[0]}–{all_years[-1]}.",
        "",
        "Tracked venues (processed proceedings):",
        "",
    ]
    for track, _, venues in TRACKS:
        items = [f"{DISPLAY.get(v, v)} ({year_ranges(processed[v])})" for v in venues if processed.get(v)]
        if items:
            out.append(f"- **{track}**: " + ", ".join(items))
    out += ["", "### Paper Counts by Venue", "",
            "> Bars are scaled within each track. Counts include every paper in the database for that venue and year.", ""]

    for track, icon, venues in TRACKS:
        rows = [v for v in venues if v in counts]
        if not rows:
            continue
        years = sorted({y for v in rows for y in counts[v] if y})
        peak = max(counts[v].get(y, 0) for v in rows for y in years) or 1
        out += [f"#### {icon} {track}", "",
                "| Venue | " + " | ".join(years) + " | Total |",
                "|:------|" + "|".join(":-----" for _ in years) + "|------:|"]
        col_tot = {y: 0 for y in years}
        for v in rows:
            cells = []
            for y in years:
                n = counts[v].get(y, 0)
                col_tot[y] += n
                filled = max(1, round(BAR * n / peak)) if n else 0
                cells.append(f"`{'█' * filled}{'░' * (BAR - filled)}`&nbsp;{n}" if n else "—")
            out.append(f"| {DISPLAY.get(v, v)} | " + " | ".join(cells) + f" | **{sum(counts[v].values())}** |")
        out.append("| **Total** | " + " | ".join(f"**{col_tot[y]}**" for y in years)
                   + f" | **{sum(col_tot.values())}** |")
        out.append("")

    others = {v: c for v, c in counts.items() if v not in tracked}
    if others:
        out += ["#### 📄 Other sources", "", "| Source | Papers |", "|:-------|-------:|"]
        for v in sorted(others, key=lambda v: (-sum(others[v].values()), v)):
            yrs = ", ".join(f"{y}: {n}" for y, n in sorted(others[v].items()))
            out.append(f"| {v} ({yrs}) | {sum(others[v].values())} |")
        out.append(f"| **Total** | **{sum(sum(c.values()) for c in others.values())}** |")
        out.append("")
    return "\n".join(out).rstrip() + "\n"


def replace_between(text, start, end, body):
    if start not in text or end not in text:
        raise SystemExit(f"README.md is missing the {start} / {end} markers")
    a = text.index(start) + len(start)
    b = text.index(end)
    return text[:a] + "\n\n" + body + "\n" + text[b:]


def main():
    spec = json.load(open(TAXONOMY_PATH, encoding="utf-8"))
    data = json.load(open(DATA_PATH, encoding="utf-8"))
    text = open(README, encoding="utf-8").read()

    text = re.sub(r"\*\*[\d,]+\*\* research papers", f"**{len(data):,}** research papers", text, count=1)

    text = replace_between(text, START, END, taxonomy_section(spec, data))
    text = replace_between(text, VSTART, VEND, venues_section(data))

    open(README, "w", encoding="utf-8").write(text)
    print(f"README.md updated: {len(data)} papers")


if __name__ == "__main__":
    main()
