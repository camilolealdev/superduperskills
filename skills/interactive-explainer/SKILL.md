---
name: interactive-explainer
description: Design interactive explanatory objects from a concept or process by coordinating a deterministic model, rendering, interaction, accessibility, and export. Use for requests to show how something works interactively; do not use for generic dashboards, ordinary diagrams, video production, or medical diagnosis.
version: 1.0.0
license: MIT
tags: [interactive, explainer, visualization, education]
---

# Interactive explainer router

Start with `visual-mechanism-planner`, then select only the needed rendering and interaction lanes. The source of truth must drive geometry, animation, readouts, captions, and accessible descriptions. Use `threejs` or `webgl-explainer-layer` only when depth adds explanatory value; keep an SVG/HTML fallback. End with `visual-explainer-audit` and, when requested, `printable-explainer-export`.

