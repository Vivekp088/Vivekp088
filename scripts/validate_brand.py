"""Offline profile brand checks. Run from any directory."""
import json
import re
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
SVG = "{http://www.w3.org/2000/svg}"

class References(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
    def handle_starttag(self, tag, attrs):
        for key, value in attrs:
            if key in ("href", "src", "srcset") and value:
                self.links.append(value)

def validate():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    parser = References()
    parser.feed(readme)
    links = parser.links + re.findall(r"\]\(([^)]+)\)", readme)
    for link in links:
        parsed = urlsplit(link)
        if parsed.scheme or not parsed.path:
            continue
        path = ROOT / parsed.path
        assert path.is_file(), link
        if parsed.fragment and path.suffix == ".md":
            headings = re.findall(r"^#+\s+(.+)$", path.read_text(encoding="utf-8"), re.M)
            slugs = {re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-") for h in headings}
            assert parsed.fragment in slugs, link
    brand = ROOT / "assets" / "brand"
    light = sorted(brand.glob("*-light.svg"))
    dark = sorted(brand.glob("*-dark.svg"))
    assert len(light) == len(dark) == 11
    for path in light:
        peer = path.with_name(path.name.replace("-light.svg", "-dark.svg"))
        a, b = ET.parse(path).getroot(), ET.parse(peer).getroot()
        assert a.tag == b.tag == SVG + "svg"
        assert a.attrib["viewBox"] == b.attrib["viewBox"]
        assert a.find(SVG+"title").text == b.find(SVG+"title").text
        for tree in (a, b):
            assert not any(e.tag in {SVG+"script", SVG+"foreignObject"} for e in tree.iter())
            assert all(not k.lower().startswith("on") for e in tree.iter() for k in e.attrib)
    if re.search(r"<!--\s*(weekly|activity|profile-graphics):|contributions(?:-dark|-static)?\.svg", readme):
        raise ValueError("Retired generated README content")
    for asset in (ROOT / "assets").rglob("*.svg"):
        assert ET.parse(asset).getroot().tag == SVG + "svg", asset
    catalog = json.loads((ROOT / "docs/project-catalog.json").read_text())["projects"]
    inventory = json.loads((ROOT / "docs/repository-inventory.json").read_text())["repositories"]
    names = {p["name"] for p in catalog}
    assert len(names) == len(catalog)
    assert names == {r["repository"] for r in inventory if r["scope"] == "active" and r["repository"] != "Vivekp088"}
    assert {p["domain"] for p in catalog} == {"cybersecurity", "it-operations", "infrastructure", "data-software"}
    print(f"Validated {len(light)*2} brand assets, {len(catalog)} catalog records and {len(inventory)} inventory records")

if __name__ == "__main__":
    validate()
