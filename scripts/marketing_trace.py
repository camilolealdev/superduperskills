#!/usr/bin/env python3
"""Create and validate redacted marketing execution receipts."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional

SECRET = re.compile(r"(?i)(sk-[A-Za-z0-9_-]{12,}|AKIA[A-Z0-9]{12,}|Bearer\s+[A-Za-z0-9._-]+|xox[baprs]-[A-Za-z0-9-]+)")


def redact(value: Any) -> Any:
    if isinstance(value, str):
        return SECRET.sub("[REDACTED]", value)
    if isinstance(value, list):
        return [redact(item) for item in value]
    if isinstance(value, dict):
        return {str(key): redact(item) for key, item in value.items() if str(key).lower() not in {"api_key", "token", "password", "secret", "private_key"}}
    return value


def receipt(skill: str, version: str, agent: str, provider: Optional[str] = None) -> Dict[str, Any]:
    started = datetime.now(timezone.utc).replace(microsecond=0).isoformat()
    run_id = "mkt-" + hashlib.sha256((started + skill + agent).encode()).hexdigest()[:12]
    return redact({"run_id": run_id, "started_at": started, "agent": agent, "provider": provider, "model": None, "skill": {"name": skill, "local_version": version, "source_commit": None, "artifact_sha256": None}, "guides_loaded": [], "references_loaded": [], "tools_used": [], "evidence": {"claims": []}, "assumptions": [], "quality_gate": {"status": "blocked", "checks": ["populate evidence before passing"]}, "redaction": {"secrets_removed": True}})


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Create a redacted marketing skill receipt")
    parser.add_argument("skill")
    parser.add_argument("--version", default="unknown")
    parser.add_argument("--agent", default="codex")
    parser.add_argument("--provider", default=None)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    result = receipt(args.skill, args.version, args.agent, args.provider)
    rendered = json.dumps(result, ensure_ascii=False, indent=2) + "\n"
    if args.output:
        args.output.write_text(rendered, encoding="utf-8")
    print(rendered if args.json or not args.output else f"wrote {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

