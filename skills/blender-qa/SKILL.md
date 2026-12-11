---
name: blender-qa
description: Validate Blender scenes, procedural scripts, exports, and renders with deterministic headless smoke checks, scene invariants, frame probes, and artifact hashes. Use after Blender automation or before delivering a .blend/render; do not replace artistic review or medical/safety certification.
version: 1.0.0
license: MIT
tags:
  - blender
  - qa
  - regression
  - rendering
---

# Blender QA gate

Run this skill after the builder has produced a copied scene. It turns “the file opens” into observable evidence.

## Gate order

1. **File gate:** input exists, opens in background mode, and the output path is inside the intended workspace.
2. **Version gate:** Blender version matches the project pin or the deviation is recorded.
3. **Scene gate:** required collections, objects, camera, active scene, frame range, resolution, and render engine exist.
4. **Data gate:** no missing images, linked libraries, broken modifiers, invalid node groups, or unassigned materials.
5. **Script gate:** automation runs twice on a copy without duplicating objects or changing stable identifiers unexpectedly.
6. **Render gate:** render a low-cost representative frame and verify non-empty output, dimensions, alpha/color expectations, and a stable file hash where determinism is expected.
7. **Export gate:** exported files exist, reopen where practical, and preserve required names, units, and orientation.

## Evidence report

Write a small JSON or Markdown report containing command lines, Blender version, input/output hashes, checks, warnings, and blockers. Distinguish `PASS`, `WARN`, and `FAIL`; a warning must not be silently promoted to success.

## Safe defaults

Use a temporary output directory, low samples, bounded frame counts, and a timeout in CI. Never run an untrusted `.blend` with unrestricted network or shell access. Do not claim visual quality from a smoke render alone; pair automated evidence with a human frame review when composition or art direction matters.

