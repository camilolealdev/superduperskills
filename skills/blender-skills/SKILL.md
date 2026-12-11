---
name: blender-skills
description: Route Blender work into the smallest safe capability set for modeling, geometry nodes, materials, rigging, animation, rendering, Python automation, multi-agent production, and QA. Use when a task mentions Blender, .blend files, Cycles, Eevee, Geometry Nodes, rigging, procedural scenes, or headless renders; do not use for ordinary 2D design work.
version: 1.0.0
license: MIT
tags:
  - blender
  - 3d
  - routing
  - multi-agent
  - qa
---

# Blender capability router

This is an original local router based on public signals from [EL4CTEO/blender-skills](https://github.com/EL4CTEO/blender-skills). It does not copy upstream instructions or ship Blender. Its job is to select the smallest set of focused Blender lanes and make their handoffs testable.

## First pass

Before editing anything, establish:

1. Blender executable and exact version (`blender --version`, then `where blender` on Windows).
2. Source file, working copy, render engine, target frame range, output format, and whether the job is interactive or headless.
3. Existing scene invariants: named collections, cameras, render resolution, color management, frame rate, and required output paths.
4. The acceptance artifact: `.blend`, rendered frames/video, exported asset, Python script, or a QA report.

Never overwrite the user's only `.blend`. Work in a copy and record the source hash when the job is reproducible.

## Capability lanes

Select only the lanes that the request needs. The 28-lane map is:

1. scene setup and collections; 2. mesh modeling; 3. modifiers; 4. sculpting; 5. curves and text; 6. Geometry Nodes; 7. UVs; 8. materials and shaders; 9. textures and asset packing; 10. lighting; 11. cameras and composition; 12. rigging; 13. constraints and drivers; 14. keyframe animation; 15. physics and simulation; 16. particles; 17. Grease Pencil; 18. compositing; 19. color management; 20. Cycles/Eevee rendering; 21. import/export; 22. Python scripting; 23. add-on integration; 24. asset/library management; 25. headless automation; 26. performance and memory; 27. multi-agent handoff; 28. QA and regression evidence.

Use the smallest lane set. For example, a procedural product turntable usually needs scene, materials, camera, animation, rendering, and QA—not every modeling lane.

## Multi-agent workflow

Split by artifact ownership, not by vague phases:

- **Planner:** writes the scene contract and acceptance checks.
- **Builder:** owns the `.blend` copy and creates the scene.
- **Automation worker:** owns reusable Python or Geometry Nodes scripts.
- **Render/QA worker:** owns headless smoke renders, frame checks, hashes, and the report.

Each handoff must state the input path, Blender version, expected collections/objects, outputs written, and checks still pending. Two workers must never edit the same `.blend` concurrently.

## Completion contract

Report the Blender version, source/output paths, lane selection, changed objects, render settings, command used, and evidence. If Blender is unavailable, return a runnable script and a blocked-check list instead of claiming the scene was validated.

