---
name: marketing-guide-registry
description: Maintain a versioned registry of marketing guides, sources, licenses, compatibility, and freshness so marketing skills can integrate evidence without bulk-loading every playbook. Use when adding, updating, auditing, or routing marketing guides; do not use as a replacement for the specialist marketing skill that executes the work.
version: 1.0.0
license: MIT
tags:
  - marketing
  - guides
  - provenance
  - registry
---

# Marketing guide registry

This local layer complements `marketing-skills` and `marketing-ops`, and captures the version/integration signal from [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) without copying its guides.

## Registry record

Each guide record should contain:

```yaml
id: concise-guide-id
title: Human-readable title
version: 1.0.0
source: https://...
license: MIT|Apache-2.0|proprietary|unknown
scope: [content, seo, cro, ads, lifecycle]
depends_on: [marketing-context]
compatible_with: [marketing-skills@2]
last_verified: 2026-12-11
content_sha256: optional
status: current|stale|blocked|deprecated
```

Do not mark a guide current without a source and verification date. Unknown license or stale source is a routing warning, not an invitation to redistribute text.

## Integration workflow

1. Load `.Codex/product-marketing-context.md` when present.
2. Resolve the user’s job to one specialist skill through `marketing-ops`.
3. Select only the guide records that materially affect the job.
4. Record which guide/version informed the output and which claims need citations or experiments.
5. Keep the guide registry separate from generated campaign assets and do not bulk-inject the whole library into a prompt.

## Quality gate

Every update produces a small diff and a compatibility decision. If a guide conflicts with the product context, legal policy, channel rules, or measured data, surface the conflict and prefer the higher-authority constraint.

