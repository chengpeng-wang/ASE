# Agentic Software Engineering (ASE) <a href="https://github.com/PurCL/ASE"><img src="https://img.shields.io/github/stars/PurCL/ASE" width="120" height="26" /></a>

A curated literature database of **1,687** research papers on Agentic Software Engineering, drawn from top-tier venues in Software Engineering, Programming Languages, Security, and NLP. This repository also provides an **automated paper-labeling skill** — a Claude Code pipeline that extracts, filters, and classifies new papers from raw proceedings files in various formats (e.g., bib and html), keeping the database up to date with minimal manual effort.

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

Papers are **systematically** collected for all proceedings from **2023–2026** that have been publicly released. The database additionally includes selected papers from earlier years (2020–2022) and other venues on a best-effort basis.

Tracked venues:

**Software Engineering (SE)**
- ICSE (2023--2025), FSE (2023--2025), ASE (2023--2025), ISSTA (2022--2025)
- TSE (2023--2024), TOSEM (2023--2024)

**Programming Languages (PL)**
- PLDI (2023, 2025), OOPSLA (2023--2025), POPL (2025), CC (2025), COLM (2025)

**Security**
- S&P (2023--2025), USENIX Security (2023--2025), CCS (2023--2025), NDSS (2024--2026)
- RAID (2023)

**Natural Language Processing (NLP)**
- ACL (2023--2025), EMNLP (2020, 2023--2025), NAACL (2024--2025)

**Machine Learning (ML)**
- ICML (2021, 2023--2025), NeurIPS (2022--2024), ICLR (2021, 2023--2025)

### Paper Counts by Venue (2023–2026)

> Each `█` block represents ~9 papers. Bars are scaled within each track independently.

#### 🔧 Software Engineering

| Venue | 2023 | 2024 | 2025 | Total |
|:------|:-----|:-----|:-----|------:|
| ICSE  | `███░░░░░░░░░░░░░░░░░`&nbsp;23 | `██████░░░░░░░░░░░░░░`&nbsp;53 | `██████████░░░░░░░░░░`&nbsp;90 | **166** |
| FSE   | `███░░░░░░░░░░░░░░░░░`&nbsp;31 | `█████░░░░░░░░░░░░░░░`&nbsp;45 | `██████░░░░░░░░░░░░░░`&nbsp;54 | **130** |
| ASE   | `████░░░░░░░░░░░░░░░░`&nbsp;36 | `█████████░░░░░░░░░░░`&nbsp;78 | `████████████████████`&nbsp;178 | **292** |
| ISSTA | `█░░░░░░░░░░░░░░░░░░░`&nbsp;10 | `█████░░░░░░░░░░░░░░░`&nbsp;45 | `█████░░░░░░░░░░░░░░░`&nbsp;43 | **98** |
| **Total** | **100** | **221** | **365** | **686** |

#### 🔬 Programming Languages

| Venue | 2023 | 2024 | 2025 | Total |
|:------|:-----|:-----|:-----|------:|
| PLDI   | `██░░░░░░░░░░░░░░░░░░`&nbsp;2 | `░░░░░░░░░░░░░░░░░░░░`&nbsp;0 | `████░░░░░░░░░░░░░░░░`&nbsp;4 | **6** |
| OOPSLA | `████░░░░░░░░░░░░░░░░`&nbsp;4 | `█████████████░░░░░░░`&nbsp;13 | `█████████████████░░░`&nbsp;17 | **34** |
| POPL   | `░░░░░░░░░░░░░░░░░░░░`&nbsp;0 | `░░░░░░░░░░░░░░░░░░░░`&nbsp;0 | `█░░░░░░░░░░░░░░░░░░░`&nbsp;1 | **1** |
| **Total** | **6** | **13** | **22** | **41** |

#### 🔒 Security

| Venue | 2023 | 2024 | 2025 | 2026 | Total |
|:------|:-----|:-----|:-----|:-----|------:|
| CCS        | `██░░░░░░░░░░░░░░░░░░`&nbsp;4 | `██████████████░░░░░░`&nbsp;24 | `███████████░░░░░░░░░`&nbsp;19 | — | **47** |
| USENIXSec  | `██░░░░░░░░░░░░░░░░░░`&nbsp;3 | `█████████░░░░░░░░░░░`&nbsp;16 | `█████████████░░░░░░░`&nbsp;22 | — | **41** |
| S&P        | `█░░░░░░░░░░░░░░░░░░░`&nbsp;1 | `█████░░░░░░░░░░░░░░░`&nbsp;9 | `███████░░░░░░░░░░░░░`&nbsp;12 | — | **22** |
| NDSS       | — | `██░░░░░░░░░░░░░░░░░░`&nbsp;3 | `████████████░░░░░░░░`&nbsp;21 | `██████████████████░░`&nbsp;31 | **55** |
| **Total** | **8** | **52** | **74** | **31** | **165** |

#### 💬 Natural Language Processing

| Venue | 2023 | 2024 | 2025 | Total |
|:------|:-----|:-----|:-----|------:|
| ACL   | `██░░░░░░░░░░░░░░░░░░`&nbsp;23 | `████████░░░░░░░░░░░░`&nbsp;79 | `███████████████████░`&nbsp;192 | **294** |
| EMNLP | `████░░░░░░░░░░░░░░░░`&nbsp;39 | `██████░░░░░░░░░░░░░░`&nbsp;59 | `███████████████░░░░░`&nbsp;152 | **250** |
| NAACL | `░░░░░░░░░░░░░░░░░░░░`&nbsp;0 | `█░░░░░░░░░░░░░░░░░░░`&nbsp;6 | `██░░░░░░░░░░░░░░░░░░`&nbsp;16 | **22** |
| **Total** | **62** | **144** | **360** | **566** |

