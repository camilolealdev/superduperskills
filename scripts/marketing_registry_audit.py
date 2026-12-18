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
    # The checked-in registry uses a restricted YAML layout: two-space record
    # IDs and four-space scalar/list fields. Reject incomplete or duplicate
    # records instead of treating a marker anywhere in the document as proof.
    records: Dict[str, Dict[str, str]] = {}
    duplicate = []
    current = None
    inside = False
    for line in text.splitlines():
        if line == "records:":
            inside = True
            continue
        if not inside or not line.strip() or line.lstrip().startswith("#"):
            continue
        record = re.fullmatch(r"  ([a-z0-9][a-z0-9-]*):\s*", line)
        field = re.fullmatch(r"    ([a-z_]+):\s*(.+)", line)
        if record:
            current = record.group(1)
            if current in records:
                duplicate.append(current)
            records.setdefault(current, {})
        elif field and current:
            name, value = field.groups()
            if name in records[current]:
                duplicate.append(f"{current}.{name}")
            records[current][name] = value.strip().strip("\"'")
    required = [marker.rstrip(":") for marker in REQUIRED] + ["read_only_check"]
    missing = [f"{name}.{field}" for name, fields in records.items()
               for field in required if not fields.get(field)]
    invalid_dates = []
    invalid_fields = []
    for name, fields in records.items():
        value = fields.get("last_verified", "")
        try:
            if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
                raise ValueError("invalid date")
            dt.date.fromisoformat(value)
        except ValueError:
            invalid_dates.append(name)
        if not fields.get("source_url", "").startswith("https://"):
            invalid_fields.append(f"{name}.source_url")
        if fields.get("status") not in {"current", "needs-verification", "stale", "blocked", "deprecated"}:
            invalid_fields.append(f"{name}.status")
        if fields.get("read_only_check") != "true":
            invalid_fields.append(f"{name}.read_only_check")
        for field in ("skill_routes", "integration_methods"):
            if not re.fullmatch(r"\[\s*[^\]\s][^\]]*\]", fields.get(field, "")):
                invalid_fields.append(f"{name}.{field}")
    # Never echo a credential into CI or JSON output.
    secrets = re.findall(r"(?:sk-[A-Za-z0-9_-]{12,}|AKIA[A-Z0-9]{12,}|xox[baprs]-[A-Za-z0-9-]+|Bearer\s+[A-Za-z0-9._-]+)", text, re.I)
    return {"status": "PASSED" if records and not any((missing, secrets, invalid_dates, invalid_fields, duplicate)) else "FAILED",
            "file": str(path), "missing": missing, "secret_like_values": ["[REDACTED]"] * len(secrets),
            "invalid_dates": invalid_dates, "invalid_fields": invalid_fields, "duplicates": duplicate, "records": len(records)}



def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Audit marketing guide registry")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    result = audit()
    print(json.dumps(result, ensure_ascii=False, indent=2) if args.json else f"{result['status']}: {result['records']} records")
    return 0 if result["status"] == "PASSED" else 1


if __name__ == "__main__":
    raise SystemExit(main())

