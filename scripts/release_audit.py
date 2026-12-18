#!/usr/bin/env python3
"""Small, dependency-free release gate for SuperDuperSkills.

This checks the files that make a release usable before publishing. It does not
publish, contact providers, or execute an untrusted skill.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional


VERSION_PATTERN = re.compile(r"(?<![0-9])6\.0\.[0-9](?![0-9])")
SECRET_PATTERN = re.compile(r"(?i)(?:sk-[A-Za-z0-9_-]{20,}|AIza[0-9A-Za-z_-]{20,}|-----BEGIN [A-Z ]+ PRIVATE KEY-----)")
RUNTIME_SKILLS = (
    "skill-routing-contract", "skill-pack-compiler", "config-profile-manager",
    "budget-aware-execution", "context-relevance-pruner", "prefix-cache-optimizer",
    "semantic-cache-policy", "tool-call-minimizer", "provider-capability-registry",
    "provider-adapter-normalizer", "model-policy-router", "model-fallback-cascade",
    "provider-health-monitor", "local-model-fallback", "structured-output-repair",
    "evidence-grounding-gate", "multilingual-equivalence", "cost-quality-benchmark",
    "trace-replay-regression",
)
SPECIALIST_SKILL_PACKAGES = tuple(
    f"skills/{name}"
    for name in (
        "anatomy-explainer", "anatomy-visualization",
        "blender-addon-development", "blender-asset-qa", "blender-character-animation",
        "blender-cli", "blender-clothing-hair", "blender-environment-simulation",
        "blender-export-optimization", "blender-geometry-nodes", "blender-lookdev-render",
        "blender-modeling", "blender-pipeline", "blender-qa", "blender-scene-setup",
        "blender-sculpt-retopology", "blender-skills", "blender-texture-baking",
        "blender-uv-materials", "blender-workflow-recipes",
        "interaction-accessibility-contract", "interactive-explainer", "interactive-model-builder",
        "printable-explainer-export", "svg-explainer-craft", "visual-explainer-audit",
        "visual-mechanism-planner", "webgl-explainer-layer",
        "remotion-version-router", "remotion-skill-sync", "remotion-elements", "remotion-license",
        "marketing-guide-registry", "marketing-skill-versioning", "marketing-skill-traceability",
    )
)


def _check(name: str, ok: bool, detail: str) -> Dict[str, Any]:
    return {"name": name, "ok": bool(ok), "detail": detail}


def _load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def _iter_required(root: Path) -> Iterable[Path]:
    return (
        root / "package.json",
        root / "package-lock.json",
        root / "bin" / "superduperskills.js",
        root / "scripts" / "superduper_cli.py",
        root / "scripts" / "runtime_core.py",
        root / "scripts" / "model_policy_router.py",
        root / "scripts" / "model_fallback_cascade.py",
        root / "config" / "profiles.yaml",
        root / "config" / "policies.yaml",
        root / "config" / "providers.yaml",
        root / "CHANGELOG.md",
        root / "docs" / "RUNTIME-CORE-V1.md",
        root / "skills-catalog.json",
        root / "docs" / "skills-catalog.json",
        root / "skills-catalog.metadata.json",
        root / "docs" / "skills-catalog.metadata.json",
        root / "config" / "remotion-skills.yaml",
        root / "config" / "marketing-skill-sources.yaml",
        root / "config" / "marketing-skill-aliases.yaml",
        root / "config" / "marketing-guide-registry.yaml",
        root / "schemas" / "remotion-skills.schema.json",
        root / "schemas" / "marketing-skill-source.schema.json",
        root / "schemas" / "marketing-guide-record.schema.json",
        root / "schemas" / "marketing-skill-trace.schema.json",
        root / "scripts" / "remotion_router.py",
        root / "scripts" / "marketing_version_check.py",
        root / "scripts" / "marketing_registry_audit.py",
        root / "scripts" / "marketing_trace.py",
        root / "docs" / "CREATIVE-3D-COVERAGE.md",
        root / "docs" / "INTERACTIVE-EXPLAINERS.md",
        root / "docs" / "REMOTION-ROUTER.md",
        root / "docs" / "MARKETING-SKILL-VERSIONING.md",
    )


def run_audit(root: Path, expected_version: Optional[str] = None) -> Dict[str, Any]:
    root = root.resolve()
    missing_required = [_check("required-files", False, str(path.relative_to(root))) for path in _iter_required(root) if not path.is_file()]
    if missing_required:
        return {"status": "BLOCKED", "version": expected_version or "unknown", "checks": missing_required, "failed": missing_required}
    package = _load_json(root / "package.json")
    lock = _load_json(root / "package-lock.json")
    manifest = _load_json(root / ".agents" / "ACTIVE-SKILLS.json")
    version = expected_version or str(package.get("version", ""))
    checks: List[Dict[str, Any]] = []

    checks.extend(
        _check("required-files", path.is_file(), str(path.relative_to(root)))
        for path in _iter_required(root)
    )
    checks.append(_check("package-lock-version", lock.get("version") == version and lock.get("packages", {}).get("", {}).get("version") == version, f"expected {version}"))
    checks.append(_check("package-version", package.get("version") == version, f"expected {version}"))

    cli_text = (root / "scripts" / "superduper_cli.py").read_text(encoding="utf-8")
    node_text = (root / "bin" / "superduperskills.js").read_text(encoding="utf-8")
    active_text = (root / ".agents" / "opencode-active.json").read_text(encoding="utf-8")
    checks.append(_check("version-coherence", all(f'"{version}"' in text or f"'{version}'" in text for text in (cli_text, node_text, active_text)), f"runtime files contain {version}"))

    package_files = set(package.get("files", []))
    checks.append(_check("runtime-skills-packaged", all(f"skills/{name}" in package_files for name in RUNTIME_SKILLS), "runtime skill artifacts are npm-packaged"))
    checks.append(_check("runtime-config-packaged", "config" in package_files, "package.json files includes config"))
    checks.append(_check("runtime-scripts-packaged", "scripts" in package_files, "package.json files includes scripts"))
    checks.append(_check("catalog-metadata-packaged", "skills-catalog.metadata.json" in package_files, "package.json files includes catalog metadata"))
    checks.append(_check("specialist-skills-packaged", all(item in package_files for item in SPECIALIST_SKILL_PACKAGES), "selected Blender, explainer, Remotion and marketing bridges are npm-packaged"))
    checks.append(_check("test-command", package.get("scripts", {}).get("test") == 'python -m unittest discover -s tests -p "test_*.py"', "npm test invokes unittest discovery"))

    active = manifest.get("active", manifest.get("active_skills", []))
    active_names = [item.get("name") for item in active if isinstance(item, dict)]
    missing = [name for name in active_names if not (root / "skills" / str(name) / "SKILL.md").is_file()]
    declared_count = manifest.get("active_count", len(active_names))
    core_count = manifest.get("core_count", sum(1 for item in active if isinstance(item, dict) and item.get("is_core") is True))
    checks.append(_check("active-manifest", not missing and len(active_names) == declared_count, f"active={len(active_names)} missing={missing[:3]}"))
    checks.append(_check("core-manifest", core_count == 45, f"core_count={core_count}"))

    malformed_runtime_skills = []
    for name in RUNTIME_SKILLS:
        path = root / "skills" / name / "SKILL.md"
        text = path.read_text(encoding="utf-8") if path.is_file() else ""
        if not (text.startswith("---") and re.search(r"(?m)^name:\s*", text) and re.search(r"(?m)^description:\s*", text)):
            malformed_runtime_skills.append(name)
    checks.append(_check("runtime-skill-contract", not malformed_runtime_skills, f"malformed={malformed_runtime_skills}"))

    bridge_names = [
        "blender-skills", "blender-cli", "blender-qa", "blender-asset-qa", "blender-pipeline",
        "anatomy-visualization", "interactive-explainer", "interactive-model-builder", "visual-explainer-audit",
        "remotion-version-router", "remotion-skill-sync", "remotion-elements", "remotion-license",
        "marketing-guide-registry", "marketing-skill-versioning", "marketing-skill-traceability",
    ]
    malformed_bridges = [name for name in bridge_names if not (root / "skills" / name / "SKILL.md").is_file()]
    checks.append(_check("portal-bridge-contract", not malformed_bridges, f"missing={malformed_bridges}"))
    catalog = _load_json(root / "skills-catalog.json")
    expected_categories = {"CREATIVE_3D", "INTERACTIVE_EXPLAINERS"}
    present_categories = {value[0] for value in catalog.values() if isinstance(value, list) and value}
    checks.append(_check("portal-categories", expected_categories.issubset(present_categories), f"present={sorted(expected_categories & present_categories)}"))
    checks.append(_check("marketing-guide-secrets", all(SECRET_PATTERN.search((root / name).read_text(encoding="utf-8")) is None for name in ("config/marketing-skill-sources.yaml", "config/marketing-skill-aliases.yaml", "config/marketing-guide-registry.yaml")), "marketing metadata contains no credentials"))

    providers = (root / "config" / "providers.yaml").read_text(encoding="utf-8")
    checks.append(_check("no-literal-provider-secret", SECRET_PATTERN.search(providers) is None, "providers.yaml contains references, not credentials"))

    site_source = (root / "web" / "skills-site.html").read_text(encoding="utf-8")
    checks.append(_check("site-source-sync", all(site_source == (root / name).read_text(encoding="utf-8") for name in ("index.html", "docs/index.html")), "web/index/docs HTML copies are identical"))
    checks.append(_check("site-min-sync", (root / "web" / "skills-site.min.html").read_bytes() == (root / "docs" / "index.min.html").read_bytes(), "minified site copies are identical"))
    checks.append(_check("site-catalog-sync", (root / "skills-catalog.json").read_bytes() == (root / "docs" / "skills-catalog.json").read_bytes(), "root and docs catalogs are identical"))
    checks.append(_check("site-metadata-sync", (root / "skills-catalog.metadata.json").read_bytes() == (root / "docs" / "skills-catalog.metadata.json").read_bytes(), "root and docs metadata catalogs are identical"))
    checks.append(_check("site-directory-contract", all(marker in site_source for marker in ("id=\"skill-directory\"", "id=\"skillSearch\"", "id=\"skillCategory\"", "fetch('skills-catalog.json'", "skills-catalog.metadata.json")), "site includes live category directory and metadata facets"))

    stale_files = [root / "package-lock.json", root / "bin" / "superduperskills.js", root / "scripts" / "superduper_cli.py", root / "index.html", root / "docs" / "index.html", root / "web" / "skills-site.html"]
    stale_hits = [str(path.relative_to(root)) for path in stale_files if VERSION_PATTERN.search(path.read_text(encoding="utf-8"))]
    checks.append(_check("no-stale-6.0-version", not stale_hits, f"stale files={stale_hits}"))

    result = {
        "status": "PASSED" if all(item["ok"] for item in checks) else "BLOCKED",
        "version": version,
        "checks": checks,
        "failed": [item for item in checks if not item["ok"]],
    }
    return result


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Run the SuperDuperSkills release gate")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--version")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    result = run_audit(args.root, args.version)
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(f"Release audit {result['status']} — v{result['version']}")
        for item in result["checks"]:
            print(f"{'PASS' if item['ok'] else 'FAIL'}  {item['name']}: {item['detail']}")
    return 0 if result["status"] == "PASSED" else 1


if __name__ == "__main__":
    raise SystemExit(main())
