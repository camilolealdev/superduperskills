import json
import unittest
from pathlib import Path

from scripts.superduper_cli import SkillCatalog


ROOT = Path(__file__).resolve().parents[1]


class CatalogTaxonomyTests(unittest.TestCase):
    def test_cli_browse_exposes_every_shipped_catalog_category(self):
        catalog = json.loads((ROOT / "skills-catalog.json").read_text(encoding="utf-8"))
        skills = SkillCatalog.load()
        expected = {value[0] for value in catalog.values()}
        self.assertEqual(set(SkillCatalog.keys(skills)), expected)
        self.assertIn("RUNTIME_CORE", expected)
        self.assertIn("RUNTIME_QUALITY", expected)


if __name__ == "__main__":
    unittest.main()
