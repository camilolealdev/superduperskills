#!/usr/bin/env python3
"""Build the additive metadata catalog for SuperDuperSkills.

The legacy ``skills-catalog.json`` format is intentionally preserved.  This
builder creates a sidecar catalog with provenance and quality signals so
consumers can opt into richer metadata without breaking existing clients.
"""

from __future__ import annotations

import argparse
import ast
import hashlib
import json
import os
import re
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, Iterable, List, Mapping, Optional, Tuple


SCHEMA_VERSION = "1.0.0"
DEFAULT_STALE_AFTER_DAYS = 180
LEGACY_FILENAME = "skills-catalog.json"
DEFAULT_OUTPUT = "skills-catalog.metadata.json"


def _iso_now() -> str:
    """Return a reproducible timestamp when SOURCE_DATE_EPOCH is available."""

    epoch = os.environ.get("SOURCE_DATE_EPOCH")
    if epoch:
        return datetime.fromtimestamp(int(epoch), tz=timezone.utc).isoformat()
    return datetime.now(timezone.utc).isoformat()


def _relative(path: Optional[Path], root: Path) -> Optional[str]:
    if path is None:
        return None
    # Avoid resolving every skill path on Windows/network-backed workspaces.
    # The builder already normalizes ``root`` once, and all paths originate
    # from that root, so a lexical relative path is both safe and much faster.
    return Path(os.path.relpath(str(path), str(root))).as_posix()


def _unquote(value: str) -> str:
    value = value.strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "'\"":
        return value[1:-1]
    return value


def _parse_value(value: str) -> Any:
    """Parse the small YAML subset used by SKILL.md frontmatter."""

    value = value.strip()
    if value in ("", "null", "Null", "NULL", "~"):
        return None
    if value.lower() in ("true", "false"):
        return value.lower() == "true"
    if value[:1] in "[{" and value[-1:] in "]}":
        for parser in (json.loads, ast.literal_eval):
            try:
                return parser(value)
            except (ValueError, SyntaxError, json.JSONDecodeError):
                pass
        if value.startswith("[") and value.endswith("]"):
            # Accept the common YAML shorthand ``[codex, claude-code]``
            # without pretending unquoted hyphenated values are Python.
            return [_unquote(item.strip()) for item in value[1:-1].split(",") if item.strip()]
    return _unquote(value)


def _fold_block(lines: List[str], start: int, indent: int) -> Tuple[str, int]:
    values: List[str] = []
    index = start
    while index < len(lines):
        line = lines[index]
        if line.strip() and len(line) - len(line.lstrip()) < indent:
            break
        values.append(line.strip())
        index += 1
    return " ".join(value for value in values if value), index - 1


def parse_frontmatter(text: str) -> Dict[str, Any]:
    """Parse name, description and metadata without requiring PyYAML."""

    if not text.startswith("---"):
        return {"name": None, "description": "", "metadata": {}}
    match = re.search(r"^---\s*\n(.*?)\n---(?:\s*\n|$)", text, re.DOTALL)
    if not match:
        return {"name": None, "description": "", "metadata": {}}

    lines = match.group(1).splitlines()
    name: Optional[str] = None
    description = ""
    metadata: Dict[str, Any] = {}
    in_metadata = False
    metadata_indent: Optional[int] = None

    index = 0
    while index < len(lines):
        line = lines[index]
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            index += 1
            continue
        indent = len(line) - len(line.lstrip())

        if indent == 0 and stripped == "metadata:":
            in_metadata = True
            metadata_indent = None
            index += 1
            continue
        if in_metadata and metadata_indent is not None and indent < metadata_indent:
            in_metadata = False
        if in_metadata:
            if metadata_indent is None:
                metadata_indent = indent
            if indent >= metadata_indent:
                nested = re.match(r"^\s*([A-Za-z0-9_-]+):\s*(.*)$", line)
                if nested:
                    key, raw = nested.groups()
                    if raw in (">", ">-", ">+", "|", "|-", "|+"):
                        parsed, index = _fold_block(lines, index + 1, indent + 1)
                        metadata[key] = parsed
                    else:
                        metadata[key] = _parse_value(raw)
                    index += 1
                    continue
        top = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", line)
        if top and indent == 0:
            key, raw = top.groups()
            if key == "name":
                name = str(_parse_value(raw) or "")
            elif key == "description":
                if raw in (">", ">-", ">+", "|", "|-", "|+"):
                    description, index = _fold_block(lines, index + 1, 1)
                else:
                    description = str(_parse_value(raw) or "")
        index += 1

    return {"name": name, "description": " ".join(description.split()), "metadata": metadata}


