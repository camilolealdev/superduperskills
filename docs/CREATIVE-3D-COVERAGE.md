# Creative 3D & Blender coverage

Updated 2026-12-11. This pack closes the Blender portal gap with original local routing and contracts; it does not copy upstream skill text, scripts, assets, `.blend` files, HDRIs, or models.

Reference signal: [EL4CTEO/blender-skills](https://github.com/EL4CTEO/blender-skills). The local pack groups the upstream 28 capability signals into 16 reusable lanes plus CLI, QA, and workflow orchestration. Blender remains optional and is never added to the 45-skill core.

| Local lane | Covers | Evidence expected |
|---|---|---|
| `blender-skills` | 28-lane router, multi-agent handoff | lane selection and scene contract |
| `blender-cli` | version detection, headless execution | command, executable, Blender version |
| `blender-scene-setup` | units, collections, naming, paths | scene invariants |
| `blender-modeling` | mesh, modifiers, booleans, normals | geometry counts and checks |
| `blender-sculpt-retopology` | sculpt, remesh, deformation topology | silhouette and topology checks |
| `blender-uv-materials` | UV, PBR, shaders, texture sets | UV/material validation |
| `blender-texture-baking` | normal, AO, ORM, curvature baking | maps, settings, dimensions |
| `blender-geometry-nodes` | deterministic procedural systems | min/nominal/max input probes |
| `blender-character-animation` | rig, weights, shape keys, animation | extreme-pose checks |
| `blender-clothing-hair` | cloth, hair, grooming, cache | cache and clipping checks |
| `blender-lookdev-render` | camera, lights, Cycles/Eevee, toon | representative render |
| `blender-environment-simulation` | terrain, FX, fluids, rigid bodies | bounded cache and frame continuity |
| `blender-export-optimization` | glTF, FBX, USD, LOD, budgets | reopen/export smoke test |
| `blender-asset-qa` | structural and visual asset gate | PASS/WARN/FAIL report |
| `blender-pipeline` | batch and CI jobs | isolated artifacts and exit code |
| `blender-addon-development` | bpy add-ons and extensions | enable/disable/version gate |
| `blender-workflow-recipes` | prop, product, character, environment recipes | selected lane set and handoff |

The package records the upstream URL as a comparison source only. It does not claim upstream equivalence. `BLENDER_EXE` or the project’s explicit executable is required for real headless validation; structural tests remain Blender-free.

