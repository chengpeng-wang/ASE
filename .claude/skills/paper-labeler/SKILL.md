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

Four steps, run in sequence:

1. **extract_papers.py** — Parse raw venue files into a uniform JSON format
   - For NDSS: also run **fetch_ndss_abstracts.py** to scrape abstracts from paper pages
2. **label_papers.py** — Filter by relevance keywords, then label with Claude API
3. **merge_labeldata.py** — Merge results into `data/labeldata/labeldata.json`
4. **build_site.py** — Rebuild the website from updated labeldata
5. **update_readme.py** — Refresh the paper count and taxonomy tables in README.md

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

### Step 4: Rebuild Website

After merging new papers into labeldata.json, rebuild the website:

```bash
python .claude/skills/paper-labeler/scripts/build_site.py
python .claude/skills/paper-labeler/scripts/update_readme.py
```

This reads `data/labeldata/labeldata.json` and generates `web/index.html` — a single-page app
with category sidebar (grouped into three super-groups: Agent for SE, Agent Design and Analysis,
Evaluation), search, year/venue filters, and expandable abstracts.

## Label Taxonomy

The taxonomy is defined in `data/taxonomy.json`, the single source of truth that `label_papers.py` and
`build_site.py` both load. It is reproduced here for reference (taxonomy v2, December 2026).
A paper can belong to multiple categories.

**Focus.** The database centres on *agentic program analysis in both directions*:
(1) LLMs/agents that perform static analysis, verification, testing and security analysis
("Agents for Program Analysis"), and (2) program analysis that grounds, checks, debugs and secures
LLM agents ("Program Analysis for Agents"). Broader agentic SE is kept for context. When searching for
new papers, prioritise these two groups.

### Super-group: Agents for Program Analysis

#### 1. Static Analysis
_LLMs/agents analyzing source code without running it, alone or together with classic analyzers._

- **Bug Detection** — non-security defect detection: crashes, resource leaks, null dereferences, API misuse, code smells, logic bugs, defect prediction
- **Analyzer Augmentation** — LLMs inside or around a classic analyzer: warning triage, false-positive pruning, path feasibility, checker/query/rule synthesis (CodeQL, Semgrep, linters), analyzer-in-the-loop agents
- **Data-flow and Taint Analysis** — data dependence, value flow, information flow, source-sink/taint propagation, sanitizer reasoning
- **Call Graph and Pointer Analysis** — call graph construction, indirect/virtual call resolution, points-to, alias and heap analysis
- **Type Inference** — type prediction, type annotation, type-error detection and migration
- **Symbolic Execution and Abstract Interpretation** — path exploration, constraint solving, concolic execution, abstract domains, LLMs acting as symbolic/abstract interpreters
- **Program Semantics Reasoning** — LLM reasoning about program behavior: execution/output prediction, equivalence checking, slicing, coverage prediction, code comprehension of semantics

#### 2. Formal Verification
_LLMs/agents producing specifications, invariants and proofs, or code that comes with machine-checked guarantees._

- **Specification Inference** — pre/postconditions, contracts, API and protocol specifications, NL-to-formal-spec translation, function summaries
- **Invariant Synthesis** — loop, class and contract invariants for verification or model checking
- **Proof Generation** — proof scripts and annotations for Coq, Isabelle, Lean, Dafny, Verus, F* and similar; proof repair
- **Model Checking and Protocol Verification** — model checking, temporal logic, autoformalization of models, security/network protocol verification
- **Verified Code Generation** — synthesis or translation whose output is formally verified or proved equivalent (e.g., verified transpilation, proof-oriented programming)

#### 3. Dynamic Analysis
_LLMs/agents that execute programs to test, fuzz, debug or reproduce failures._

- **Test Generation** — unit/integration/system/regression test generation, test input generation, test repair and evolution
- **Test Oracle** — assertion generation, expected output inference, metamorphic and differential oracles
- **Fuzzing** — LLM-guided fuzzing: seed/input generation, harness/driver synthesis, mutators, protocol/kernel/library fuzzing
- **Domain-Specific Testing** — compiler, DBMS, GUI/mobile, web, REST API, autonomous-system, DL-library and protocol testing
- **Debugging and Fault Localization** — root-cause analysis, fault/bug localization, interactive debugging, failure explanation
- **Bug Reproduction** — reproducing crashes and bug reports, failure-inducing input construction
- **Mutation Testing** — mutant generation, equivalent mutant detection, mutation-based assessment

#### 4. Security Analysis
_LLMs/agents finding, exploiting, understanding and fixing security problems in software and binaries._

- **Vulnerability Detection** — detecting or localizing security vulnerabilities in source code or repositories (classification, agentic auditing, CWE reasoning)
- **Exploit and Penetration Testing** — PoC/exploit generation, CVE reproduction, penetration testing, CTF solving, offensive security agents
- **Binary Analysis and Decompilation** — decompilation, symbol/type recovery, binary similarity, reverse engineering, deobfuscation
- **Malware and Supply Chain** — malicious package/app/code detection, software supply-chain security
- **Smart Contract Security** — vulnerability detection, auditing, exploitation and repair for smart contracts and DeFi
- **Patch and Vulnerability Management** — security patch identification, patch presence/porting, vulnerability description, scoring and triage

### Super-group: Program Analysis for Agents

#### 5. Analysis-Augmented Agents
_Program analysis that grounds, constrains or checks what LLMs/agents produce._

