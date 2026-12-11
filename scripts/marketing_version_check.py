#!/usr/bin/env python3
"""Compare local marketing skill metadata without network access."""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from typing import Any, Dict, List, Optional

ROOT = Path(__file__).resolve().parents[1]
KNOWN_UPSTREAM_ONLY = {"attribution", "conversion-tracking", "link-building", "marketing-council", "marketing-loops", "marketing-plan", "offers", "reverse-engineer-marketing"}


def local_version(path: Path) -> Optional[str]:
    try:
        text = path.read_text(encoding="utf-8")
    except OSError:
        return None
    match = re.search(r"^version:\s*[\"']?([^\"'\s]+)", text, re.MULTILINE)
    return match.group(1) if match else None


def audit(root: Path = ROOT) -> Dict[str, Any]:
    names = []
    for path in (root / "skills").iterdir():
        if path.is_dir() and path.name not in {"_jutsu"} and (path / "SKILL.md").is_file():
            text = (path / "SKILL.md").read_text(encoding="utf-8", errors="ignore")[:1800]
            if re.search(r"marketing|copywrit|seo|conversion|campaign|growth|ads|cro|brand|content", text, re.I):
                names.append(path.name)
    records = []
    for name in sorted(set(names) | KNOWN_UPSTREAM_ONLY):
        path = root / "skills" / name / "SKILL.md"
        if name in KNOWN_UPSTREAM_ONLY and not path.is_file():
            records.append({"name": name, "status": "upstream-only", "local_version": None})
        else:
            version = local_version(path)
            records.append({"name": name, "status": "unverified" if version else "local-only", "local_version": version})
    counts: Dict[str, int] = {}
    for item in records:
        counts[item["status"]] = counts.get(item["status"], 0) + 1
    return {"status": "PASS", "policy": "name matches are unverified until commit/hash comparison", "counts": counts, "skills": records}


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Audit local marketing skill version/provenance state")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    result = audit()
    print(json.dumps(result, ensure_ascii=False, indent=2) if args.json else f"{result['status']}: {result['counts']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

