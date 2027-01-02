# CLAUDE.md

This file provides guidance to Claude Code when working with this repository.

## Repository Purpose

A curated literature database of ~2,450 research papers on Agentic Software Engineering (LLMs/AI agents for code), systematically collected from top-tier venues in SE, PL, Security, and NLP. Hosted at [chengpeng-wang/ASE](https://github.com/chengpeng-wang/ASE).

There is no build system. All processing is handled by the **paper-labeler** skill in `.claude/skills/paper-labeler/`.

## Repository Structure

```
data/
  labeldata/labeldata.json   — canonical paper database (~2,450 entries)
  taxonomy.json              — label taxonomy v3 (single source of truth)
  venues.json                — sorted array of processed venue names
  rawdata/<year>/<VENUE>.ext — raw proceedings files (.bib, .html)
  rawdata/original.json      — legacy data, already migrated
web/
  index.html                 — generated single-page website
  image.png                  — website demo screenshot
.claude/skills/paper-labeler/
  SKILL.md                   — skill definition with full taxonomy
  USAGE.md                   — user guide
  scripts/                   — all pipeline scripts
.gitignore
CLAUDE.md
README.md
```

Legacy files (`src/`, `data/papers/`, `data/category.json`, `data/template.txt`, `data/labeldata/patch/`, `data/labeldata/extract.py`) are still tracked in git history but deleted from disk. They will be removed from tracking in a future commit.

## Data Schema

Each paper in `data/labeldata/labeldata.json`:

```json
{
  "Paper Title": {
    "type": "INPROCEEDINGS",
    "key": "unique-id",
    "author": "...",
    "booktitle": "...",
    "title": "Paper Title",
    "year": "2025",
    "abstract": "...",
    "url": "https://doi.org/...",
    "labels": ["Static Analysis", "Bug Detection"],
    "venue": "ASE2025"
  }
}
```

## Label Taxonomy

Two-level taxonomy v3 (December 2026): 13 top-level categories, 93 sub-categories, defined in
`data/taxonomy.json` and read by both `label_papers.py` and `build_site.py`. Labels are stored as a flat list,
are atomic, and siblings are disjoint; a paper that fits no sub-category carries only the parent label.
Categories are organised by technique; Program Domain is an orthogonal dimension. 6 super-groups on the website:

**Agents for Program Analysis** (primary focus): Static Analysis, Formal Verification, Dynamic Analysis, Security Analysis

**Program Analysis for Agents** (second focus): Agent Analysis, Agent Security

**Agents for Software Development**: Code Generation, Software Lifecycle

**AI Foundations**: Agent Design, Code Model, Model Security

**Evaluation**: Evaluation

**Program Domains**: Program Domain

Sub-level definitions: `data/taxonomy.json` and `.claude/skills/paper-labeler/SKILL.md`.

## Paper-Labeler Pipeline

All scripts in `.claude/skills/paper-labeler/scripts/`:

| Script | Purpose |
|--------|---------|
| `process_folder.py` | Batch mode: scan folder, skip processed venues, run full pipeline |
| `extract_papers.py` | Parse .bib/.html into uniform JSON |
| `fetch_ndss_abstracts.py` | Scrape abstracts from NDSS paper pages |
| `label_papers.py` | Keyword filter + Claude API labeling via AWS Bedrock |
| `merge_labeldata.py` | Merge labeled JSON into labeldata.json |
| `build_site.py` | Regenerate web/index.html from labeldata.json |
| `enrich_metadata.py` | Back-fill authors/abstracts/keys/full titles, merge duplicates, check required fields |
| `update_readme.py` | Refresh README paper count, Tracked Venues tables and taxonomy tables |
| `import_original.py` | One-time import of legacy papers from original.json |

### Batch Mode (recommended)

```bash
python .claude/skills/paper-labeler/scripts/process_folder.py --dry-run
python .claude/skills/paper-labeler/scripts/process_folder.py
python .claude/skills/paper-labeler/scripts/process_folder.py data/rawdata/2025/
```

### Manual Per-Venue Pipeline

```bash
# 1. Extract
python .claude/skills/paper-labeler/scripts/extract_papers.py data/rawdata/2025/ASE2025.bib > /tmp/extracted.json
# 1b. NDSS only: fetch abstracts
python .claude/skills/paper-labeler/scripts/fetch_ndss_abstracts.py /tmp/ndss_raw.json -o /tmp/extracted.json
# 2. Filter + label (requires AWS credentials)
python .claude/skills/paper-labeler/scripts/label_papers.py /tmp/extracted.json --phase all -o /tmp/labeled.json
# 3. Merge
python .claude/skills/paper-labeler/scripts/merge_labeldata.py /tmp/labeled.json
# 4. Complete metadata, then rebuild website and README
python .claude/skills/paper-labeler/scripts/enrich_metadata.py
python .claude/skills/paper-labeler/scripts/build_site.py
python .claude/skills/paper-labeler/scripts/update_readme.py
```

### Prerequisites

- Python 3.9+
- `boto3` (Claude API labeling via AWS Bedrock)
- `requests` (NDSS abstract fetching)
- AWS credentials configured

### Supported Input Formats

| Format | Extension | Abstracts |
|--------|-----------|-----------|
| BibTeX | `.bib` | Inline |
| ACL Anthology HTML | `.html` | Inline |
| NDSS HTML | `.html` | Scraped via `fetch_ndss_abstracts.py` |

## Contribution Workflow

To add a new venue:
1. Place `.bib` or `.html` file into `data/rawdata/<year>/`
2. Run `python .claude/skills/paper-labeler/scripts/process_folder.py`
3. Verify on website, then commit

To add individual papers: append to `data/labeldata/labeldata.json` with title, author, venue, year, url, abstract and labels, then run `enrich_metadata.py`, `build_site.py` and `update_readme.py`.

Only papers belong in the database: exclude artifact records, replication/reproduction packages and software releases.

One entry per paper: when an arXiv preprint has been published or its authors state that it was accepted, keep a single entry with the published title, venue and year, store the DOI in `doi`, and keep `url` pointing to the arXiv page. Merge a poster, tool demo or short version that presents the same work into the full paper. Before adding new venues, re-check every remaining `arXiv*` entry for a published version, including versions with a changed title. Papers at workshops without formal proceedings stay `arXiv*`. Do not add a venue to `data/venues.json` unless its full proceedings were processed.

README.md: the paper count, the Tracked Venues section and the Taxonomy section are generated by `update_readme.py`; never edit them by hand, and rerun it after every data change.

To extend the taxonomy: edit `data/taxonomy.json`, update the taxonomy section of `.claude/skills/paper-labeler/SKILL.md`, then run `build_site.py` and `update_readme.py`.
