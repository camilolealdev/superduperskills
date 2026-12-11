---
name: blender-cli
description: Configure and run Blender from the command line across Windows, macOS, and Linux, including version detection, headless Python execution, reproducible render commands, and safe multi-agent installation handoffs. Use when Blender must run from a terminal or CI; do not use for purely visual advice without execution.
version: 1.0.0
license: MIT
tags:
  - blender
  - cli
  - headless
  - ci
---

# Blender CLI and environment contract

This local skill complements `blender-skills`. It handles the executable boundary, not modeling decisions.

## Detect before configuring

Run the least expensive checks first:

```text
blender --version
where blender                 # Windows
which blender                 # macOS/Linux
blender --background --python-expr "import bpy; print(bpy.app.version_string)"
```

Record the resolved executable, `bpy.app.version_string`, Python ABI, render engine, and whether the run has GPU access. Do not infer compatibility from the operating system name.

## Reproducible command shape

Prefer explicit paths and a copied source file:

```text
blender --background input.blend --python scripts/build_scene.py -- --output output.blend
blender --background output.blend --python scripts/qa_scene.py -- --report reports/blender-qa.json
blender --background output.blend --engine BLENDER_EEVEE_NEXT --render-frame 1 --render-output renders/frame-####
```

The `--` separator belongs between Blender arguments and script arguments. Scripts must be idempotent, fail non-zero on a failed invariant, and never delete arbitrary files.

## Version and installation policy

- Pin a Blender major/minor when a `.blend`, add-on, shader, or Geometry Nodes asset depends on it.
- Prefer the repository's documented installer or the upstream project CLI when the user explicitly asks to install skills; do not silently install global packages.
- Keep skill installation separate from Blender binary installation. A skill can describe a workflow even when Blender is unavailable.
- If several agents use Blender, each one reports the same executable/version and uses isolated temporary output directories.

## Failure handling

Classify failures as executable-not-found, version-incompatible, missing asset, script error, render error, or environment/resource limit. Return the exact command and first actionable error. Do not retry an infinite render or hide a non-zero exit behind a successful wrapper.

