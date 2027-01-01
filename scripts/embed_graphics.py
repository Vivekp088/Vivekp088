"""Verify downloaded dashboard outputs. README content is entirely hand-authored."""
import json
from pathlib import Path

from render_repository_dashboard import render


def verify(root=Path(__file__).resolve().parents[1]):
    assets = root / "assets/generated"
    snapshot = json.loads((assets / "project-activity.json").read_text(encoding="utf-8"))
    catalog = json.loads((root / "docs/project-catalog.json").read_text(encoding="utf-8"))
    for theme in ("light", "dark"):
        name = f"engineering-constellation-{theme}.svg"
        if (assets / name).read_text(encoding="utf-8") != render(snapshot, catalog["projects"], theme):
            raise ValueError(f"Dashboard differs from reviewed snapshot: {name}")


if __name__ == "__main__":
    verify()
