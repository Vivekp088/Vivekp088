import unittest
from xml.etree import ElementTree as ET
from scripts import draw_desk, journal_card


class DeskTests(unittest.TestCase):
    def test_variants(self):
        for suffix, day, motion in [("", False, True), ("-day", True, True), ("-still", False, False)]:
            source = draw_desk.draw(day, motion)
            self.assertEqual(source, (draw_desk.OUT / f"console{suffix}.svg").read_text())
            self.assertEqual("prefers-reduced-motion" in source, motion)
            ET.fromstring(source)
        intro = (draw_desk.OUT.parents[1] / "README.md").read_text()
        self.assertLess(intro.index("console-still.svg"), intro.index("console-day.svg"))
        self.assertIn("assets/generated/journal.svg", intro)

    def test_latest_heading_is_text_only(self):
        card = journal_card.render('<h2>Other</h2><div class="grid"><a><h2>DNS &amp; &lt;script&gt;</h2></a><h2>Old</h2></div>')
        self.assertNotIn("<script>", card)
        self.assertNotIn("Old", card)
        self.assertIn("DNS & <script>", ET.fromstring(card)[0].text)

    def test_missing_entry(self):
        with self.assertRaises(ValueError):
            journal_card.render("<h2>Missing</h2>")

    def test_ferry(self):
        import re
        root = draw_desk.OUT.parents[1]
        self.assertIn('/main/ferry/README.md', (root/'README.md').read_text())
        self.assertIn('/harbor/scene/README.md', (root/'README.md').read_text())
        for page in (root/'ferry').glob('*.md'):
            for link in re.findall(r'\]\(([^)]+)\)', page.read_text()):
                if not link.startswith('https://'):
                    self.assertTrue((page.parent/link).is_file(), link)
        for name in ('crossing', 'arrival'):
            scene = draw_desk.crossing(name == 'arrival')
            ET.fromstring(scene)
            self.assertIn('prefers-reduced-motion', scene)
            self.assertEqual(scene, (draw_desk.OUT/f'{name}.svg').read_text())
