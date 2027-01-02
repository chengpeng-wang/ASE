---
name: paper-labeler
description: >
  Extract, filter, and label research papers from rawdata files (.bib, .html) using the two-level
  taxonomy defined in SKILL.md. Use this skill when the
  user wants to process new venue data, label papers, add new conferences to the database, run the
  paper classification pipeline, rebuild the website, or batch-process a folder of rawdata.
  Triggers: "label papers", "process rawdata", "process folder", "batch process",
  "add venue", "classify papers", "extract papers from", "run the labeling pipeline", "process .bib",
  "process .html", "rebuild website", "update website".
---

# Paper Labeler

Classify LLM-for-code research papers from conference proceedings into a two-level label taxonomy.

## Pipeline Overview

Steps, run in sequence:

1. **extract_papers.py** — Parse raw venue files into a uniform JSON format
   - For NDSS: also run **fetch_ndss_abstracts.py** to scrape abstracts from paper pages
2. **label_papers.py** — Filter by relevance keywords, then label with Claude API
3. **merge_labeldata.py** — Merge results into `data/labeldata/labeldata.json`
4. **enrich_metadata.py** — Complete every entry's metadata (authors, abstract, key, full title) from the
   raw files and, when the network allows, from arXiv and NDSS pages; merge duplicates; report missing fields.
   Every paper must have title, author, venue, year, url, abstract and labels.
   Only papers are included: artifact records, replication/reproduction packages, datasets and software
   releases (e.g. BibTeX entries of type `software`, titles starting with "Artifact for") are excluded.
   Also keep one entry per study: move published or accepted arXiv preprints to their conference or journal
   (published title, venue, year and `doi`; `url` stays on arXiv), and merge a poster, tool demo or short version
   of the same work into the full paper. Titles often change, so compare authors, abstracts and system names too.
5. **build_site.py** — Rebuild the website from updated labeldata
6. **update_readme.py** — Regenerate the paper count, the Tracked Venues lists and per-venue count tables, and
   the taxonomy tables in README.md. Run it after every data change; never edit those README sections by hand.

Batch mode:
- **process_folder.py** — Scan a rawdata folder, skip venues already in `data/venues.json`,
  and run the full pipeline (extract → label → merge → rebuild) for new venues only.

Additionally:
- **import_original.py** — Import papers from `data/rawdata/original.json` that are missing from
  labeldata, mapping old-style labels to the current taxonomy via Claude API. Avoids duplicates.

All scripts are in `.claude/skills/paper-labeler/scripts/`.

## Step-by-Step Workflow

### Batch Mode: Process a Folder

Scan a rawdata folder, skip venues already in `data/venues.json`, and run the full pipeline
for each new venue. This is the simplest way to process new data.

```bash
# Process all unprocessed venues under data/rawdata/
python .claude/skills/paper-labeler/scripts/process_folder.py

# Process a specific year folder
python .claude/skills/paper-labeler/scripts/process_folder.py data/rawdata/2025/

# Dry-run: show which venues would be processed
python .claude/skills/paper-labeler/scripts/process_folder.py --dry-run

# Filter only (no API calls, no merge)
python .claude/skills/paper-labeler/scripts/process_folder.py --filter-only
```

Options:
- `--dry-run` — show which venues are new vs already processed, no action
- `--filter-only` — keyword filter only, no Claude API calls or merge
- `--model MODEL` — Bedrock model ID (default: us.anthropic.claude-sonnet-4-6)
- `--region REGION` — AWS region (default: us-east-1)
- `--delay SECONDS` — delay between API calls (default: 0.5)
- `--no-rebuild` — skip website rebuild after processing

The script:
1. Reads `data/venues.json` to get already-processed venues
2. Scans the folder for `.bib` and `.html` files, groups them by canonical venue name
3. Skips venues already in `venues.json`
4. For each new venue: extract → (fetch NDSS abstracts if needed) → filter+label → merge
5. Updates `venues.json` after each successful venue
6. Rebuilds the website once at the end

Venue names are derived from filenames: `EMNLP-findings2024.html` and `EMNLP-main2024.html`
both map to `EMNLP2024`, so multiple track files for the same venue are processed together.

### Step 1: Extract Papers

Determine the input format and run the extractor.