def _as_list(value: Any) -> List[str]:
    if value is None:
        return []
    if isinstance(value, (list, tuple, set)):
        return [str(item).strip() for item in value if str(item).strip()]
    text = str(value).strip()
    if not text:
        return []
    if "," in text:
        return [part.strip() for part in text.split(",") if part.strip()]
    return [text]


def _normalize_repository(value: Any) -> Optional[str]:
    if not value:
        return None
    raw = str(value).strip().strip("'\"")
    if re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", raw):
        return f"https://github.com/{raw}"
    if raw.startswith("git+"):
        raw = raw[4:]
    if raw.endswith(".git"):
        raw = raw[:-4]
    return raw or None


def _load_lock(root: Path) -> Mapping[str, Any]:
    path = root / "skills-lock.json"
    if not path.is_file():
        return {}
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    return value.get("skills", {}) if isinstance(value, dict) else {}


def _license_for(skill_dir: Path, root: Path, declared: Any) -> Dict[str, Any]:
    if declared:
        return {
            "id": str(declared),
            "status": "declared",
            "evidence": _relative(skill_dir / "SKILL.md", root),
        }
    candidates = sorted(
        path for path in skill_dir.iterdir()
        if path.is_file() and path.name.upper().startswith(("LICENSE", "COPYING"))
    ) if skill_dir.is_dir() else []
    if candidates:
        text = candidates[0].read_text(encoding="utf-8", errors="replace")[:4000].lower()
        license_id = None
        if "apache license" in text:
            license_id = "Apache-2.0"
        elif "mit license" in text:
            license_id = "MIT"
        elif "gnu general public license" in text or " gpl " in f" {text} ":
            license_id = "GPL"
        return {
            "id": license_id,
            "status": "detected" if license_id else "evidence-unclassified",
            "evidence": _relative(candidates[0], root),
        }
    return {"id": None, "status": "unknown", "evidence": None}


def _freshness(skill_file: Optional[Path], generated_at: str) -> Dict[str, Any]:
    if skill_file is None or not skill_file.is_file():
        return {
            "status": "unknown",
            "last_modified": None,
            "age_days": None,
            "stale_after_days": DEFAULT_STALE_AFTER_DAYS,
            "source_last_updated": None,
        }
    modified = datetime.fromtimestamp(skill_file.stat().st_mtime, tz=timezone.utc)
    generated = datetime.fromisoformat(generated_at.replace("Z", "+00:00"))
    age_days = max(0, (generated - modified).days)
    return {
        "status": "current" if age_days <= DEFAULT_STALE_AFTER_DAYS else "stale",
        "last_modified": modified.isoformat(),
        "age_days": age_days,
        "stale_after_days": DEFAULT_STALE_AFTER_DAYS,
        "source_last_updated": None,
    }


def _iter_skill_files(root: Path) -> Iterable[Tuple[str, Path, Dict[str, Any]]]:
    skills_root = root / "skills"
    if not skills_root.is_dir():
        return
    for skill_file in sorted(skills_root.glob("*/SKILL.md"), key=lambda path: path.parent.name.lower()):
        try:
            text = skill_file.read_text(encoding="utf-8")
        except OSError:
            continue
        frontmatter = parse_frontmatter(text)
        name = str(frontmatter.get("name") or skill_file.parent.name)
        yield name, skill_file, {"text": text, **frontmatter}


