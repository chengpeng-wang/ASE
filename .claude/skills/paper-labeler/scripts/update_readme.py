#!/usr/bin/env python3
"""
Refresh the generated parts of README.md from data/taxonomy.json and
data/labeldata/labeldata.json:

  - the total paper count in the opening paragraph (**N** research papers)
  - the Taxonomy section between <!-- TAXONOMY:START --> and <!-- TAXONOMY:END -->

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


def main():
    spec = json.load(open(TAXONOMY_PATH, encoding="utf-8"))
    data = json.load(open(DATA_PATH, encoding="utf-8"))
    text = open(README, encoding="utf-8").read()

    text = re.sub(r"\*\*[\d,]+\*\* research papers", f"**{len(data):,}** research papers", text, count=1)

    if START not in text or END not in text:
        raise SystemExit(f"README.md is missing the {START} / {END} markers")
    a = text.index(START) + len(START)
    b = text.index(END)
    text = text[:a] + "\n\n" + taxonomy_section(spec, data) + "\n" + text[b:]

    open(README, "w", encoding="utf-8").write(text)
    print(f"README.md updated: {len(data)} papers")


if __name__ == "__main__":
    main()
