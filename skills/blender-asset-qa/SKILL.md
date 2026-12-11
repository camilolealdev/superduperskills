---
name: blender-asset-qa
description: Audit Blender assets for geometry, normals, UVs, materials, transforms, scale, missing data, naming, export readiness, and visual regressions. Use before handing an asset to a game engine, web app, renderer, or client; do not treat it as artistic approval.
version: 1.0.0
license: MIT
tags: [blender, qa, assets, export]
---

# Asset QA

Run structural checks first: file opens, objects are named, transforms are intentional, normals are consistent, meshes are manifold where required, UVs exist and obey overlap rules, materials and images resolve, modifiers are allowed by the destination, and animation/rig data is complete. Then run a bounded visual check from the required camera angles and an export smoke test. Emit `PASS`, `WARN`, or `FAIL` with counts and file paths; never return a green result with missing evidence.

