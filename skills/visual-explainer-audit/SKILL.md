---
name: visual-explainer-audit
description: Audit interactive explainers for model/readout consistency, visual layering, occlusion, responsive behavior, determinism, performance, keyboard interaction, accessibility, and screenshot regressions. Use before shipping an interactive educational or technical visual; do not treat it as clinical validation.
version: 1.0.0
license: MIT
tags: [interactive, audit, visual-testing, accessibility]
---

# Visual explainer audit

Check the same model snapshots through the renderer, readout, captions, and accessible description. Probe initial, minimum, nominal, maximum, and invalid states; resize; disable motion; remove WebGL; navigate by keyboard; and capture representative screenshots. Report severity, evidence, reproduction steps, model/render divergence, and `PASS`, `WARN`, or `FAIL`.

