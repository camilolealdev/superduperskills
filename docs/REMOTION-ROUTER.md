# Remotion router and sync

The local Remotion layer covers the official 14-name signal without copying upstream instructions. The registry is in [`config/remotion-skills.yaml`](../config/remotion-skills.yaml), the schema is in [`schemas/remotion-skills.schema.json`](../schemas/remotion-skills.schema.json), and the offline-first implementation is [`scripts/remotion_router.py`](../scripts/remotion_router.py).

## Examples

```powershell
python scripts/remotion_router.py inspect --project . --json
python scripts/remotion_router.py route "renderiza un video con subtítulos" --project . --json
python scripts/remotion_router.py compat --skill remotion-render --project . --profile strict --json
python scripts/remotion_router.py install-plan --skill remotion-render --agent codex --project . --json
python scripts/remotion_router.py check --skill remotion-render --agent codex --project . --json
```

The router detects `package.json` and common lockfiles, distinguishes project package versions from skill revisions, and generates an auditable plan before any network installation. Offline mode uses only bundled skills and never executes external commands.

