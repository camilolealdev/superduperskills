---
name: repo-forensics
description: Perform a read-only forensic review of a repository's history, structure, ownership, dependencies, generated files, and change patterns. Use when inheriting an unfamiliar codebase, investigating drift, or establishing evidence before a risky change.
---

# Repository Forensics

Build a factual map before forming a narrative.

## Workflow

1. Inventory tracked files, build/test entry points, generated artifacts, ignored paths, and deployment config.
2. Inspect recent history, hotspots, ownership patterns, abandoned branches, and files with frequent churn.
3. Trace dependency and data-flow boundaries relevant to the question.
4. Compare documentation, manifests, lockfiles, CI, and runtime behavior for drift.
5. Separate observed facts, likely inferences, and unknowns; cite paths, commits, and commands.
6. Recommend the smallest next investigation or reversible fix.

## Guardrails

- Stay read-only unless the user explicitly requests remediation.
- Do not infer intent from authorship or blame; use it only as a navigation signal.
- Preserve evidence and avoid normalizing generated or vendor files without proof.
