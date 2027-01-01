"""Turn the first published journal entry into a small profile link preview."""
from html.parser import HTMLParser
from pathlib import Path
from xml.sax.saxutils import escape
from textwrap import shorten

OUT = Path(__file__).resolve().parents[1] / "assets/generated/journal.svg"


class Latest(HTMLParser):
    def __init__(self):
        super().__init__()
        self.in_grid = self.reading = self.done = False
        self.parts = []

    def handle_starttag(self, tag, attrs):
        if tag == "div" and "grid" in (dict(attrs).get("class") or "").split():
            self.in_grid = True
        if self.in_grid and not self.done and tag in ("h2", "h3"):
            self.reading = True

    def handle_data(self, data):
        if self.reading:
            self.parts.append(data)

    def handle_endtag(self, tag):
        if self.reading and tag in ("h2", "h3"):
            self.reading = False
            self.done = True
        if self.in_grid and tag == "div":
            self.in_grid = False


def render(source):
    parser = Latest()
    parser.feed(source)
    title = " ".join("".join(parser.parts).split())
    if not parser.done or not title:
        raise ValueError("No journal heading found")
    label = escape(shorten(title, width=42, placeholder="…"))
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="900" height="112" viewBox="0 0 900 112" role="img">
<title>Latest journal note · {label}</title>
<style>
@media(prefers-reduced-motion:no-preference){{
 .trace{{animation:draw 2.2s ease-out}}
 @keyframes draw{{from{{stroke-dasharray:0 180}}to{{stroke-dasharray:180 180}}}}
}}
</style>
<rect width="900" height="112" rx="21" fill="#172039"/>
<g fill="none" stroke-linejoin="round" stroke-linecap="round" stroke-width="4">
<rect x="24" y="21" width="70" height="70" rx="17" stroke="#354869"/>
<path class="trace" d="M34 58h10l8-16 9 29 8-20 5 7h10" stroke="#8be5da"/>
<path stroke="#ffba94" d="M836 68l26-26m-23 0h23v23"/></g>
<g font-family="system-ui,sans-serif" font-weight="600">
<text x="120" y="42" font-size="21" letter-spacing="2" fill="#8be5da">LATEST JOURNAL NOTE</text>
<text x="119" y="82" font-size="30" fill="#fff4e5">{label}</text></g>
</svg>
"""


if __name__ == "__main__":
    import sys
    from urllib.request import urlopen
    from xml.etree import ElementTree
    with urlopen("https://vivekp088.github.io/journal/", timeout=15) as response:
        card = render(response.read(512000).decode("utf-8"))
    ElementTree.fromstring(card)
    import re
    still = re.sub(r"<style>.*?</style>", "", card, flags=re.S)
    for path, data in [(OUT, card), (OUT.with_name("journal-still.svg"), still)]:
        if "--check" in sys.argv:
            if path.read_text(encoding="utf-8") != data:
                raise SystemExit(f"Journal changed during refresh ({path.name})")
        else:
            path.write_text(data, encoding="utf-8")