```bash
# BibTeX files (SE/PL/Security venues — most common)
python .claude/skills/paper-labeler/scripts/extract_papers.py data/rawdata/2025/ASE2025.bib > /tmp/extracted.json

# ACL Anthology HTML files (ACL, EMNLP, NAACL)
python .claude/skills/paper-labeler/scripts/extract_papers.py data/rawdata/2025/ACL2025.html > /tmp/extracted.json

# NDSS HTML files (titles only — abstracts need individual page fetching)
python .claude/skills/paper-labeler/scripts/extract_papers.py data/rawdata/2025/NDSS2025.html > /tmp/extracted.json
```

Format auto-detection works by file extension and content. Override with `--format bib|acl|ndss`.

URL handling:
- BibTeX: uses `url` field if present; otherwise auto-constructs from `doi` field (`https://doi.org/{doi}`)
- ACL Anthology HTML: extracts URLs from `<a href=...>` in title links (e.g., `https://aclanthology.org/2025.acl-long.1/`)
- NDSS HTML: extracts URLs from paper links
- If a paper's key is a DOI (e.g., `10.5555/...`), it can be used as a fallback URL via `https://doi.org/{key}`

For NDSS: the HTML only contains titles and links (no inline abstracts). After extraction,
use `fetch_ndss_abstracts.py` to scrape abstracts from individual paper pages:

```bash
python .claude/skills/paper-labeler/scripts/extract_papers.py data/rawdata/2025/NDSS2025.html > /tmp/ndss_extracted.json
python .claude/skills/paper-labeler/scripts/fetch_ndss_abstracts.py /tmp/ndss_extracted.json -o /tmp/extracted.json
```

Options for `fetch_ndss_abstracts.py`:
- `--delay SECONDS` — delay between HTTP requests (default: 1.0)
- `--resume` — skip papers already in the output file (for resuming after interruption)

### Step 2: Filter and Label

**Phase 1 — Keyword filter (no API needed):**

```bash
python .claude/skills/paper-labeler/scripts/label_papers.py /tmp/extracted.json --phase filter -o /tmp/filtered.json
```

This keeps papers whose title+abstract mention both LLM-related AND code-related terms.
It is deliberately conservative (high recall) to avoid missing relevant papers.

**Phase 2 — Claude labeling via AWS Bedrock (requires AWS credentials):**

```bash
python .claude/skills/paper-labeler/scripts/label_papers.py /tmp/filtered.json --phase label -o /tmp/labeled.json
```

Or run both phases at once:

```bash
python .claude/skills/paper-labeler/scripts/label_papers.py /tmp/extracted.json --phase all -o /tmp/labeled.json
```

Options:
- `--model MODEL` — Bedrock model ID (default: us.anthropic.claude-sonnet-4-6)
- `--region REGION` — AWS region (default: us-east-1)
- `--delay SECONDS` — delay between API calls (default: 0.5)
- `--dry-run` — preview what would be labeled, no API calls

### Step 3: Merge into labeldata

```bash
python .claude/skills/paper-labeler/scripts/merge_labeldata.py /tmp/labeled.json
```

Options:
- `--dry-run` — show merge stats without writing
- `--no-overwrite` — skip papers already in labeldata.json
- `--labeldata PATH` — write to a different file

### Step 4: Complete Metadata, Rebuild Website and README

After merging new papers into labeldata.json, complete the metadata and rebuild:

```bash
python .claude/skills/paper-labeler/scripts/enrich_metadata.py
python .claude/skills/paper-labeler/scripts/build_site.py
python .claude/skills/paper-labeler/scripts/update_readme.py
```

This reads `data/labeldata/labeldata.json` and generates `web/index.html` — a single-page app
with category sidebar (grouped into three super-groups: Agent for SE, Agent Design and Analysis,
Evaluation), search, year/venue filters, and expandable abstracts.

## Label Taxonomy

The taxonomy is defined in `data/taxonomy.json`, the single source of truth that `label_papers.py` and
`build_site.py` both load. It is reproduced here for reference (taxonomy v3, December 2026: 13 top-level
categories, 93 sub-categories). A paper can belong to multiple categories.

**Focus.** The database centres on *agentic program analysis in both directions*:
(1) LLMs/agents that perform program analysis ("Agents for Program Analysis"), and (2) program-analysis
techniques applied to LLM agents ("Program Analysis for Agents"). Broader agentic SE and AI foundations are
kept for context. When searching for new papers, prioritise these two groups.

