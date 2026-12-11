---
name: blender-texture-baking
description: Produce reproducible Blender bake plans for normal, ambient occlusion, curvature, ORM, and other texture maps from high- to low-poly assets. Use for baking, map validation, or texture export; do not use when the task is only material look development.
version: 1.0.0
license: MIT
tags: [blender, baking, textures]
---

# Texture baking

Pin the source/target objects, cage or ray distance, UV map, sample count, image size, margin, tangent basis, and color spaces before baking. Bake into a temporary or explicitly named image set, then validate dimensions, non-empty pixels, seams, skew, normal orientation, and target-engine import. Preserve the high-poly source and record the bake settings in the report.

