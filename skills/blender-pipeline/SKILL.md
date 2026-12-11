---
name: blender-pipeline
description: Automate Blender batch jobs for scene generation, conversion, renders, validation, and artifact collection with isolated workspaces and bounded retries. Use for CI, asset farms, batch processing, or headless pipelines; do not use for a single interactive edit.
version: 1.0.0
license: MIT
tags: [blender, pipeline, automation, ci]
---

# Blender pipeline

Make every batch job explicit: input manifest, Blender executable, version, script, arguments, output directory, timeout, retry policy, and report path. Use one temporary workspace per job, preserve logs, return non-zero on failure, and make retries idempotent. Separate preparation, render/export, and QA so a failed render cannot be mistaken for a valid asset.