**Rules.**
- Categories are organised by *technique*. Labels are atomic (no "X and Y" labels) and sibling labels are disjoint.
- Label as fine-grained as possible: always add the most specific sub-category, together with its parent.
- A paper that fits a category but none of its sub-categories carries the parent label only (there are no "Other" labels).
- **Program Domain** is a separate, orthogonal dimension (kernel, compiler, protocol, …); add it in addition to technique labels when the paper targets a specific kind of program.
- Papers whose core has no code/software artifact and no agent-security or agent-reliability angle are out of scope and are not added (there is no Peripheral label).

### Super-group: Agents for Program Analysis

#### 1. Static Analysis
_Analyzing code without running it. Papers that fit no sub-category stay here._

- **Bug Detection** — end-to-end detection of non-security defects (crashes, leaks, null dereferences, API misuse, logic bugs)
- **Alarm Triage** — inspecting, ranking or pruning warnings of an existing analyzer (false-positive reduction)
- **Checker Synthesis** — generating analyzers, checkers, queries or rules (e.g., CodeQL, Semgrep, linters)
- **Data-flow Analysis** — def-use, value flow, information flow and taint propagation
- **Pointer Analysis** — points-to, alias and heap analysis
- **Call Graph Construction** — call resolution, indirect and virtual calls
- **Type Inference** — type prediction, annotation and type recovery
- **Symbolic Execution** — path exploration and constraint solving, including concolic execution
- **Abstract Interpretation** — abstract domains, fixpoints, over-approximation

#### 2. Formal Verification
_Producing machine-checked guarantees. Papers that fit no sub-category stay here._

- **Specification Inference** — pre/postconditions, contracts, invariants, API and protocol specifications, NL-to-formal specifications
- **Proof Generation** — proofs and proof annotations for Coq, Isabelle, Lean, Dafny, Verus, F* and similar
- **Model Checking** — building or checking models against temporal properties
- **Equivalence Checking** — proving or validating that two programs behave the same (e.g., translation validation)

#### 3. Dynamic Analysis
_Analyzing code by running it. Papers that fit no sub-category stay here._

- **Test Generation** — generating test cases or test code (unit, integration, system, regression)
- **Test Oracle** — deciding expected behavior: assertions, metamorphic or differential oracles
- **Fuzzing** — fuzzing campaigns: seeds, inputs, harnesses, mutators
- **Mutation Testing** — generating mutants and assessing tests with them
- **Fault Localization** — locating the faulty code or root cause of a failure
- **Bug Reproduction** — reproducing reported bugs or crashes

#### 4. Security Analysis
_Security-specific analysis tasks. Papers that fit no sub-category stay here._

- **Vulnerability Detection** — finding or localizing security vulnerabilities (disjoint from Bug Detection, which is non-security)
- **Exploit Generation** — generating PoCs or exploits for a given vulnerability
- **Penetration Testing** — end-to-end offensive campaigns, CTF solving, offensive agents
- **Malware Detection** — detecting malicious code, packages or apps
- **Patch Analysis** — identifying, classifying, porting or describing security patches

### Super-group: Program Analysis for Agents

#### 5. Agent Analysis
_Program-analysis techniques applied to LLM agents and LLM-integrated software._

- **Trajectory Analysis** — offline characterization of agent traces, behavior and failure modes
- **Runtime Verification** — checking agent actions against specifications or policies at runtime
- **Agent Testing** — testing agents and LLM-integrated apps, including bug studies of agent frameworks
- **Agent Debugging** — localizing the cause of a specific agent failure
- **Agent Repair** — automatically fixing faulty agent behavior, prompts or workflows
- **Agent Optimization** — optimizing agent workflows, skills, prompts or cost

#### 6. Agent Security
_Attacks on and protection of LLM agents._

- **Prompt Injection** — direct and indirect prompt injection, goal hijacking, prompt leaking
- **Tool Security** — security of tools, plugins, MCP servers and app stores
- **Sandboxing** — isolating agent execution
- **Access Control** — permissions, privilege and credential handling for agents
- **Guardrail** — learned or LLM-based safety filters on agent inputs and outputs

### Super-group: Agents for Software Development

#### 7. Code Generation
_Writing and transforming code._

