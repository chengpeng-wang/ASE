# Agentic Software Engineering (ASE) <a href="https://github.com/chengpeng-wang/ASE"><img src="https://img.shields.io/github/stars/chengpeng-wang/ASE" width="120" height="26" /></a>

A curated literature database of **2,449** research papers on Agentic Software Engineering, drawn from top-tier venues in Software Engineering, Programming Languages, Security, and NLP. This repository also provides an **automated paper-labeling skill** — a Claude Code pipeline that extracts, filters, and classifies new papers from raw proceedings files in various formats (e.g., bib and html), keeping the database up to date with minimal manual effort.

## Table of Contents

- [Browse the Website](#browse-the-website)
- [Tracked Venues](#tracked-venues)
- [Taxonomy](#taxonomy)
- [Paper Selection](#paper-selection)
- [Adding New Papers](#adding-new-papers)
- [Contributing](#contributing)
- [Extending the Taxonomy](#extending-the-taxonomy)
- [Disclaimer and Contact](#disclaimer-and-contact)

---

## Browse the Website

Open `web/index.html` locally or [browse online](https://chengpeng-wang.github.io/Survey/ase.html). The interface supports:

- **Full-text search** across titles and abstracts
- **Year and venue filters** — independent single-select dropdowns; venue names are normalized (e.g., "ICSE" matches all ICSE years)
- **Label filter** — select one or more research topics from the sidebar or by clicking label pills on paper cards; multiple labels combine with AND logic
- **Expandable abstracts** — click any paper card to reveal its abstract
- **Active filter summary** — each active constraint is shown as a removable tag below the toolbar

All filter dimensions (year, venue, labels) are optional and combine with AND logic: only papers satisfying every active constraint are shown.

![Website Demo](web/image.png)

---

## Tracked Venues

<!-- VENUES:START -->

Papers are **systematically** collected from the full proceedings of the tracked venues listed below (years whose proceedings have been processed). The database also includes selected papers from other venues, industry reports and arXiv preprints on a best-effort basis. Covered years: 2020–2027.

Tracked venues (processed proceedings):

- **Software Engineering (SE)**: ICSE (2023--2026), FSE (2023--2026), ASE (2023--2026), ISSTA (2022--2026), TSE (2023--2024), TOSEM (2023--2024)
- **Programming Languages (PL)**: PLDI (2023, 2025--2026), OOPSLA (2023--2026), POPL (2025--2026)
- **Security**: S&P (2023--2026), USENIX Security (2023--2026), CCS (2023--2026), NDSS (2024--2026), RAID (2023)
- **Natural Language Processing (NLP)**: ACL (2023--2025), EMNLP (2020, 2023--2025), NAACL (2024--2025)

### Paper Counts by Venue

> Bars are scaled within each track. Counts include every paper in the database for that venue and year.

#### 🔧 Software Engineering (SE)

| Venue | 2022 | 2023 | 2024 | 2025 | 2026 | 2027 | Total |
|:------|:-----|:-----|:-----|:-----|:-----|:-----|------:|
| ICSE | — | `██░░░░░░░░░░░░░░░░░░`&nbsp;23 | `████░░░░░░░░░░░░░░░░`&nbsp;49 | `███████░░░░░░░░░░░░░`&nbsp;89 | `████████████░░░░░░░░`&nbsp;150 | `█░░░░░░░░░░░░░░░░░░░`&nbsp;15 | **326** |
| FSE | — | `██░░░░░░░░░░░░░░░░░░`&nbsp;25 | `███░░░░░░░░░░░░░░░░░`&nbsp;39 | `████░░░░░░░░░░░░░░░░`&nbsp;48 | `██████████░░░░░░░░░░`&nbsp;121 | — | **233** |
| ASE | — | `███░░░░░░░░░░░░░░░░░`&nbsp;34 | `██████░░░░░░░░░░░░░░`&nbsp;75 | `███████████████░░░░░`&nbsp;178 | `████████████████████`&nbsp;245 | — | **532** |
| ISSTA | `█░░░░░░░░░░░░░░░░░░░`&nbsp;1 | `█░░░░░░░░░░░░░░░░░░░`&nbsp;9 | `███░░░░░░░░░░░░░░░░░`&nbsp;40 | `████░░░░░░░░░░░░░░░░`&nbsp;43 | `██████████░░░░░░░░░░`&nbsp;119 | — | **212** |
| TSE | — | `█░░░░░░░░░░░░░░░░░░░`&nbsp;11 | `██░░░░░░░░░░░░░░░░░░`&nbsp;22 | `█░░░░░░░░░░░░░░░░░░░`&nbsp;1 | `█░░░░░░░░░░░░░░░░░░░`&nbsp;3 | — | **37** |
| TOSEM | — | `█░░░░░░░░░░░░░░░░░░░`&nbsp;4 | `██░░░░░░░░░░░░░░░░░░`&nbsp;21 | `█░░░░░░░░░░░░░░░░░░░`&nbsp;1 | `█░░░░░░░░░░░░░░░░░░░`&nbsp;4 | — | **30** |
| **Total** | **1** | **106** | **246** | **360** | **642** | **15** | **1370** |

#### 🔬 Programming Languages (PL)

| Venue | 2023 | 2024 | 2025 | 2026 | Total |
|:------|:-----|:-----|:-----|:-----|------:|
| PLDI | `██░░░░░░░░░░░░░░░░░░`&nbsp;2 | — | `████░░░░░░░░░░░░░░░░`&nbsp;4 | `███░░░░░░░░░░░░░░░░░`&nbsp;3 | **9** |
| OOPSLA | `███░░░░░░░░░░░░░░░░░`&nbsp;3 | `█████████░░░░░░░░░░░`&nbsp;10 | `████████████░░░░░░░░`&nbsp;13 | `████████████████████`&nbsp;22 | **48** |
| POPL | — | — | `█░░░░░░░░░░░░░░░░░░░`&nbsp;1 | `█░░░░░░░░░░░░░░░░░░░`&nbsp;1 | **2** |
| CC | — | — | `█░░░░░░░░░░░░░░░░░░░`&nbsp;1 | — | **1** |
| CAV | — | `█░░░░░░░░░░░░░░░░░░░`&nbsp;1 | — | — | **1** |
| **Total** | **5** | **11** | **19** | **26** | **61** |

#### 🔒 Security

| Venue | 2023 | 2024 | 2025 | 2026 | Total |
|:------|:-----|:-----|:-----|:-----|------:|
| S&P | `█░░░░░░░░░░░░░░░░░░░`&nbsp;1 | `██░░░░░░░░░░░░░░░░░░`&nbsp;6 | `███░░░░░░░░░░░░░░░░░`&nbsp;9 | `█████████░░░░░░░░░░░`&nbsp;26 | **42** |
| USENIX Security | `█░░░░░░░░░░░░░░░░░░░`&nbsp;3 | `████░░░░░░░░░░░░░░░░`&nbsp;11 | `████░░░░░░░░░░░░░░░░`&nbsp;12 | `███████████░░░░░░░░░`&nbsp;32 | **58** |
| CCS | `█░░░░░░░░░░░░░░░░░░░`&nbsp;3 | `█████░░░░░░░░░░░░░░░`&nbsp;15 | `█████░░░░░░░░░░░░░░░`&nbsp;13 | `████████████████████`&nbsp;57 | **88** |
| NDSS | — | `█░░░░░░░░░░░░░░░░░░░`&nbsp;2 | `████░░░░░░░░░░░░░░░░`&nbsp;11 | `███████░░░░░░░░░░░░░`&nbsp;21 | **34** |
| RAID | `█░░░░░░░░░░░░░░░░░░░`&nbsp;1 | — | — | — | **1** |
| **Total** | **8** | **34** | **45** | **136** | **223** |

#### 💬 Natural Language Processing (NLP)

| Venue | 2020 | 2023 | 2024 | 2025 | Total |
|:------|:-----|:-----|:-----|:-----|------:|
| ACL | — | `███░░░░░░░░░░░░░░░░░`&nbsp;22 | `█████████░░░░░░░░░░░`&nbsp;69 | `████████████████████`&nbsp;155 | **246** |
| EMNLP | `█░░░░░░░░░░░░░░░░░░░`&nbsp;1 | `█████░░░░░░░░░░░░░░░`&nbsp;36 | `██████░░░░░░░░░░░░░░`&nbsp;48 | `████████████████░░░░`&nbsp;121 | **206** |
| NAACL | — | — | `█░░░░░░░░░░░░░░░░░░░`&nbsp;3 | `██░░░░░░░░░░░░░░░░░░`&nbsp;16 | **19** |
| COLM | — | — | — | `█░░░░░░░░░░░░░░░░░░░`&nbsp;2 | **2** |
| **Total** | **1** | **58** | **120** | **294** | **473** |

#### 🧠 Machine Learning (ML)

| Venue | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 | 2027 | Total |
|:------|:-----|:-----|:-----|:-----|:-----|:-----|:-----|------:|
| ICML | `██░░░░░░░░░░░░░░░░░░`&nbsp;1 | — | `██████░░░░░░░░░░░░░░`&nbsp;3 | `████████░░░░░░░░░░░░`&nbsp;4 | `██████████░░░░░░░░░░`&nbsp;5 | — | — | **13** |
| NeurIPS | — | `██░░░░░░░░░░░░░░░░░░`&nbsp;1 | `██████░░░░░░░░░░░░░░`&nbsp;3 | `████████████████████`&nbsp;10 | `██████░░░░░░░░░░░░░░`&nbsp;3 | — | — | **17** |
| ICLR | `██░░░░░░░░░░░░░░░░░░`&nbsp;1 | — | `██░░░░░░░░░░░░░░░░░░`&nbsp;1 | `██████████████░░░░░░`&nbsp;7 | `██████████████░░░░░░`&nbsp;7 | `████░░░░░░░░░░░░░░░░`&nbsp;2 | `██████████████░░░░░░`&nbsp;7 | **25** |
| **Total** | **2** | **1** | **7** | **21** | **15** | **2** | **7** | **55** |

#### 📄 Other sources

| Source | Papers |
|:-------|-------:|
| arXiv (2023: 4, 2024: 13, 2025: 6, 2026: 185) | 208 |
| AAAI (2024: 1, 2025: 3, 2027: 1) | 5 |
| ICST (2025: 1, 2027: 2) | 3 |
| LLM4Code (2025: 2, 2027: 1) | 3 |
| SANER (2025: 1, 2027: 2) | 3 |
| AAMAS (2027: 2) | 2 |
| EACL (2026: 1, 2027: 1) | 2 |
| Google (2024: 2) | 2 |
| Microsoft (2023: 2) | 2 |
| SOSP (2024: 1, 2025: 1) | 2 |
| TMLR (2024: 2) | 2 |
| ACSACW (2026: 1) | 1 |
| AIware (2026: 1) | 1 |
| APSEC (2023: 1) | 1 |
| ASIACCS (2024: 1) | 1 |
| ASPLOS (2024: 1) | 1 |
| AgenticDev (2026: 1) | 1 |
| BuildSEC (2026: 1) | 1 |
| CACM (2026: 1) | 1 |
| CHI (2027: 1) | 1 |
| COLING (2025: 1) | 1 |
| COMPSAC (2025: 1) | 1 |
| EMSE (2025: 1) | 1 |
| FASE (2024: 1) | 1 |
| FMCAD (2024: 1) | 1 |
| Galois (2024: 1) | 1 |
| ICA (2026: 1) | 1 |
| InfFus (2025: 1) | 1 |
| JSS (2026: 1) | 1 |
| LMPL (2025: 1) | 1 |
| LangSec (2025: 1) | 1 |
| MSR (2025: 1) | 1 |
| Meta (2024: 1) | 1 |
| NVIDIA (2024: 1) | 1 |
| ProtectAI (2024: 1) | 1 |
| SAIV (2025: 1) | 1 |
| SCP (2026: 1) | 1 |
| SOAP (2024: 1) | 1 |
| SPCE (2026: 1) | 1 |
| SPW (2025: 1) | 1 |
| SaTML (2027: 1) | 1 |
| TECS (2026: 1) | 1 |
| TKDD (2024: 1) | 1 |
| TPS-ISA (2023: 1) | 1 |
| **Total** | **267** |

<!-- VENUES:END -->

---

## Taxonomy

<!-- TAXONOMY:START -->

Papers are classified using a two-level taxonomy with 13 top-level categories and 93 sub-categories (defined in [`data/taxonomy.json`](data/taxonomy.json)). A paper may carry multiple labels. The taxonomy is organized into 6 super-groups and centres on **agentic program analysis in both directions**: agents that perform program analysis, and program analysis for agents.

### Agents for Program Analysis

LLMs and agents that analyze, verify, test and secure programs. This is the primary focus of the database.

| Category | Sub-Categories | Papers |
|----------|---------------|--------|
| **Static Analysis** | Bug Detection (57), Alarm Triage (19), Checker Synthesis (14), Data-flow Analysis (44), Pointer Analysis (4), Call Graph Construction (5), Type Inference (22), Symbolic Execution (12), Abstract Interpretation (5) | 215 |
| **Formal Verification** | Specification Inference (73), Proof Generation (42), Model Checking (11), Equivalence Checking (5) | 131 |
| **Dynamic Analysis** | Test Generation (186), Test Oracle (47), Fuzzing (89), Mutation Testing (11), Fault Localization (55), Bug Reproduction (25) | 408 |
| **Security Analysis** | Vulnerability Detection (149), Exploit Generation (29), Penetration Testing (18), Malware Detection (21), Patch Analysis (28) | 261 |

### Program Analysis for Agents

Program-analysis techniques applied to LLM agents: runtime verification, testing, debugging, repair, optimization and security. This is the second focus of the database.

| Category | Sub-Categories | Papers |
|----------|---------------|--------|
| **Agent Analysis** | Trajectory Analysis (25), Runtime Verification (33), Agent Testing (48), Agent Debugging (7), Agent Repair (6), Agent Optimization (19) | 131 |
| **Agent Security** | Prompt Injection (76), Tool Security (38), Sandboxing (10), Access Control (20), Guardrail (35) | 176 |

### Agents for Software Development

LLMs and agents that write, transform and maintain software.

| Category | Sub-Categories | Papers |
|----------|---------------|--------|
| **Code Generation** | Program Synthesis (387), Code Completion (57), Issue Resolution (58), Program Repair (173), Code Translation (69), Refactoring (29), Code Optimization (31), Decompilation (24) | 815 |
| **Software Lifecycle** | Code Review (37), Code Summarization (57), Commit Message Generation (14), Log Analysis (32), Incident Management (25), Build Automation (19), Code Search (33), Clone Detection (18), Requirements Engineering (36) | 289 |

### AI Foundations

How agents and code models are built, and the security of the models themselves.

| Category | Sub-Categories | Papers |
|----------|---------------|--------|
| **Agent Design** | Planning (41), Memory (34), Tool Use (83), Multi-Agent (150), Self-Refinement (20), Context Retrieval (116), Constrained Decoding (24), Tool Feedback (69), Output Validation (58) | 556 |
| **Code Model** | Pre-training (44), Fine-tuning (149), Reinforcement Learning (63), Data Synthesis (81), Representation Learning (50), Interpretability (42), Model Efficiency (52) | 440 |
| **Model Security** | Adversarial Attack (36), Backdoor (23), Memorization (24), Secure Code Generation (44), Watermarking (12), Generated Code Detection (11), Jailbreaking (12) | 161 |

### Evaluation

Benchmarks, empirical and human studies, and surveys.

| Category | Sub-Categories | Papers |
|----------|---------------|--------|
| **Evaluation** | Benchmark (330), Empirical Study (350), Human Study (89), Survey (35) | 786 |

### Program Domains

An orthogonal dimension: the kind of program a paper targets.

| Category | Sub-Categories | Papers |
|----------|---------------|--------|
| **Program Domain** | OS Kernel (23), Compiler (38), Network Protocol (30), Smart Contract (52), Binary (64), Web Application (93), Mobile Application (73), Database (48), Deep Learning System (27), Embedded System (29), Hardware Design (11), Cloud System (36), Autonomous System (9), Data Science (19) | 528 |

<!-- TAXONOMY:END -->

---

## Paper Selection

Each venue's proceedings are processed through a four-stage pipeline:

1. **Extract** — parse titles and abstracts from BibTeX or HTML files.
2. **Filter** — retain papers whose title or abstract contains both LLM-related terms (e.g., "large language model", "GPT", "agent") and code-related terms (e.g., "program", "software", "testing", "verification"). This keyword pass is deliberately permissive (high recall).
3. **Classify** — pass each candidate to the Claude API, which verifies relevance and assigns taxonomy labels. A paper is included only if LLMs or AI agents constitute a **central contribution**, not merely a baseline or comparison point.
4. **Merge** — add the classified papers to the canonical database (`data/labeldata/labeldata.json`) and regenerate the website.

Each study is counted **once**. A preprint that has been published (or that its authors report as accepted) is listed under its conference or journal, with the link still pointing to arXiv, and a poster, tool demo or other short version that presents the same work is merged into the full paper.

---

## Adding New Papers

This repository ships a **paper-labeler skill** that automates the full pipeline: extract → filter → label → merge → rebuild. All scripts live in `.claude/skills/paper-labeler/scripts/`.

### Prerequisites

```bash
pip install boto3 requests   # boto3 for Claude API via AWS Bedrock; requests for NDSS scraping
```

AWS credentials must be configured (`~/.aws/credentials`, environment variables, or IAM role) for the labeling step. The filter-only step needs no credentials.

### Option A — Batch mode (recommended)

Scans a rawdata folder, skips venues already recorded in `data/venues.json`, runs the full pipeline for each new venue, and rebuilds the website.

```bash
# Preview what would be processed
python .claude/skills/paper-labeler/scripts/process_folder.py --dry-run

# Process all new venues under data/rawdata/
python .claude/skills/paper-labeler/scripts/process_folder.py

# Process a specific year only
python .claude/skills/paper-labeler/scripts/process_folder.py data/rawdata/2025/

# Keyword filter only — no API calls, no merge (useful for a quick check)
python .claude/skills/paper-labeler/scripts/process_folder.py --filter-only
```

Key options: `--model MODEL`, `--region REGION`, `--delay SECONDS`, `--no-rebuild`.

### Option B — Manual per-venue pipeline

Use when finer control over individual steps is required.

#### Step 1 — Extract papers

```bash
# BibTeX (most venues: ASE, ICSE, FSE, CCS, S&P, OOPSLA, …)
python .claude/skills/paper-labeler/scripts/extract_papers.py \
    data/rawdata/2025/ASE2025.bib > /tmp/extracted.json

# ACL Anthology HTML (ACL, EMNLP, NAACL)
python .claude/skills/paper-labeler/scripts/extract_papers.py \
    data/rawdata/2025/ACL2025.html > /tmp/extracted.json

# NDSS HTML — titles only; fetch abstracts separately
python .claude/skills/paper-labeler/scripts/extract_papers.py \
    data/rawdata/2025/NDSS2025.html > /tmp/ndss_raw.json
python .claude/skills/paper-labeler/scripts/fetch_ndss_abstracts.py \
    /tmp/ndss_raw.json -o /tmp/extracted.json
```

#### Step 2 — Filter and label

```bash
# Keyword filter only (no AWS credentials needed)
python .claude/skills/paper-labeler/scripts/label_papers.py \
    /tmp/extracted.json --phase filter -o /tmp/filtered.json

# Claude labeling only (requires AWS credentials)
python .claude/skills/paper-labeler/scripts/label_papers.py \
    /tmp/filtered.json --phase label -o /tmp/labeled.json

# Both phases in one go
python .claude/skills/paper-labeler/scripts/label_papers.py \
    /tmp/extracted.json --phase all -o /tmp/labeled.json
```

#### Step 3 — Merge into the database

```bash
# Preview first (no writes)
python .claude/skills/paper-labeler/scripts/merge_labeldata.py \
    /tmp/labeled.json --dry-run

# Merge
python .claude/skills/paper-labeler/scripts/merge_labeldata.py \
    /tmp/labeled.json
```

#### Step 4 — Rebuild the website

```bash
python .claude/skills/paper-labeler/scripts/build_site.py
# Output: web/index.html
```

#### Step 5 — Complete the metadata

Every paper must carry a title, authors, venue, year, URL, abstract and labels. Listing pages such as NDSS give
truncated titles and no abstracts, and new arXiv entries need their abstracts fetched:

```bash
python .claude/skills/paper-labeler/scripts/enrich_metadata.py           # back-fill, merge duplicates, report
python .claude/skills/paper-labeler/scripts/enrich_metadata.py --check   # report missing fields only
```

#### Step 6 — Refresh this README

The paper count, the Tracked Venues tables and the Taxonomy tables are generated from the data. Run this after
every change to `labeldata.json` (and rebuild the website too):

```bash
python .claude/skills/paper-labeler/scripts/update_readme.py
```

### Using the skill via Claude Code

With [Claude Code](https://claude.ai/code), the pipeline can be invoked conversationally — no need to remember script names or flags:

> "Process the ASE2025 rawdata"  
> "Label the papers in data/rawdata/2025/CCS2025.bib"  
> "Process the entire 2025 folder"  
> "Run a dry-run for all unprocessed venues"  
> "Rebuild the website"

Claude Code will invoke the paper-labeler skill and run the appropriate commands automatically.

### Supported input formats

| Format | Extension | Example venues | Abstracts |
|--------|-----------|----------------|-----------|
| BibTeX | `.bib` | ASE, ICSE, FSE, ISSTA, CCS, S&P, OOPSLA, PLDI, TOSEM, TSE, USENIXSec, NAACL | Inline |
| ACL Anthology HTML | `.html` | ACL, EMNLP, NAACL (some years) | Inline |
| NDSS HTML | `.html` | NDSS | Scraped separately |

### Script reference

| Script | Purpose |
|--------|---------|
| `process_folder.py` | Batch mode — scan folder, skip processed venues, run full pipeline |
| `extract_papers.py` | Step 1 — parse `.bib`/`.html` into uniform JSON |
| `fetch_ndss_abstracts.py` | Step 1b — scrape abstracts from NDSS paper pages |
| `label_papers.py` | Step 2 — keyword filter + Claude API labeling |
| `merge_labeldata.py` | Step 3 — merge labeled JSON into `labeldata.json` |
| `build_site.py` | Step 4 — regenerate `web/index.html` from `labeldata.json` |
| `enrich_metadata.py` | Step 5 — back-fill authors, abstracts, keys and full titles (raw files, arXiv, NDSS), merge duplicates, check required fields |
| `update_readme.py` | Step 6 — regenerate the paper count, Tracked Venues tables and Taxonomy tables in this README |
| `import_original.py` | One-time import of legacy papers from `original.json` |

Full documentation: `.claude/skills/paper-labeler/USAGE.md`

---

## Contributing

### Add individual papers

1. Append an entry to `data/labeldata/labeldata.json`:
   ```json
   {
     "Paper Title": {
       "type": "INPROCEEDINGS",
       "author": "...",
       "title": "...",
       "booktitle": "...",
       "year": "2025",
       "abstract": "...",
       "url": "https://doi.org/...",
       "venue": "ICSE2025",
       "labels": ["Static Analysis", "Bug Detection"]
     }
   }
   ```
2. Labels must be drawn from the [taxonomy](#taxonomy) above.
3. Rebuild the website and README counts: `python .claude/skills/paper-labeler/scripts/build_site.py && python .claude/skills/paper-labeler/scripts/update_readme.py`.
4. Open a pull request.

### Add a new venue

1. Place the `.bib` or `.html` proceedings file under `data/rawdata/<year>/`.
2. Run the batch pipeline:
   ```bash
   python .claude/skills/paper-labeler/scripts/process_folder.py
   ```
3. Open a pull request containing the rawdata file and updated `labeldata.json`.

### Report missing papers

If a tracked venue's proceedings have been published but are not yet reflected in the database, please [open an issue](https://github.com/chengpeng-wang/ASE/issues) with the venue name and a link to the proceedings. You may also suggest specific papers with labels.

---

## Extending the Taxonomy

The pipeline is fully configurable. To track a **different research topic** across the same venues, edit two sections in `.claude/skills/paper-labeler/SKILL.md`:

- **`## Relevance Criteria`** — keyword lists and the natural-language prompt used by Claude to decide whether a paper is relevant. For example, to track LLM-for-theorem-proving, add proof-related keywords and update the relevance description.

- **`data/taxonomy.json`** — the two-level category hierarchy, super-groups and one-line definitions. It is the single source of truth: `label_papers.py` and `build_site.py` both read it. After editing it, update the `## Label Taxonomy` section of `SKILL.md`, then run `build_site.py` and `update_readme.py`.

Re-run the pipeline on existing rawdata to reclassify papers under the updated taxonomy:

```bash
# Re-label a single extracted file
python .claude/skills/paper-labeler/scripts/label_papers.py \
    /tmp/extracted.json --phase all -o /tmp/relabeled.json

# Or reprocess all rawdata from scratch
python .claude/skills/paper-labeler/scripts/process_folder.py
```

---

## Disclaimer and Contact

This repository is intended solely for research purposes. All metadata is sourced from publicly available proceedings pages on ACM, IEEE, and corresponding conference websites. Full-text PDFs are not included or redistributed.

For questions or suggestions, please reach out via [stephenw.wangcp@gmail.com](mailto:stephenw.wangcp@gmail.com) or [wang-chengpeng@nus.edu.sg](mailto:wang-chengpeng@nus.edu.sg).
