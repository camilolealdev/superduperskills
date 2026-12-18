# Changelog

All notable changes to SuperDuperSkills are documented here.

## [6.1.0] — 2026-12-08

### Fixed (2026-12-17)

- Restored the missing root metadata catalog and four JSON schemas; repaired CRLF-derived SHA-256 values against the canonical checkout without changing provenance/freshness timestamps.
- Included runtime and Remotion skill artifacts in npm distribution; release audit reports missing artifacts instead of crashing.
- Remotion routing checks word boundaries, exact resolved versions and registered skill names; local-only extensions remain offline.
- Skill distribution retains multiple target locks and refuses to overwrite modified installations unless explicitly forced.
- Marketing registry validation checks individual records without leaking suspected credentials; receipt IDs no longer collide for same-second executions.

### Added

- Portal gap closure for Blender/3D workflows, interactive explainers/anatomy visualization, Remotion routing and marketing-skill governance. The additions are local original bridges with provenance and licensing metadata; upstream content is not copied.
- 18 Blender-oriented skills with CLI/version detection, scene/modeling/material/animation/render/export lanes, pipeline guidance and QA gates.
- 10 interactive-explainer skills, including anatomy education, deterministic visual mechanisms, WebGL/SVG fallbacks, accessibility contracts, audits and printable exports.
- Offline-first `scripts/remotion_router.py` plus Remotion registry/configuration for version-aware routing, compatibility checks, install plans and drift checks.
- Marketing source/alias/guide registries, conservative upstream-version reporting and redacted trace receipts for reproducible marketing workflows.
- Runtime Core v1: deterministic skill discovery, context compilation, provider capability checks, privacy-aware routing, budget controls, fallback planning, structured-output repair and evidence gates.
- Nineteen provider-neutral Runtime Core skills, including routing, cost/token optimization, quality validation and regression tooling.
- Configurable profiles in `config/profiles.yaml`, hard policies in `config/policies.yaml` and provider declarations in `config/providers.yaml`.
- `sds runtime plan` and `sds runtime doctor` commands, plus a reproducible `release-audit` gate.
- Model policy routing and retry/fallback circuit breaking with explicit idempotency and ambiguous-outcome safeguards.
- Additive `skills-catalog.metadata.json` sidecar with provenance, license, agents, providers, SHA-256 artifacts, structural audit and freshness signals.
- Offline skill distribution commands: `sds find`, `sds add`, `sds use` and `sds check`, with project agent targets and `SKILLS-LOCK.json` drift detection.
- Web catalog facets, shareable skill detail URLs, installation commands and metadata-aware fallback for legacy catalogs.

### Changed

- Core execution suite expanded from 37 to 45 invariant skills; active manifest now contains 62 skills.
- NPM packaging now ships Runtime Core configuration and includes a standard `npm test` command.
- Documentation, catalog metadata and package metadata now target the 6.1.0 release.
- README, site onboarding and release checks are aligned to 28 catalog categories and 45 core skills.

### Verification

- Unit tests cover Runtime Core planning, provider boundaries, routing, fallback and circuit breaking.
- Release checks validate version coherence, manifests, required configuration, package inclusion and secret-free provider declarations.

## [6.0.9]

Previous release. See the repository history for details.
