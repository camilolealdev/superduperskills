---
name: marketing-skill-traceability
description: Record which marketing skill version, source, guides, provider, tools, evidence, assumptions, and quality gates participated in an execution with secret redaction. Use when a marketing result must be reproducible, reviewable, or auditable; do not persist raw prompts or credentials.
version: 1.0.0
license: MIT
tags: [marketing, traceability, evidence, observability]
---

# Marketing skill traceability

Create a small execution receipt, not a transcript. Include run id, agent/provider/model, local skill version and artifact hash, guide ids/versions, references, tools, evidence, assumptions, token metrics when available, quality-gate status, and output hash. Redact API keys, tokens, passwords, private prompts, and unnecessary personal data before persistence. A trace with missing source or evidence is `warn` or `blocked`, never silently `passed`.

