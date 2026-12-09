---
name: claims-audit
description: Audit public claims in a README, website, changelog, marketplace listing, or privacy policy against the implementation and observable evidence. Use when checking feature promises, counts, compatibility, security language, or release notes for drift.
---

# Claims Audit

Treat every public promise as a testable assertion.

## Workflow

1. Extract claims and classify them as capability, count, compatibility, performance, security, legal, or status.
2. Link each claim to code, configuration, tests, generated artifacts, or an authoritative source.
3. Check dates, version ranges, examples, screenshots, links, and negative conditions.
4. Mark each claim supported, stale, ambiguous, unsupported, or contradicted.
5. Rewrite unsupported language precisely or add the missing implementation/evidence.
6. Re-run the audit after generated docs or catalog files change.

## Guardrails

- Never turn an absence of evidence into evidence of safety or compliance.
- Distinguish "available in the repository" from "enabled by default" and "verified in production."
