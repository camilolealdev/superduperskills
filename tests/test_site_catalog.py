import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class SiteCatalogTests(unittest.TestCase):
    def test_site_copies_and_catalog_are_synchronized(self):
        web = (ROOT / "web" / "skills-site.html").read_text(encoding="utf-8")
        self.assertEqual(web, (ROOT / "index.html").read_text(encoding="utf-8"))
        self.assertEqual(web, (ROOT / "docs" / "index.html").read_text(encoding="utf-8"))
        catalog = (ROOT / "skills-catalog.json").read_text(encoding="utf-8")
        self.assertEqual(catalog, (ROOT / "docs" / "skills-catalog.json").read_text(encoding="utf-8"))

    def test_site_has_live_directory_controls_and_all_catalog_categories(self):
        html = (ROOT / "web" / "skills-site.html").read_text(encoding="utf-8")
        catalog = json.loads((ROOT / "skills-catalog.json").read_text(encoding="utf-8"))
        categories = {value[0] for value in catalog.values()}
        self.assertIn('id="skill-directory"', html)
        self.assertIn('id="skillSearch"', html)
        self.assertIn('id="skillCategory"', html)
        for control in ("skillAgent", "skillProvider", "skillTrust", "skillStatus", "skillLicense", "skillSort", "skillClear"):
            self.assertIn(f'id="{control}"', html)
        self.assertIn('id="skillDetailModal"', html)
        self.assertIn('id="skillInstallCommand"', html)
        self.assertIn("function normalizeCatalog", html)
        self.assertIn("URLSearchParams", html)
        self.assertIn("npx skills add", html)
        self.assertIn("fetch('skills-catalog.json'", html)
        self.assertGreaterEqual(len(catalog), 3600)
        self.assertGreaterEqual(len(categories), 26)
        for name in ("skill-routing-contract", "model-policy-router", "trace-replay-regression"):
            self.assertIn(name, catalog)


if __name__ == "__main__":
    unittest.main()
