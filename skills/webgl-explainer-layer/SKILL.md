---
name: webgl-explainer-layer
description: Add an optional WebGL or 3D layer to an interactive explainer only when depth, lighting, fluids, particles, or spatial motion convey meaning, with capability detection, bounded cost, cleanup, and a useful fallback. Use for meaningful 3D explanation; do not use to decorate a flat diagram.
version: 1.0.0
license: MIT
tags: [webgl, 3d, interactive, performance]
---

# WebGL explainer layer

Reuse `threejs` when appropriate. Detect WebGL capability, device constraints, reduced motion, and visibility before allocating resources. Keep the model framework-neutral, dispose geometries/materials/textures, cap particles and pixel ratio, and provide SVG/HTML text and a static image fallback. Test context loss, resize, keyboard interaction, and low-power behavior before calling the 3D layer complete.