- **Program Synthesis** — natural language or examples to code, including text-to-SQL
- **Code Completion** — completing code in an editing context
- **Issue Resolution** — resolving repository issues end to end (SWE-bench style)
- **Program Repair** — fixing bugs and vulnerabilities
- **Code Translation** — translating between languages or migrating APIs
- **Refactoring** — behavior-preserving restructuring
- **Code Optimization** — improving performance or efficiency
- **Decompilation** — recovering source code from binaries, bytecode or IR

#### 8. Software Lifecycle
_Other software engineering tasks._

- **Code Review** — review comments, review automation, pull-request assessment
- **Code Summarization** — summaries, comments, docstrings, code explanation
- **Commit Message Generation** — commit messages, release notes, pull-request descriptions
- **Log Analysis** — log parsing, anomaly detection, logging statements
- **Incident Management** — diagnosing and mitigating production incidents and alerts
- **Build Automation** — building projects, CI, environment setup
- **Code Search** — retrieving code or APIs
- **Clone Detection** — code clone and similarity detection
- **Requirements Engineering** — eliciting, analyzing and formalizing requirements

### Super-group: AI Foundations

#### 9. Agent Design
_How agents are built, including program analysis built into the harness._

- **Planning** — task decomposition, reasoning strategies, search
- **Memory** — agent memory: long-term memory, context compression, skills (code-context retrieval via program analysis is Context Retrieval)
- **Tool Use** — calling functions, APIs and tools (feeding analyzer or compiler results back into generation is Tool Feedback)
- **Multi-Agent** — multiple collaborating or debating agents
- **Self-Refinement** — improving outputs with the model's own critique, without external tools
- **Context Retrieval** — retrieving code context with dependency, graph or static analysis
- **Constrained Decoding** — restricting generation with types, grammars or other static constraints
- **Tool Feedback** — feeding compiler, analyzer, verifier or execution results back into generation
- **Output Validation** — checking generated code: hallucination detection, correctness and patch validation

#### 10. Code Model
_Training and understanding models of code._

- **Pre-training** — pre-training objectives and foundation code models
- **Fine-tuning** — supervised, instruction and parameter-efficient fine-tuning
- **Reinforcement Learning** — RL and preference optimization from execution, verifier or human feedback
- **Data Synthesis** — constructing or curating training data
- **Representation Learning** — code embeddings and representations, including binaries and IR
- **Interpretability** — probing, attention, neuron and calibration analysis
- **Model Efficiency** — compression, quantization, faster inference

#### 11. Model Security
_Security and safety of the models themselves._

- **Adversarial Attack** — adversarial examples and robustness
- **Backdoor** — backdoor and poisoning attacks and their detection
- **Memorization** — memorization, data extraction, membership inference, contamination
- **Secure Code Generation** — making generated code free of vulnerabilities
- **Watermarking** — embedding and detecting watermarks or fingerprints
- **Generated Code Detection** — telling AI-generated code from human code, authorship
- **Jailbreaking** — jailbreaks, red teaming, malicious-code requests

### Super-group: Evaluation

#### 12. Evaluation
_How the field is measured._

- **Benchmark** — datasets, benchmarks and evaluation frameworks
- **Empirical Study** — measuring models or tools (disjoint from Human Study, which studies people)
- **Human Study** — studies of developers or users, industrial practice and deployment
- **Survey** — literature reviews, roadmaps and vision papers

### Super-group: Program Domains

#### 13. Program Domain
_Orthogonal dimension: the kind of program under study. Optional; a paper may carry several._

- **OS Kernel** — Linux and other OS kernels, system calls
- **Compiler** — compilers, interpreters, language runtimes
- **Network Protocol** — protocol implementations and specifications (RFCs)
- **Smart Contract** — smart contracts, DeFi, blockchain applications
- **Binary** — binaries, assembly, bytecode
- **Web Application** — web apps, JavaScript/PHP, REST APIs, npm
- **Mobile Application** — Android, iOS, HarmonyOS apps and GUIs
- **Database** — DBMS and SQL
- **Deep Learning System** — DL libraries, frameworks, GPU kernels
- **Embedded System** — embedded, IoT, firmware, PLC, automotive
- **Hardware Design** — RTL, Verilog, HLS, FPGA
- **Cloud System** — cloud services, microservices, distributed systems
- **Autonomous System** — autonomous driving, drones, robots
- **Data Science** — notebooks, data analysis and visualization code

