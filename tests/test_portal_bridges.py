import json
import tempfile
import unittest
from pathlib import Path

from scripts.marketing_registry_audit import audit as audit_marketing_registry
from scripts.marketing_trace import receipt
from scripts.remotion_router import compatibility, inspect_project, install_plan, select
from scripts.superduper_cli import SkillCatalog


ROOT = Path(__file__).resolve().parents[1]


class PortalBridgeTests(unittest.TestCase):
    def test_bridge_skills_have_valid_frontmatter(self):
        names = [
            "blender-skills", "blender-cli", "blender-qa", "blender-asset-qa",
            "anatomy-visualization", "interactive-explainer", "visual-explainer-audit",
            "remotion-version-router", "remotion-skill-sync", "remotion-elements", "remotion-license",
            "marketing-guide-registry", "marketing-skill-versioning", "marketing-skill-traceability",
        ]
        for name in names:
            path = ROOT / "skills" / name / "SKILL.md"
            text = path.read_text(encoding="utf-8")
            self.assertTrue(text.startswith("---"), name)
            self.assertIn(f"name: {name}", text)
            self.assertIn("description:", text)

    def test_new_categories_are_reachable(self):
        catalog = json.loads((ROOT / "skills-catalog.json").read_text(encoding="utf-8"))
        skills = SkillCatalog.load()
        categories = {item[0] for item in catalog.values()}
        self.assertIn("CREATIVE_3D", categories)
        self.assertIn("INTERACTIVE_EXPLAINERS", categories)
        keys = set(SkillCatalog.keys(skills))
        self.assertTrue({"CREATIVE_3D", "INTERACTIVE_EXPLAINERS"}.issubset(keys))

    def test_remotion_router_is_offline_and_version_aware(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "package.json").write_text(json.dumps({"devDependencies": {"remotion": "4.0.1", "@remotion/cli": "4.0.1"}}), encoding="utf-8")
            (root / "package-lock.json").write_text(json.dumps({"packages": {"": {}, "node_modules/remotion": {"version": "4.0.1"}, "node_modules/@remotion/cli": {"version": "4.0.1"}}}), encoding="utf-8")
            snapshot = inspect_project(root)
            self.assertEqual(snapshot["coherence"], "consistent")
            self.assertEqual(select("renderiza un video con subtítulos")["selected"][0]["name"], "remotion-render")
            self.assertEqual(compatibility(snapshot, "remotion-render")["status"], "compatible_with_warning")
            plan = install_plan(snapshot, "remotion-render", "codex", "balanced", offline=True)
            self.assertFalse(plan["network_required"])

    def test_remotion_rejects_unknown_skill_and_checks_exact_versions(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "package.json").write_text(json.dumps({"dependencies": {"remotion": "4.0.1", "@remotion/transitions": "4.0.2"}}), encoding="utf-8")
            self.assertEqual(inspect_project(root)["coherence"], "unverified")
            (root / "package-lock.json").write_text(json.dumps({"packages": {
                "node_modules/remotion": {"version": "4.0.1"},
                "node_modules/@remotion/transitions": {"version": "4.0.2"},
                "node_modules/other/node_modules/remotion": {"version": "3.0.0"}
            }}), encoding="utf-8")
            snapshot = inspect_project(root)
            self.assertEqual(snapshot["coherence"], "mixed")
            self.assertEqual(snapshot["project_version"], "4.0.1")
            self.assertEqual(install_plan(snapshot, "remotion-render", "codex", "strict", False)["status"], "incompatible")
            self.assertEqual(install_plan(snapshot, "../anything", "codex", "balanced", False)["status"], "blocked")
            self.assertEqual(install_plan(snapshot, "remotion-to-hyperframes", "codex", "balanced", False)["strategy"], "bundled")
            self.assertEqual(select("renderiza un video con subtítulos")["selected"][0]["reason"], "render")
            self.assertEqual(select("roadmap")["status"], "not_applicable")

    def test_registry_does_not_accept_incomplete_records_or_echo_secrets(self):
        with tempfile.TemporaryDirectory() as tmp:
            registry = Path(tmp) / "registry.yaml"
            text = (ROOT / "config" / "marketing-guide-registry.yaml").read_text(encoding="utf-8")
            secret = "sk-" + "x" * 24
            registry.write_text(text + "  incomplete:\n    title: " + secret + "\n", encoding="utf-8")
            result = audit_marketing_registry(registry)
            self.assertEqual(result["status"], "FAILED")
            self.assertIn("incomplete.source_url", result["missing"])
            self.assertNotIn(secret, json.dumps(result))
            self.assertNotEqual(receipt("copywriting", "1", "codex")["run_id"], receipt("copywriting", "1", "codex")["run_id"])

    def test_marketing_registry_and_trace_redact(self):
        result = audit_marketing_registry()
        self.assertEqual(result["status"], "PASSED")
        trace = receipt("copywriting", "1.0.0", "codex")
        self.assertTrue(trace["redaction"]["secrets_removed"])
        self.assertEqual(trace["quality_gate"]["status"], "blocked")


if __name__ == "__main__":
    unittest.main()

