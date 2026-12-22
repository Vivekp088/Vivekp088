from pathlib import Path
import re
import xml.etree.ElementTree as ET

def embed(root=Path(".")):
    assets = root / "assets/generated"
    for name in ("engineering-metrics.svg", "contributions.svg", "contributions-dark.svg"):
        path = assets / name
        if ET.parse(path).getroot().tag != "{http://www.w3.org/2000/svg}svg":
            raise ValueError(f"Invalid SVG: {name}")
    readme = root / "README.md"
    source = readme.read_text(encoding="utf-8")
    start, end = "<!-- profile-graphics:begin -->", "<!-- profile-graphics:end -->"
    if source.count(start) != 1 or source.count(end) != 1:
        raise ValueError("Expected one graphics region")
    block = """![Public engineering activity and contribution calendar](assets/generated/engineering-metrics.svg)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/generated/contributions-dark.svg">
  <img alt="Animated GitHub contribution history" src="assets/generated/contributions.svg">
</picture>

Language statistics reflect repository composition, not proficiency.
"""
    result, count = re.subn(re.escape(start) + r".*?" + re.escape(end),
                            lambda _: start + "\n\n" + block + "\n" + end,
                            source, flags=re.S)
    if count != 1:
        raise ValueError("Invalid graphics region")
    readme.write_text(result, encoding="utf-8")

if __name__ == "__main__":
    embed()