### Label Format

Each paper's `labels` field is a flat list containing both top-level and sub-level labels,
ordered by taxonomy order. Example: `["Static Analysis", "Alarm Triage", "Agent Design", "Tool Feedback", "Program Domain", "OS Kernel"]`

## Relevance Criteria

A paper is relevant if **LLMs or AI agents are a central part of the paper's own contribution** — either:
1. Using LLMs/agents to solve software engineering tasks (code generation, analysis, testing, repair, etc.), OR
2. Studying properties of code LLMs/agents themselves (safety, security, benchmarking, training)

NOT relevant:
- Papers that only mention LLMs/agents in background/related work but don't use or study them
- Traditional ML (SVM, random forest), traditional DL (CNN, RNN, GNN) applied to SE — unless specifically targeting code LLMs (e.g., adversarial attacks on code models)
- General NLP/vision/speech unrelated to code
- Neural network verification, ML compilers, quantum computing, pure PL theory
- General SE papers that don't use LLMs/agents as a core component

## Output Format

The output JSON matches `data/labeldata/labeldata.json` schema:

```json
{
  "Paper Title": {
    "type": "INPROCEEDINGS",
    "key": "...",
    "author": "...",
    "booktitle": "...",
    "title": "Paper Title",
    "year": "2025",
    "abstract": "...",
    "labels": ["Code Generation", "Program Synthesis"],
    "venue": "ASE2025",
    "url": "...",
    ...
  }
}
```

## Common Patterns

**Batch-process all new venues in a folder:**
```bash
# Dry-run first to see what's new
python .claude/skills/paper-labeler/scripts/process_folder.py data/rawdata/2025/ --dry-run

# Process all new venues (skips already-processed ones)
python .claude/skills/paper-labeler/scripts/process_folder.py data/rawdata/2025/
```

**Process a new SE venue (bib file):**
```bash
python .claude/skills/paper-labeler/scripts/extract_papers.py data/rawdata/2025/ASE2025.bib > /tmp/extracted.json
python .claude/skills/paper-labeler/scripts/label_papers.py /tmp/extracted.json --phase all -o /tmp/labeled_ASE2025.json
python .claude/skills/paper-labeler/scripts/merge_labeldata.py /tmp/labeled_ASE2025.json --dry-run
python .claude/skills/paper-labeler/scripts/merge_labeldata.py /tmp/labeled_ASE2025.json
python .claude/skills/paper-labeler/scripts/build_site.py
```

**Process a new NLP venue (ACL Anthology HTML):**
```bash
python .claude/skills/paper-labeler/scripts/extract_papers.py data/rawdata/2025/ACL2025.html > /tmp/extracted.json
python .claude/skills/paper-labeler/scripts/label_papers.py /tmp/extracted.json --phase all -o /tmp/labeled_ACL2025.json
python .claude/skills/paper-labeler/scripts/merge_labeldata.py /tmp/labeled_ACL2025.json
python .claude/skills/paper-labeler/scripts/build_site.py
```

**Process an NDSS venue (HTML — requires abstract fetching):**
```bash
python .claude/skills/paper-labeler/scripts/extract_papers.py data/rawdata/2025/NDSS2025.html > /tmp/ndss_extracted.json
python .claude/skills/paper-labeler/scripts/fetch_ndss_abstracts.py /tmp/ndss_extracted.json -o /tmp/extracted.json
python .claude/skills/paper-labeler/scripts/label_papers.py /tmp/extracted.json --phase all -o /tmp/labeled_NDSS2025.json
python .claude/skills/paper-labeler/scripts/merge_labeldata.py /tmp/labeled_NDSS2025.json
python .claude/skills/paper-labeler/scripts/build_site.py
```

**Preview without API calls:**
```bash
python .claude/skills/paper-labeler/scripts/extract_papers.py data/rawdata/2025/CCS2025.bib > /tmp/extracted.json
python .claude/skills/paper-labeler/scripts/label_papers.py /tmp/extracted.json --phase all --dry-run
```

**Note:** Phase 2 uses AWS Bedrock (boto3). Ensure AWS credentials are configured
(`~/.aws/credentials`, environment variables, or IAM role).
Abstract fetching (`fetch_ndss_abstracts.py`) requires `requests` (pip install requests).
