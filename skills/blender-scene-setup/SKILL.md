---
name: blender-scene-setup
description: Establish a clean Blender scene contract with units, collections, naming, origins, linked assets, relative paths, and deterministic save points. Use before building a reusable Blender asset or production scene; do not use for a quick one-off render with no handoff.
version: 1.0.0
license: MIT
tags: [blender, scene, pipeline]
---

# Blender scene setup

Define the scene before adding detail. Record unit scale, coordinate convention, collection ownership, naming rules, origin policy, active camera, frame range, render engine, color management, and output directory. Keep source assets linked or packed intentionally; never leave accidental absolute paths.

Create a predictable collection tree such as `ASSET`, `RIG`, `LIGHTS`, `CAMERAS`, `FX`, and `EXPORT`. Apply transforms only when the downstream contract requires it. Save a checkpoint after setup and after each destructive operation. A scene is ready for the next lane only when it opens headless, has a named active camera, and its required collections are present.

