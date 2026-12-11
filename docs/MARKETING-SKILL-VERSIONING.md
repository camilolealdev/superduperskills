# Marketing skill versioning and guide registry

The repository now treats marketing guidance as versioned, source-aware input rather than a name match. The local layer is original and metadata-only; it does not copy the guides from [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills).

## Operational files

- [`config/marketing-skill-sources.yaml`](../config/marketing-skill-sources.yaml): upstream signal, missing-name list, and conservative status policy.
- [`config/marketing-skill-aliases.yaml`](../config/marketing-skill-aliases.yaml): legacy-to-canonical route map and context precedence.
- [`config/marketing-guide-registry.yaml`](../config/marketing-guide-registry.yaml): guide source, route, license status, method, and freshness.
- [`scripts/marketing_version_check.py`](../scripts/marketing_version_check.py): offline local inventory; a matching name remains `unverified` until commit/hash evidence exists.
- [`scripts/marketing_registry_audit.py`](../scripts/marketing_registry_audit.py): required fields, dates, and secret-like value gate.
- [`scripts/marketing_trace.py`](../scripts/marketing_trace.py): small redacted execution receipt.

## Commands

```powershell
python scripts/marketing_version_check.py --json
python scripts/marketing_registry_audit.py --json
python scripts/marketing_trace.py copywriting --version 1.0.0 --json
```

A guide is not `current` without a source, verification date, and evidence. An execution receipt records the skill/version, guides, references, evidence, assumptions, and quality gate without persisting secrets or raw prompts.