- **Code Context Retrieval** — static/dependency/graph analysis to retrieve repository context for LLMs (code graphs, dependency-aware RAG, localization graphs)
- **Constrained and Feedback-Guided Generation** — type/grammar-constrained decoding, compiler/analyzer/verifier/execution feedback in the generation loop
- **Output Validation** — checking LLM-generated code: hallucination detection, correctness/quality/equivalence checking, patch validation

#### 6. Agent Reliability
_Analyzing, testing and debugging LLM agents and LLM-integrated software themselves._

- **Trajectory and Failure Analysis** — analysis of agent trajectories, failure modes, livelocks, cost and behavior of coding agents
- **Agent Harness and Framework Bugs** — bugs and design flaws in agent harnesses, workflow frameworks and LLM-integrated applications
- **Agent Testing and Observability** — testing, monitoring, tracing and evaluating LLM apps/agents at runtime

#### 7. Agent Security
_Attacks on and defenses for LLM agents and LLM-integrated applications._

- **Prompt Injection** — direct/indirect prompt injection, goal hijacking, prompt leaking and data exfiltration via prompts
- **Runtime Defense and Policy Enforcement** — guardrails, runtime monitoring, program analysis over agent traces, policy enforcement, agent alignment
- **Isolation and Access Control** — sandboxing, execution isolation, least privilege, permission and credential handling for agents
- **Tool and MCP Security** — security of tools, plugins, MCP servers, GPTs/app stores, and the agent supply chain

### Super-group: Agents for Software Development

#### 8. Code Generation
_LLMs/agents writing and transforming code._

- **Program Synthesis** — NL-to-code, text-to-SQL, competitive programming, domain-specific and multimodal (UI-to-code) generation
- **Code Completion** — token/line/block completion, fill-in-the-middle, IDE suggestions
- **Issue Resolution and Repo-Level Coding** — resolving GitHub issues, SWE-bench style tasks, repository-level feature implementation by agents
- **Program Repair** — automated bug/vulnerability fixing, patch generation, compilation-error repair
- **Code Translation and Migration** — cross-language translation (e.g., C-to-Rust), API/library/framework migration
- **Refactoring and Optimization** — refactoring, code editing, performance and efficiency optimization

#### 9. Software Maintenance
_LLMs/agents for the rest of the software lifecycle._

- **Code Review** — review comment generation, review automation, PR assessment
- **Documentation and Summarization** — code summarization, comments, docstrings, commit messages, release notes
- **Log Analysis and Incident Management** — log parsing, anomaly detection, logging statements, incident/outage root-cause and alerting
- **Build and Environment Setup** — building projects, CI/CD, dependency and configuration, environment setup and test execution
- **Code Search and Clone Detection** — code retrieval, API recommendation, clone and similarity detection
- **Requirements and Design** — requirements engineering, design, modeling, effort estimation

### Super-group: Foundations

#### 10. Agent Design
_How LLM agents are built._

- **Planning and Search** — task decomposition, reasoning strategies, tree/graph search, workflow orchestration
- **Memory and Context Management** — context windows, memory, retrieval-augmented generation, skills and knowledge bases
- **Tool Use** — function calling, API and tool invocation, code interpreters, MCP clients
- **Multi-Agent** — collaborating, debating or role-based agent teams
- **Self-Refinement** — self-debugging, self-repair, reflection and iterative self-correction without an external analyzer

#### 11. Code Model
_Training and understanding models of code._

- **Model Training and Data** — pre-training, fine-tuning, instruction tuning, data curation and synthesis, distillation
- **Reinforcement Learning and Rewards** — RL from execution/verifier feedback, reward and process-reward models, preference optimization
- **Representation and Interpretability** — code representations and embeddings, probing, attention/neuron analysis, calibration, explanation
- **Binary and IR Model** — models of binaries, assembly, bytecode and compiler IR

#### 12. Model Safety and Security
_Safety and security of the models themselves (code models and LLMs)._

- **Adversarial Attack** — adversarial examples and robustness of code models
- **Backdoor and Poisoning** — backdoor/trojan insertion and detection, data and context poisoning
- **Memorization and Privacy** — memorization, training-data extraction, membership inference, contamination, privacy leakage
- **Secure Code Generation** — making generated code secure: security-aware training, decoding and prompting
- **Watermarking and Provenance** — watermarking, fingerprinting, AI-generated code detection, authorship and licensing
- **Jailbreaking and Misuse** — jailbreaks, red teaming, harmful/malicious code generation, misuse

### Super-group: Evaluation

#### 13. Evaluation
_How the field is measured._

- **Benchmark** — datasets, benchmarks, evaluation frameworks and metrics
- **Empirical Study** — large-scale evaluations, comparative and replication studies
- **User Study and Practice** — developer/user studies, surveys of practitioners, industrial deployment and case studies
- **Survey** — literature reviews, systematic mapping, roadmaps and vision papers

### Super-group: Scope

#### 14. Peripheral
_Kept for context but outside the code-centric scope: no code, program or software artifact is central._

- **General LLM Safety** — LLM safety/security/privacy work not specific to code or software
- **General LLM Agents** — agent methods or benchmarks not specific to code or software

### Label Format

Each paper's `labels` field is a flat list containing both top-level and sub-level labels,
ordered by taxonomy order. Example: `["Static Analysis", "Analyzer Augmentation", "Evaluation", "Benchmark"]`

Use `Peripheral` (with `General LLM Safety` or `General LLM Agents`) in addition to other labels when no
code, program or software artifact is central to the paper. Papers are never deleted for being peripheral.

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
