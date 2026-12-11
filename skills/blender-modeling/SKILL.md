---
name: blender-modeling
description: Build clean Blender hard-surface or organic meshes with explicit topology, modifier order, scale, normals, bevels, and non-destructive checkpoints. Use for modeling, boolean cleanup, bevels, weighted normals, or asset geometry; do not use for rigging or texture-only changes.
version: 1.0.0
license: MIT
tags: [blender, modeling, mesh]
---

# Blender modeling

Start from the asset contract and target engine. Prefer non-destructive modifiers, apply them only at a declared boundary, and keep topology readable at the intended camera distance. After booleans/bevels, check non-manifold edges, flipped normals, zero-area faces, self-intersections, scale, and object origins. Separate visible geometry from collision/export geometry when needed.

For automation, prefer data APIs or `bmesh` over context-sensitive operators. Finish with a low-cost viewport or headless validation and record polygon/vertex counts, modifier stack, and export assumptions.

