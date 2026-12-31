import json
import os
from datetime import date
from pathlib import Path
import re
import xml.etree.ElementTree as ET

def embed(root=Path(".")):
    assets = root / "assets/generated"
    for name in ("engineering-constellation-light.svg", "engineering-constellation-dark.svg", "contributions.svg", "contributions-dark.svg"):
        path = assets / name
        if ET.parse(path).getroot().tag != "{http://www.w3.org/2000/svg}svg":
            raise ValueError(f"Invalid SVG: {name}")
    # Regenerate the motion-free option from the same contribution data.
    grid = (assets / "contributions.svg").read_text(encoding="utf-8")
    style = "<style>*{animation:none!important}.s,.u{display:none}</style>"
    still = grid.replace("</svg>", style + "</svg>")
    ET.fromstring(still)
    (assets / "contributions-static.svg").write_text(still, encoding="utf-8")
    readme = root / "README.md"
    source = readme.read_text(encoding="utf-8")
    if os.environ.get("GITHUB_EVENT_NAME") in {"schedule", "workflow_dispatch"}:
        cases = [
            ("security", "Trace a PowerShell alert"),
            ("outage", "Compare two DNS resolvers"),
            ("pace", "Find the missing 0.8 seconds"),
            ("support", "Reproduce a disk warning"),
            ("data", "Audit a service desk score"),
        ]
        week = (date.today() - date(2026, 12, 28)).days // 7
        key, title = cases[week % len(cases)]
        feature = f"**This week** · [{title}](https://vivekp088.github.io/?case={key})"
        source, count = re.subn(
            r"<!-- weekly:begin -->.*?<!-- weekly:end -->",
            f"<!-- weekly:begin -->\n{feature}\n<!-- weekly:end -->",
            source, flags=re.S,
        )
        if count != 1:
            raise ValueError("Expected one weekly feature")
    # The dashboard workflow already filters the snapshot to public project repositories.
    snapshot = json.loads((assets / "project-activity.json").read_text(encoding="utf-8"))
    catalog = json.loads((root / "docs/project-catalog.json").read_text(encoding="utf-8"))
    names = {row["name"] for row in catalog["projects"]}
    recent = sorted(snapshot["projects"], key=lambda row: row["pushed_at"], reverse=True)[:3]
    activity = ["<!-- activity:begin -->", ""]
    for row in recent:
        repo = row["name"]
        if repo not in names or not re.fullmatch(r"[a-zA-Z0-9._-]+", repo):
            raise ValueError("Unexpected project")
        pushed = date.fromisoformat(row["pushed_at"][:10])
        activity.append(f"- [{repo}](https://github.com/Vivekp088/{repo}) · pushed {pushed} UTC")
    activity.extend(["", "<!-- activity:end -->"])
    source, count = re.subn(
        r"<!-- activity:begin -->.*?<!-- activity:end -->",
        lambda _: "\n".join(activity), source, flags=re.S,
    )
    if count != 1:
        raise ValueError("Expected one activity block")
    start, end = "<!-- profile-graphics:begin -->", "<!-- profile-graphics:end -->"
    if source.count(start) != 1 or source.count(end) != 1:
        raise ValueError("Expected one graphics region")
    replacement = """<!-- profile-graphics:begin -->

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/generated/contributions-static.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/generated/contributions-dark.svg">
  <img width="100%" alt="Vivek’s GitHub contributions" src="assets/generated/contributions.svg">
</picture>

<!-- profile-graphics:end -->"""
    result, count = re.subn(re.escape(start) + r".*?" + re.escape(end), lambda _: replacement, source, flags=re.S)
    if count != 1:
        raise ValueError("Invalid graphics region")
    readme.write_text(result, encoding="utf-8")

if __name__ == "__main__":
    embed()
