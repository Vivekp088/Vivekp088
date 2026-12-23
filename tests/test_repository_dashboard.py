import importlib.util
import json
from pathlib import Path
import unittest
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("dashboard", ROOT / "scripts/render_repository_dashboard.py")
dashboard = importlib.util.module_from_spec(spec)
spec.loader.exec_module(dashboard)

class DashboardChecks(unittest.TestCase):
    def setUp(self):
        self.catalog = json.loads(dashboard.CATALOG.read_text())["projects"]
        self.data = json.loads(dashboard.DATA.read_text())

    def test_scoped_snapshot(self):
        now, groups, recent = dashboard.summarize(self.data, self.catalog)
        self.assertEqual(sum(map(len, groups.values())), len(self.data["projects"]))
        self.assertGreaterEqual(recent, 0)
        self.assertLessEqual(recent, len(self.data["projects"]))

    def test_collect_excludes_private_foreign_archived_and_unlisted(self):
        name = self.catalog[0]["name"]
        row = {"name": name, "private": False, "archived": False, "owner": {"login":"Vivekp088"},
               "created_at": "2026-01-01T00:00:00Z", "pushed_at":"2026-12-01T00:00:00Z"}
        raw = [row, dict(row, private=True), dict(row, archived=True), dict(row, name="not-reviewed"),
               dict(row, owner={"login":"someone-else"})]
        result = dashboard.collect(raw,self.catalog,"2026-12-22T00:00:00Z")
        self.assertEqual(len(result["projects"]),1)
        self.assertEqual(set(result["projects"][0]),{"name","created_at","pushed_at"})

    def test_invalid_duplicate_and_future_rejected(self):
        bad = dict(self.data, projects=self.data["projects"] + self.data["projects"][:1])
        with self.assertRaises(ValueError):
            dashboard.summarize(bad,self.catalog)
        bad = dict(self.data, observed_at="2020-01-01T00:00:00Z")
        with self.assertRaises(ValueError):
            dashboard.summarize(bad,self.catalog)

    def test_themes_reproduce_and_have_no_old_widget(self):
        for theme in ("light","dark"):
            rendered = dashboard.render(self.data,self.catalog,theme)
            root = ET.fromstring(rendered)
            self.assertEqual(root.tag,"{http://www.w3.org/2000/svg}svg")
            self.assertEqual(rendered,(dashboard.OUT/f"engineering-constellation-{theme}.svg").read_text())
            self.assertNotIn("Unexpected error",rendered)
            self.assertNotIn("followers",rendered)
        readme=(ROOT/"README.md").read_text()
        self.assertNotIn("engineering-metrics.svg",readme)
        self.assertNotIn("Recent coding habits",readme)

if __name__ == "__main__":
    unittest.main()
