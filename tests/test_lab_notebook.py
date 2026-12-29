"""Guard the evidence graphic and profile against regressions."""
import importlib.util
import re
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("notebook", ROOT / "scripts/render_lab_notebook.py")
notebook = importlib.util.module_from_spec(spec)
spec.loader.exec_module(notebook)

class LabNotebookChecks(unittest.TestCase):
    def test_theme_assets_reproduce(self):
        for theme in ("light", "dark"):
            svg = notebook.render(theme)
            self.assertEqual(svg, (notebook.OUT / f"lab-notebook-{theme}.svg").read_text())
            root = ET.fromstring(svg)
            self.assertEqual(root.tag, "{http://www.w3.org/2000/svg}svg")
            self.assertEqual(root.attrib["viewBox"], "0 0 760 414")
            for label in ("8 labeled cases", "2 review", "3 clear", "3 unknown",
                          "600 synthetic tickets", "545 resolved", "55 open",
                          "15% threshold", "20% threshold", "Regression expectations"):
                self.assertIn(label, svg)
            self.assertNotIn("<script", svg)
        with self.assertRaises(ValueError):
            notebook.render("invalid")

    def test_distinct_sections_and_catalog_navigation(self):
        readme = (ROOT / "README.md").read_text()
        catalog = (ROOT / "docs/project-catalog.md").read_text()
        self.assertNotIn("engineering-constellation-", readme)
        self.assertNotIn("domain-cybersecurity-", readme)
        self.assertNotIn("Explore additional labs", readme)
        self.assertEqual(readme.count("## Featured work"), 1)
        self.assertEqual(readme.count('href="docs/evidence.md"'), 1)
        self.assertIn("contributions-dark.svg", readme)
        for domain in ("cybersecurity", "it-operations", "infrastructure", "data-software"):
            for theme in ("light", "dark"):
                self.assertIn(f"domain-{domain}-{theme}.svg", catalog)
        for path in re.findall(r'(?:src|srcset)="(\.\./assets/[^"]+)"', catalog):
            self.assertTrue((ROOT / "docs" / path).is_file(), path)
        self.assertIn('href="#data-software"', catalog)
        for link in ("results.json", "benchmark.csv", "test_diagnostic_policy.py"):
            self.assertIn(link, (ROOT / "docs/evidence.md").read_text())

if __name__ == "__main__":
    unittest.main()
