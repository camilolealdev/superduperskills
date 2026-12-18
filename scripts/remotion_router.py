#!/usr/bin/env python3
"""Offline-first Remotion route, compatibility, and install-plan helper."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path
from typing import Any, Dict, List, Optional

ROOT = Path(__file__).resolve().parents[1]
OFFICIAL = [
    "remotion-best-practices", "remotion-create", "remotion-markup", "remotion-studio",
    "remotion-render", "remotion-maps", "remotion-elements", "remotion-captions",
    "remotion-saas", "remotion-interactivity", "remotion-docs", "remotion-license",
    "remotion-upgrade", "remotion-multimedia",
]
LOCAL_EXTENSIONS = ["remotion-to-hyperframes", "remotion-video-creation"]
ROUTES = {
    "create": ["remotion-create", "remotion-markup"],
    "video": ["remotion-create", "remotion-markup"],
    "render": ["remotion-render"],
    "export": ["remotion-render"],
    "preview": ["remotion-studio"],
    "studio": ["remotion-studio"],
    "caption": ["remotion-captions"],
    "subtitle": ["remotion-captions"],
    "map": ["remotion-maps"],
    "multimedia": ["remotion-multimedia"],
    "player": ["remotion-saas", "remotion-interactivity"],
    "interactive": ["remotion-interactivity"],
    "element": ["remotion-elements"],
    "license": ["remotion-license"],
    "upgrade": ["remotion-upgrade"],
    "version": ["remotion-upgrade"],
    "docs": ["remotion-docs"],
}
ROUTE_PRIORITY = [
    ("render", ["render", "renderiza", "renderizar", "rendering"]),
    ("export", ["export", "exporta", "exportar"]),
    ("caption", ["caption", "captions"]),
    ("subtitle", ["subtitle", "subtitles", "subtítulo", "subtitulos", "subtítulos"]),
    ("preview", ["preview", "previsualiza", "previsualizar"]),
    ("studio", ["studio"]),
    ("create", ["create", "crear", "crea"]),
    ("video", ["video", "vídeo"]),
    ("map", ["map", "maps", "mapa", "mapas"]),
    ("multimedia", ["multimedia"]),
    ("player", ["player"]),
    ("interactive", ["interactive", "interactivo", "interactividad"]),
    ("element", ["element", "elements"]),
    ("license", ["license", "licencia"]),
    ("upgrade", ["upgrade", "actualiza", "actualizar", "upgradear"]),
    ("version", ["version", "versión"]),
    ("docs", ["docs", "documentación", "documentacion"]),
]
PACKAGE_KEYS = {"remotion", "@remotion/cli", "@remotion/player", "@remotion/captions", "@remotion/media", "@remotion/lambda", "@remotion/transitions"}


def _version(value: Any) -> Optional[str]:
    match = re.search(r"(\d+)(?:\.(\d+))?(?:\.(\d+))?", str(value or ""))
    return ".".join((match.group(1), match.group(2) or "0", match.group(3) or "0")) if match else None


def _major(value: Optional[str]) -> Optional[int]:
    return int(value.split(".")[0]) if value else None


def inspect_project(project_root: Path) -> Dict[str, Any]:
    project_root = project_root.resolve()
    package_path = project_root / "package.json"
    package: Dict[str, Any] = {}
    if package_path.is_file():
        try:
            package = json.loads(package_path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            package = {}
    declared = {}
    for section in ("dependencies", "devDependencies", "peerDependencies", "optionalDependencies"):
        for name, value in package.get(section, {}).items():
            if name == "remotion" or name.startswith("@remotion/"):
                declared[name] = str(value)
    lock = next((name for name in ("package-lock.json", "pnpm-lock.yaml", "yarn.lock", "bun.lock", "bun.lockb") if (project_root / name).is_file()), None)
    resolved = {}
    lock_verified = False
    if lock == "package-lock.json":
        try:
            data = json.loads((project_root / lock).read_text(encoding="utf-8"))
            for key, value in data.get("packages", {}).items():
                name = key[len("node_modules/"):] if key.startswith("node_modules/") else ""
                if (name == "remotion" or name.startswith("@remotion/")) and "/node_modules/" not in name and isinstance(value, dict) and value.get("version"):
                    resolved[name] = str(value["version"])
            lock_verified = bool(resolved)
        except (OSError, ValueError):
            pass
    packages = {name: _version(resolved.get(name) or declared.get(name)) for name in sorted(set(declared) | set(resolved))}
    versions = [v for v in packages.values() if v]
    fully_resolved = bool(packages) and set(declared).issubset(resolved) and lock_verified
    if fully_resolved:
        coherence = "consistent" if len(set(versions)) == 1 and len(versions) == len(packages) else "mixed"
    elif len({_major(v) for v in versions}) > 1:
        coherence = "mixed"
    else:
        coherence = "unverified"
    return {
        "project_root": str(project_root),
        "has_remotion": "remotion" in packages or any(name.startswith("@remotion/") for name in packages),
        "package_manager_lock": lock,
        "packages": packages,
        "project_version": packages.get("remotion") or packages.get("@remotion/cli"),
        "coherence": coherence,
        "lock_verified": lock_verified,
    }


def select(task: str, explicit_skill: Optional[str] = None) -> Dict[str, Any]:
    text = (task or "").lower()
    if explicit_skill:
        selected = [explicit_skill]
        reason = "explicit_skill"
    else:
        selected, reason = [], "no_remotion_signal"
        for keyword, signals in ROUTE_PRIORITY:
            if any(re.search(r"(?<!\w)" + re.escape(signal) + r"(?!\w)", text) for signal in signals):
                if not selected:
                    reason = keyword
                for route in ROUTES[keyword]:
                    if route not in selected:
                        selected.append(route)
        if not selected and "remotion" in text:
            selected = ["remotion-create", "remotion-markup"]
            reason = "remotion_default"
    selected = [name for name in selected if name in OFFICIAL or name in LOCAL_EXTENSIONS]
    if not explicit_skill and "hyperframes" in text and "remotion" in text and "remotion-to-hyperframes" not in selected:
        selected = ["remotion-to-hyperframes"]
    return {"status": "selected" if selected else "not_applicable", "selected": [{"name": name, "reason": reason} for name in selected], "estimated_context_tokens": 450 * len(selected)}


def compatibility(snapshot: Dict[str, Any], skill: str, profile: str = "balanced") -> Dict[str, Any]:
    if skill not in OFFICIAL + LOCAL_EXTENSIONS:
        return {"status": "unknown", "skill": skill, "reason": "skill_not_in_registry"}
    if not snapshot.get("has_remotion"):
        return {"status": "not_installed", "skill": skill, "reason": "No Remotion package detected"}
    if snapshot.get("coherence") == "mixed":
        return {"status": "incompatible" if profile == "strict" else "compatible_with_warning", "skill": skill, "reason": "Remotion packages or lockfile are not coherent"}
    return {"status": "compatible_with_warning", "skill": skill, "reason": "Same local package family detected; exact skill revision is tracked separately"}


def install_plan(snapshot: Dict[str, Any], skill: str, agent: str, profile: str, offline: bool) -> Dict[str, Any]:
    if skill not in OFFICIAL + LOCAL_EXTENSIONS:
        return {"status": "blocked", "skill": skill, "reason": "skill_not_in_registry"}
    if agent not in {"codex", "claude-code", "opencode", "cursor", "gemini-cli"}:
        return {"status": "unsupported_target", "skill": skill, "target_agent": agent}
    if offline or profile == "offline" or skill in LOCAL_EXTENSIONS:
        return {"status": "plan_ready" if (ROOT / "skills" / skill / "SKILL.md").is_file() else "blocked", "skill": skill, "strategy": "bundled", "commands": [], "network_required": False, "requires_confirmation": False}
    if compatibility(snapshot, skill, profile)["status"] == "incompatible":
        return {"status": "incompatible", "skill": skill, "commands": [], "network_required": False}
    if "@remotion/cli" in snapshot.get("packages", {}):
        command = f"npx remotion skills add {skill}"
        strategy = "remotion-cli"
    else:
        command = f"npx skills add remotion-dev/skills --skill {skill} --agent {agent}"
        strategy = "skills-cli"
    return {"status": "plan_ready", "skill": skill, "target_agent": agent, "strategy": strategy, "commands": [command], "network_required": True, "requires_confirmation": True}


def drift(project_root: Path, skill: str, agent: str) -> Dict[str, Any]:
    target_map = {"codex": ".agents/skills", "claude-code": ".claude/skills", "opencode": ".config/opencode/skills", "cursor": ".cursor/skills", "gemini-cli": ".gemini/skills"}
    if skill not in OFFICIAL + LOCAL_EXTENSIONS:
        return {"status": "blocked", "skill": skill, "reason": "skill_not_in_registry"}
    if agent not in target_map:
        return {"status": "unsupported_target", "skill": skill, "target_agent": agent}
    path = project_root / target_map[agent] / skill / "SKILL.md"
    if not path.is_file():
        return {"status": "not_installed", "skill": skill, "path": str(path)}
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    return {"status": "installed", "skill": skill, "path": str(path), "sha256": digest}


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Offline-first Remotion route and compatibility helper")
    parser.add_argument("action", choices=["inspect", "route", "compat", "install-plan", "check"])
    parser.add_argument("task", nargs="*", default=[])
    parser.add_argument("--project", default=".")
    parser.add_argument("--skill", default=None)
    parser.add_argument("--agent", default="codex")
    parser.add_argument("--profile", choices=["strict", "balanced", "fast", "offline"], default="balanced")
    parser.add_argument("--offline", action="store_true")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    project = Path(args.project)
    snapshot = inspect_project(project)
    task = " ".join(args.task)
    if args.action == "inspect":
        result = snapshot
    elif args.action == "route":
        result = select(task, args.skill)
    elif args.action == "compat":
        skill = args.skill or (select(task).get("selected") or [{"name": "remotion-best-practices"}])[0]["name"]
        result = compatibility(snapshot, skill, args.profile)
    elif args.action == "install-plan":
        skill = args.skill or (select(task).get("selected") or [{"name": "remotion-best-practices"}])[0]["name"]
        result = install_plan(snapshot, skill, args.agent, args.profile, args.offline)
    else:
        if not args.skill:
            parser.error("--skill is required for check")
        result = drift(project.resolve(), args.skill, args.agent)
    print(json.dumps(result, ensure_ascii=False, indent=2) if args.json else result)
    return 0 if result.get("status") not in {"blocked", "incompatible", "unsupported_target"} else 1


if __name__ == "__main__":
    raise SystemExit(main())

