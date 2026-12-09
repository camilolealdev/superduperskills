import hashlib
import json
import unittest
from datetime import datetime
from pathlib import Path

from scripts.build_catalog_metadata import build_catalog, parse_frontmatter


ROOT = Path(__file__).resolve().parents[1]


class CatalogMetadataTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.legacy = json.loads((ROOT / "skills-catalog.json").read_text(encoding="utf-8"))
        cls.metadata = json.loads((ROOT / "skills-catalog.metadata.json").read_text(encoding="utf-8"))

    def test_sidecar_preserves_legacy_catalog_contract(self):
        self.assertIsInstance(self.legacy, dict)
        self.assertEqual(self.metadata["backward_compatible_with"], "skills-catalog.json")
        self.assertEqual(set(self.metadata["skills"]), set(self.legacy))
        self.assertEqual(self.metadata["summary"]["total_skills"], len(self.legacy))
        self.assertTrue(all(isinstance(value, list) and len(value) == 2 for value in self.legacy.values()))

    def test_required_metadata_is_present_and_typed(self):
        datetime.fromisoformat(self.metadata["generated_at"].replace("Z", "+00:00"))
        for name, entry in self.metadata["skills"].items():
            self.assertEqual(entry["name"], name)
            self.assertIn(entry["category"], {value[0] for value in self.legacy.values()})
            self.assertIn(entry["provenance"]["kind"], {"bundled", "declared", "github", "catalog-only"})
            self.assertIn(entry["license"]["status"], {"declared", "detected", "evidence-unclassified", "unknown"})
            self.assertIn(entry["agents"]["status"], {"declared", "not-declared"})
            self.assertIn(entry["providers"]["status"], {"declared", "not-declared"})
            if entry["artifact"]["path"]:
                self.assertRegex(entry["artifact"]["sha256"], r"^[a-f0-9]{64}$")
            else:
                self.assertIsNone(entry["artifact"]["sha256"])
            self.assertIn(entry["audit"]["status"], {"structural-pass", "structural-fail"})
            self.assertIn(entry["audit"]["security_status"], {"not-run", "passed", "failed"})
            self.assertIn(entry["freshness"]["status"], {"current", "stale", "unknown"})

    def test_hashes_and_summary_are_accurate(self):
        audit_counts = {}
        for name, entry in self.metadata["skills"].items():
            if entry["artifact"]["path"]:
                skill_path = ROOT / entry["artifact"]["path"]
                self.assertTrue(skill_path.is_file(), name)
                digest = hashlib.sha256(skill_path.read_bytes()).hexdigest()
                self.assertEqual(entry["artifact"]["sha256"], digest, name)
            audit_counts[entry["audit"]["status"]] = audit_counts.get(entry["audit"]["status"], 0) + 1
        self.assertEqual(self.metadata["summary"]["audit_statuses"], audit_counts)

    def test_builder_is_deterministic_when_timestamp_is_fixed(self):
        generated_at = "2026-12-08T00:00:00+00:00"
        rebuilt = build_catalog(ROOT, generated_at=generated_at)
        self.assertEqual(rebuilt["schema_version"], "1.0.0")
        self.assertEqual(set(rebuilt["skills"]), set(self.legacy))
        self.assertEqual(rebuilt["skills"]["agent-evaluation"]["artifact"]["sha256"], self.metadata["skills"]["agent-evaluation"]["artifact"]["sha256"])

    def test_frontmatter_parser_handles_nested_metadata(self):
        parsed = parse_frontmatter("---\nname: sample\ndescription: >-\n  One line\n  two lines\nmetadata:\n  license: MIT\n  agents: [codex, claude-code]\n---\n")
        self.assertEqual(parsed["name"], "sample")
        self.assertEqual(parsed["description"], "One line two lines")
        self.assertEqual(parsed["metadata"]["license"], "MIT")
        self.assertEqual(parsed["metadata"]["agents"], ["codex", "claude-code"])


if __name__ == "__main__":
    unittest.main()
