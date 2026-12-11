---
name: blender-lookdev-render
description: Develop Blender camera, lighting, HDRI, Cycles/Eevee, toon, color-management, and turntable render setups with explicit quality/performance tradeoffs. Use for look development, product renders, lighting, or final render configuration; do not use for geometry creation.
version: 1.0.0
license: MIT
tags: [blender, render, lookdev, lighting]
---

# Look development and rendering

Start with the viewing intent and required output. Pin camera lens/transform, resolution, frame rate, engine, samples, denoiser, exposure, view transform, transparent background, and color profile. Use a low-cost representative render to catch framing, clipping, noise, missing assets, and color surprises before a final render. Report the quality profile and hardware assumptions; do not equate more samples with better composition.

