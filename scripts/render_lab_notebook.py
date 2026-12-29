"""Render the profile's source-backed lab notebook in both GitHub themes.

Fixed observations are documented with source links in docs/evidence.md.
They are not live CI results, production metrics, or account statistics.
"""
from pathlib import Path
from html import escape

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets/evidence"


def render(theme):
    if theme not in ("light", "dark"):
        raise ValueError("unsupported theme")
    dark = theme == "dark"
    bg, ink, muted, line = (
        ("#101c2b", "#f0f6fc", "#bebfd1", "#35475a") if dark
        else ("#f8fafc", "#102a43", "#425a70", "#cbd5e1")
    )
    teal, amber, blue, gray = (
        ("#77dbc0", "#f7c67e", "#97c5ff", "#9eacc0") if dark
        else ("#176752", "#975412", "#255f9c", "#596d82")
    )
    parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="760" height="414" viewBox="0 0 760 414" role="img" aria-labelledby="title desc">',
        '<title id="title">Lab notebook</title>',
        '<desc id="desc">Recorded synthetic results and regression expectations. Eight alert cases: two review, three clear, three unknown. Six hundred service tickets: 545 resolved and 55 open. For 15 percent storage free, tests expect OK with a 15 percent threshold and Review with a 20 percent threshold.</desc>',
        f'<rect x="1" y="1" width="758" height="412" rx="16" fill="{bg}" stroke="{line}"/>',
        '<g font-family="Arial, Helvetica, sans-serif">',
    ]

    def t(x, y, value, size=20, color=ink, bold=False, anchor="start"):
        parts.append(f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" font-weight="{"700" if bold else "400"}" text-anchor="{anchor}">{escape(value)}</text>')

    def rect(x, y, w, h, fill, rx=4):
        parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}"/>')

    def rule(y):
        parts.append(f'<path d="M26 {y} H734" stroke="{line}" fill="none"/>')

    t(26, 38, "Lab notebook", 30, bold=True)
    t(26, 63, "Synthetic results & regression cases", 19, muted)
    rule(80)

    t(26, 111, "Alert triage", 23, bold=True)
    t(26, 137, "8 labeled cases", 20, muted)
    t(26, 160, "All matched expectations", 16, muted)
    for x, count, label, color in [(335, 2, "Review", amber), (474, 3, "Clear", teal), (611, 3, "Unknown", gray)]:
        for i in range(count):
            rect(x+i*29, 100, 23, 23, color)
        t(x, 150, f"{count} {label.lower()}", 19, color, True)
    rule(181)

    t(26, 214, "Service analytics", 23, bold=True)
    t(26, 240, "600 synthetic tickets", 20, muted)
    t(26, 263, "Separate open from resolved", 16, muted)
    total = 600
    resolved = 545
    w = 398
    resolved_width = round(w * resolved / total, 2)
    rect(335, 205, w, 20, gray, 0)
    rect(335, 205, resolved_width, 20, blue, 0)
    t(335, 251, "545 resolved", 21, blue, True)
    t(733, 251, "55 open", 21, gray, True, "end")
    rule(283)

    t(26, 317, "Endpoint policy", 23, bold=True)
    t(26, 343, "15% free storage", 20, muted)
    t(26, 366, "Regression expectations", 16, muted)
    t(335, 323, "15% threshold", 20, muted)
    t(335, 356, "20% threshold", 20, muted)
    parts.append(f'<path d="M500 316 H557 M500 349 H557" stroke="{line}" stroke-width="2"/>')
    t(575, 323, "OK", 21, teal, True)
    t(575, 356, "Review", 21, amber, True)
    rule(383)
    t(26, 402, "Source artifacts, interpretation and limitations ↗", 16, muted)
    parts.extend(["</g>", "</svg>", ""])
    return "\n".join(parts)


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for theme in ("light", "dark"):
        (OUT / f"lab-notebook-{theme}.svg").write_text(render(theme), encoding="utf-8")
