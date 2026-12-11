---
name: remotion-skill-sync
description: Synchronize Remotion agent skills with explicit source/version tracking, offline-safe previews, compatibility checks, and non-destructive updates. Use when installing, updating, pinning, or auditing Remotion skills; do not use to upgrade application packages by implication.
version: 1.0.0
license: MIT
tags:
  - remotion
  - skills
  - lockfile
  - supply-chain
---

# Remotion skill synchronization

Keep skill installation separate from the Remotion runtime. A skill update may change instructions; it must not silently change `remotion` or `@remotion/*` dependencies.

## Sync protocol

1. Read the current skill directory and project lockfile.
2. Resolve the requested official route and exact source reference.
3. Show a dry-run diff: added, removed, changed, source, version/commit, and compatibility notes.
4. Run frontmatter/structure validation and the project’s relevant tests.
5. Write only into the requested agent target; preserve user edits and keep a backup before replacement.
6. Update the skill lock with source, resolved revision, content hash, installed target, and timestamp.

If an update cannot be resolved offline, return `STALE_OR_UNRESOLVED` with the last known revision instead of inventing a version. Never overwrite a local skill merely because an upstream directory has the same name.

## Acceptance checks

Verify the route is discoverable, the target `SKILL.md` has valid frontmatter, the project package versions remain unchanged, and a representative Remotion command or test still works. Keep the output compact: one route, one diff, one evidence block.

