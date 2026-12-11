---
name: marketing-skill-versioning
description: Version marketing skills, guide integrations, prompts, and campaign playbooks with semver-like compatibility, changelogs, diffs, regression cases, and rollback notes. Use when evolving a marketing skill or integrating a new guide; do not use for ordinary copy edits with no reusable workflow change.
version: 1.0.0
license: MIT
tags:
  - marketing
  - versioning
  - changelog
  - regression
---

# Marketing skill versioning

Treat a marketing skill as a small product. A wording tweak that changes claims, audience, channel behavior, or required inputs deserves a visible version decision.

## Version rules

- **Patch:** clarification, typo, or non-behavioral reference fix.
- **Minor:** new route, guide integration, output field, or optional workflow that preserves existing behavior.
- **Major:** changed defaults, incompatible input/output contract, removed route, changed compliance boundary, or materially different recommendation logic.

## Release record

For each version, capture scope, changed guides and revisions, affected skills, compatibility, test prompts, expected evidence, known limitations, and rollback target. Keep source text and generated marketing assets out of the version manifest; store hashes or references instead of copying proprietary material.

## Regression set

Run representative prompts for: brand context intake, positioning, content brief, SEO/AEO, CRO, paid channel, lifecycle, and compliance-sensitive claims. Assert required inputs, route selection, citations/uncertainty, and absence of unsupported promises. Compare behavior against the previous version before promoting.

## Token discipline

Load the registry record and one specialist skill first. Pull a guide excerpt only when the task needs it, and summarize the decision rather than pasting the entire guide into the model context.