def build_catalog(root: Path, generated_at: Optional[str] = None) -> Dict[str, Any]:
    root = root.resolve()
    generated_at = generated_at or _iso_now()
    legacy_path = root / LEGACY_FILENAME
    legacy = json.loads(legacy_path.read_text(encoding="utf-8"))
    if not isinstance(legacy, dict):
        raise ValueError(f"{LEGACY_FILENAME} must remain an object mapping names to [category, description]")

    lock = _load_lock(root)
    physical: Dict[str, Tuple[Path, Dict[str, Any]]] = {}
    for name, path, parsed in _iter_skill_files(root):
        physical.setdefault(name, (path, parsed))

    entries: Dict[str, Any] = {}
    for name in sorted(legacy, key=str.lower):
        value = legacy[name]
        if not isinstance(value, list) or len(value) < 2:
            raise ValueError(f"legacy catalog entry for {name!r} is not [category, description]")
        category, description = str(value[0]), str(value[1])
        skill_file, parsed = physical.get(name, (None, {"metadata": {}, "description": ""}))
        metadata = parsed.get("metadata") or {}
        lock_entry = lock.get(name, {}) if isinstance(lock, Mapping) else {}
        lock_entry = lock_entry if isinstance(lock_entry, Mapping) else {}
        source_value = metadata.get("repository") or metadata.get("source") or metadata.get("repo")
        repository = _normalize_repository(source_value)
        source_type = str(lock_entry.get("sourceType") or "").lower()
        lock_source = lock_entry.get("source")
        if not repository and lock_source:
            repository = _normalize_repository(lock_source)
        provenance_kind = "declared" if source_value else (
            "github" if source_type == "github" else ("bundled" if skill_file else "catalog-only")
        )
        provenance = {
            "kind": provenance_kind,
            "repository": repository,
            "source_ref": lock_source or source_value,
            "source_type": lock_entry.get("sourceType") or ("frontmatter" if source_value else "bundled"),
            "path": _relative(skill_file, root),
        }

        raw_agents = metadata.get("agents") or metadata.get("supported_agents") or metadata.get("compatibility")
        raw_providers = metadata.get("providers") or metadata.get("provider") or metadata.get("model_provider")
        agents = _as_list(raw_agents)
        providers = _as_list(raw_providers)
        valid_frontmatter = bool(skill_file and parsed.get("name") and parsed.get("description"))
        checks = ["catalog-entry"]
        if skill_file:
            checks.append("skill-file")
        if parsed.get("name"):
            checks.append("frontmatter-name")
        if parsed.get("description"):
            checks.append("frontmatter-description")

        digest = None
        if skill_file and skill_file.is_file():
            digest = hashlib.sha256(skill_file.read_bytes()).hexdigest()
        version = metadata.get("version") or lock_entry.get("version") or lock_entry.get("revision")
        entries[name] = {
            "name": name,
            "category": category,
            "description": description,
            "provenance": provenance,
            "license": _license_for(skill_file.parent if skill_file else root / "_missing", root, metadata.get("license")),
            "agents": {
                "declared": agents,
                "status": "declared" if agents else "not-declared",
                "evidence": "frontmatter.metadata" if agents else None,
            },
            "providers": {
                "declared": providers,
                "status": "declared" if providers else "not-declared",
                "evidence": "frontmatter.metadata" if providers else None,
            },
            "artifact": {
                "path": _relative(skill_file, root),
                "sha256": digest,
                "version": str(version) if version is not None else None,
            },
            "audit": {
                "status": "structural-pass" if valid_frontmatter else "structural-fail",
                "security_status": "not-run",
                "checked_at": generated_at,
                "checks": checks,
            },
            "freshness": _freshness(skill_file, generated_at),
        }

    counters = {
        "categories": dict(sorted(Counter(item["category"] for item in entries.values()).items())),
        "provenance_kinds": dict(sorted(Counter(item["provenance"]["kind"] for item in entries.values()).items())),
        "license_statuses": dict(sorted(Counter(item["license"]["status"] for item in entries.values()).items())),
        "audit_statuses": dict(sorted(Counter(item["audit"]["status"] for item in entries.values()).items())),
        "freshness_statuses": dict(sorted(Counter(item["freshness"]["status"] for item in entries.values()).items())),
    }
    return {
        "schema_version": SCHEMA_VERSION,
        "generated_at": generated_at,
        "backward_compatible_with": LEGACY_FILENAME,
        "freshness_policy": {"stale_after_days": DEFAULT_STALE_AFTER_DAYS, "source_last_updated": "optional"},
        "summary": {"total_skills": len(entries), **counters},
        "skills": entries,
    }


def write_catalog(root: Path, output: Path, generated_at: Optional[str] = None) -> Dict[str, Any]:
    catalog = build_catalog(root, generated_at=generated_at)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(catalog, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return catalog


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Build the additive skill metadata catalog")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--output", type=Path, default=None)
    parser.add_argument("--generated-at", default=None, help="UTC ISO timestamp for reproducible builds")
    parser.add_argument("--check", action="store_true", help="Fail if the existing sidecar is stale")
    args = parser.parse_args(argv)
    root = args.root.resolve()
    output = (args.output or (root / DEFAULT_OUTPUT)).resolve()
    if args.check:
        if not output.is_file():
            print(f"Missing metadata catalog: {output}")
            return 1
        existing = json.loads(output.read_text(encoding="utf-8"))
        generated_at = args.generated_at or existing.get("generated_at")
        expected = build_catalog(root, generated_at=generated_at)
        if existing != expected:
            print(f"Metadata catalog is stale: {output}")
            return 1
        print(f"Metadata catalog is current: {output}")
        return 0
    catalog = write_catalog(root, output, generated_at=args.generated_at)
    print(f"Wrote {len(catalog['skills'])} skill metadata entries to {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
