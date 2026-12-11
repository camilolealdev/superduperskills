#!/usr/bin/env python3
"""Audit the checked-in marketing guide registry with stdlib-only checks."""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
from pathlib import Path
from typing import Any, Dict, List, Optional

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "config" / "marketing-guide-registry.yaml"
REQUIRED = ("title:", "skill_routes:", "source_url:", "license:", "integration_methods:", "last_verified:", "status:")


def audit(path: Path = REGISTRY) -> Dict[str, Any]:
    text = path.read_text(encoding="utf-8") if path.is_file() else ""
    missing = [marker for marker in REQUIRED if marker not in text]
    secrets = sorted(set(re.findall(r"(?:sk-[A-Za-z0-9]{12,}|AKIA[A-Z0-9]{12,}|xox[baprs]-[A-Za-z0-9-]+)", text)))
    dates = re.findall(r"last_verified:\s*[\"']?(\d{4}-\d{2}-\d{2})", text)
    invalid_dates = []
    for value in dates:
        try:
            dt.date.fromisoformat(value)
        except ValueError:
            invalid_dates.append(value)
    return {"status": "PASSED" if path.is_file() and not missing and not secrets and not invalid_dates else "FAILED", "file": str(path), "missing": missing, "secret_like_values": secrets, "invalid_dates": invalid_dates, "records": len(re.findall(r"^  [a-z0-9][a-z0-9-]+:\s*$", text, re.MULTILINE))}


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Audit marketing guide registry")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    result = audit()
    print(json.dumps(result, ensure_ascii=False, indent=2) if args.json else f"{result['status']}: {result['records']} records")
    return 0 if result["status"] == "PASSED" else 1


if __name__ == "__main__":
    raise SystemExit(main())

