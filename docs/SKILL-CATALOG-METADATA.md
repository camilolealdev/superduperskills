# Skill catalog metadata

SuperDuperSkills keeps `skills-catalog.json` unchanged for existing consumers.
The additive `skills-catalog.metadata.json` sidecar adds structured metadata
without changing the legacy `name -> [category, description]` contract.

## Build

```powershell
python scripts/build_catalog_metadata.py
python scripts/build_catalog_metadata.py --check
```

For reproducible output, pass `--generated-at` or set `SOURCE_DATE_EPOCH`.
The JSON Schema is [`schemas/skill-catalog-metadata.schema.json`](../schemas/skill-catalog-metadata.schema.json).

## Per-skill contract

- `provenance`: source kind, repository/source reference and bundled path. A
  `catalog-only` entry is present in the index but has no local artifact or
  declared upstream source, so it is never presented as verified provenance.
- `license`: declared or detected license, evidence path, or explicit `unknown`.
- `agents`: declared compatible agents when the skill frontmatter provides them.
  Missing declarations are reported as `not-declared`, never guessed.
- `providers`: declared model/provider compatibility, with the same conservative
  treatment of missing data.
- `artifact`: local path, SHA-256 of `SKILL.md`, and declared/lockfile version.
- `audit`: structural checks performed by the builder and an independent
  `security_status` which remains `not-run` until a security scanner runs.
- `freshness`: local modification time, age, stale threshold and optional
  upstream update timestamp.

## Compatibility and semantics

The sidecar is metadata, not an installation lockfile and not proof that a
skill is safe. `structural-pass` means the local artifact has the expected
frontmatter/file shape; it does not mean a security audit passed. `unknown`,
`not-declared` and `not-run` are intentional states that preserve provenance
quality instead of turning absent evidence into a claim.

The generated `summary` provides aggregate counts for categories, provenance,
license evidence, structural audit and freshness so CI can enforce coverage
thresholds without reading every skill file.
