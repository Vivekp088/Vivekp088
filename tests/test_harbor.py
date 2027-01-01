from datetime import datetime, timedelta
from tempfile import TemporaryDirectory
from pathlib import Path
from unittest import TestCase

from scripts.harbor import NJ, CHARMS, RAW, condition, phase, publish, puzzle, render


class HarborTests(TestCase):
    def test_seasons(self):
        for month, hours in [(1,[3,7,12,17]), (7,[2,6,13,20])]:
            self.assertEqual([phase(datetime(2027,month,1,h,tzinfo=NJ)) for h in hours],
                             ["night","dawn","day","dusk"])

    def test_observations(self):
        now = datetime(2027,1,1,11,tzinfo=NJ)
        for text, expected in [('Light Snow','snow'), ('Thunderstorm Rain','rain'),
                               ('Fog/Mist','fog'), ('Mostly Cloudy','cloud'), ('Fair','clear'), (None,'unknown')]:
            self.assertEqual(condition(dict(timestamp=now.isoformat(),textDescription=text),now),expected)
        self.assertEqual(condition(dict(timestamp=(now-timedelta(hours=4)).isoformat(),textDescription="Rain"),now),"unknown")

    def test_variants(self):
        readme = Path("README.md").read_text()
        for suffix in ("","-day","-still"):
            self.assertIn(RAW+"console"+suffix+".svg",readme)
        for period in ["night","dawn","day","dusk"]:
            for week, sky in enumerate(["rain","snow","cloud","fog","clear","unknown"]):
                for light, moving in [(False,True),(True,True),(False,False)]:
                    svg = render(period,sky,week,light,moving)
                    self.assertIn(CHARMS[week][1],svg)
                    self.assertEqual("@keyframes" in svg,moving)
                    self.assertEqual('class="fall"' in svg,sky in ('rain','snow'))
                    self.assertNotIn("<script",svg)

    def test_monday(self):
        for week in range(53):
            self.assertIn(CHARMS[week%6][0],puzzle(week))
            self.assertNotEqual(puzzle(week),puzzle(week+1))
        with TemporaryDirectory() as d:
            t = datetime(2027,3,14,23,59,tzinfo=NJ)
            for delta in [0,1,3500]:
                publish(Path(d),t+timedelta(minutes=delta),"clear")
                card = Path(d,"README.md").read_text()
                if delta == 0:
                    first = card
                elif delta == 1:
                    self.assertNotEqual(first,card)
                    second = card
                else:
                    self.assertEqual(second,card)