---

## Taxonomy

<!-- TAXONOMY:START -->

Papers are classified using a two-level taxonomy with 14 top-level categories and 68 sub-categories (defined in [`data/taxonomy.json`](data/taxonomy.json)). A paper may carry multiple labels. The taxonomy is organized into 6 super-groups and centres on **agentic program analysis in both directions**: agents that perform program analysis, and program analysis for agents.

### Agents for Program Analysis

LLMs and agents that analyze, verify, test and secure programs. This is the primary focus of the database.

| Category | Sub-Categories | Papers |
|----------|---------------|--------|
| **Static Analysis** | Bug Detection (165), Analyzer Augmentation (38), Data-flow and Taint Analysis (38), Call Graph and Pointer Analysis (11), Type Inference (18), Symbolic Execution and Abstract Interpretation (10), Program Semantics Reasoning (26) | 240 |
| **Formal Verification** | Specification Inference (43), Invariant Synthesis (12), Proof Generation (22), Model Checking and Protocol Verification (6), Verified Code Generation (12) | 79 |
| **Dynamic Analysis** | Test Generation (123), Test Oracle (19), Fuzzing (63), Domain-Specific Testing (56), Debugging and Fault Localization (51), Bug Reproduction (19), Mutation Testing (6) | 286 |
| **Security Analysis** | Vulnerability Detection (95), Exploit and Penetration Testing (37), Binary Analysis and Decompilation (41), Malware and Supply Chain (12), Smart Contract Security (33), Patch and Vulnerability Management (22) | 198 |

### Program Analysis for Agents

Program analysis that grounds, checks, debugs and secures LLM agents. This is the second focus of the database.

| Category | Sub-Categories | Papers |
|----------|---------------|--------|
| **Analysis-Augmented Agents** | Code Context Retrieval (23), Constrained and Feedback-Guided Generation (29), Output Validation (23) | 74 |
| **Agent Reliability** | Trajectory and Failure Analysis (12), Agent Harness and Framework Bugs (7), Agent Testing and Observability (12) | 30 |
| **Agent Security** | Prompt Injection (73), Runtime Defense and Policy Enforcement (40), Isolation and Access Control (7), Tool and MCP Security (13) | 92 |

### Agents for Software Development

LLMs and agents that write, transform and maintain software.

| Category | Sub-Categories | Papers |
|----------|---------------|--------|
| **Code Generation** | Program Synthesis (417), Code Completion (68), Issue Resolution and Repo-Level Coding (27), Program Repair (224), Code Translation and Migration (69), Refactoring and Optimization (50) | 744 |
| **Software Maintenance** | Code Review (29), Documentation and Summarization (100), Log Analysis and Incident Management (40), Build and Environment Setup (20), Code Search and Clone Detection (68), Requirements and Design (23) | 257 |

### Foundations

Agent architectures, code models, and the safety and security of the models themselves.

| Category | Sub-Categories | Papers |
|----------|---------------|--------|
| **Agent Design** | Planning and Search (208), Memory and Context Management (34), Tool Use (159), Multi-Agent (98), Self-Refinement (24) | 349 |
| **Code Model** | Model Training and Data (408), Reinforcement Learning and Rewards (34), Representation and Interpretability (63), Binary and IR Model (35) | 466 |
| **Model Safety and Security** | Adversarial Attack (85), Backdoor and Poisoning (36), Memorization and Privacy (40), Secure Code Generation (65), Watermarking and Provenance (35), Jailbreaking and Misuse (66) | 267 |

### Evaluation

Benchmarks, empirical and user studies, and surveys.

| Category | Sub-Categories | Papers |
|----------|---------------|--------|
| **Evaluation** | Benchmark (397), Empirical Study (625), User Study and Practice (33), Survey (43) | 935 |

### Scope

Papers kept for context whose core is not code, programs or software.

| Category | Sub-Categories | Papers |
|----------|---------------|--------|
| **Peripheral** | General LLM Safety (42), General LLM Agents (16) | 58 |

<!-- TAXONOMY:END -->

---

## Paper Selection

Each venue's proceedings are processed through a four-stage pipeline:

1. **Extract** — parse titles and abstracts from BibTeX or HTML files.
2. **Filter** — retain papers whose title or abstract contains both LLM-related terms (e.g., "large language model", "GPT", "agent") and code-related terms (e.g., "program", "software", "testing", "verification"). This keyword pass is deliberately permissive (high recall).
3. **Classify** — pass each candidate to the Claude API, which verifies relevance and assigns taxonomy labels. A paper is included only if LLMs or AI agents constitute a **central contribution**, not merely a baseline or comparison point.
4. **Merge** — add the classified papers to the canonical database (`data/labeldata/labeldata.json`) and regenerate the website.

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

If a tracked venue's proceedings have been published but are not yet reflected in the database, please [open an issue](https://github.com/PurCL/ASE/issues) with the venue name and a link to the proceedings. You may also suggest specific papers with labels.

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

For questions or suggestions, please reach out via [stephenw.wangcp@gmail.com](mailto:stephenw.wangcp@gmail.com) or [wang6590@purdue.edu](mailto:wang6590@purdue.edu).
