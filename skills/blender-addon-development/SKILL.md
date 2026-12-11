---
name: blender-addon-development
description: Design and test Blender add-ons or extensions with isolated operators, properties, panels, registration, version guards, and safe file operations. Use when building a bpy add-on or Blender extension; do not use for one-off scene scripts.
version: 1.0.0
license: MIT
tags: [blender, bpy, addon, extension]
---

# Blender add-on development

Define supported Blender versions and the install boundary first. Keep registration/unregistration symmetric, operators narrow, properties typed, and file/network operations explicit. Validate a clean enable/disable cycle, a representative operator, error messages, and migration behavior for saved scenes. Keep add-on code separate from user assets and do not claim compatibility without running the declared version gate.

