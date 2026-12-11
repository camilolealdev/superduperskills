---
name: anatomy-visualization
description: Design interactive anatomy visualizations and educational 2D/3D figures with semantic labels, layer toggles, orientation cues, accessibility, and evidence-based boundaries. Use for anatomy diagrams, body-system explainers, interactive figures, or isometric educational visuals; do not use for diagnosis, treatment, or individualized medical advice.
version: 1.0.0
license: MIT
tags:
  - anatomy
  - visualization
  - interactive
  - education
  - accessibility
---

# Anatomy visualization

This is an original educational visualization skill inspired by the public interactive-figure pattern at [skills.wheresryan.sh/anatomy](https://skills.wheresryan.sh/anatomy). It does not reproduce medical source material or make clinical claims.

## Intake

Capture the audience, body region/system, learning objective, depth level, output surface (web, slide, 3D scene, or static fallback), source requirements, and the user's jurisdiction or institutional review needs. If the request asks “what is wrong with me,” stop the visualization workflow and recommend qualified clinical care instead of inferring a diagnosis.

## Visual contract

Every figure should define:

- anterior/posterior, left/right, proximal/distal, and the camera’s reference orientation;
- a legend and one interaction model for selecting, isolating, hiding, or comparing layers;
- semantic labels that are readable without color alone;
- a static or text fallback for reduced motion, small screens, keyboard users, and missing WebGL;
- source/provenance notes for claims, terminology, and images;
- a clear educational disclaimer when the visual could be mistaken for medical advice.

## Build loop

1. Start with a low-detail silhouette and orientation compass.
2. Add one system or relationship at a time; do not overload the first view.
3. Use progressive disclosure: overview → structure → relationship → optional detail.
4. Make hover/focus/selection reversible and URL-shareable when the medium permits.
5. Test keyboard focus, contrast, reduced motion, touch targets, and a no-script fallback.
6. Verify labels against the cited source and expose uncertainty or anatomical variation rather than hiding it.

## Output

Deliver the visual, interaction map, source list, accessibility checks, and a short “what this cannot tell you” note. Prioritize comprehension and safety over anatomical spectacle.

