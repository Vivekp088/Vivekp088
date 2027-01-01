"""Render a compact portfolio constellation from scoped public GitHub metadata."""
import argparse
from collections import Counter
from datetime import datetime, timezone, timedelta
from html import escape
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "assets/generated/project-activity.json"
CATALOG = ROOT / "docs/project-catalog.json"
OUT = DATA.parent
DOMAINS = [
    ("cybersecurity", "Cybersecurity", "Alert analysis · privacy", "#147d78", "#62d5c5"),
    ("it-operations", "IT Operations", "Support · automation", "#315fae", "#8fb8fd"),
    ("infrastructure", "Infrastructure", "Networks · reliability", "#6541b6", "#b19aff"),
    ("data-software", "Data & Software", "Analytics · applications", "#9c4e17", "#f4b478"),
]
LABELS = {
    "cookie-consent-lab": "Consent Studio",
    "soc-detection-lab": "SOC Detection Lab",
    "it-automation-toolkit": "IT Automation Toolkit",
    "it-onboarding-simulator": "IT Onboarding",
    "service-desk-operations": "Shift Desk",
    "network-infrastructure-lab": "Network Infrastructure",
    "network-monitoring-replay": "Latency Watch",
    "infrastructure-assurance": "Infrastructure Assurance",
    "f1-race-intelligence": "F1 Race Intelligence",
    "power-bi-service-desk": "Service Desk Data Lab",
    "enterprise-data-lab": "Enterprise Data Lab",
    "laboratory-sample-validation": "Laboratory Validation",
    "pharma-inventory-intelligence": "Inventory Intelligence",
}

def timestamp(value):
    result = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if result.tzinfo is None:
        raise ValueError("Timestamp needs a timezone")
    return result

def collect(raw, catalog, observed):
    """Keep only public, non-archived repositories from the reviewed catalog."""
    allowed = {p["name"] for p in catalog}
    records = []
    for row in raw:
        if (row.get("private") is not False or row.get("archived") is not False
                or row.get("owner", {}).get("login", "").casefold() != "vivekp088"
                or row.get("name") not in allowed):
            continue
        records.append({k: row[k] for k in ("name", "created_at", "pushed_at")})
    if not records or len({r["name"] for r in records}) != len(records):
        raise ValueError("Missing or duplicate public project records")
    return {"schema_version": 1, "observed_at": observed,
            "projects": sorted(records, key=lambda r: r["name"])}

def summarize(data, catalog):
    names = {p["name"]: p["domain"] for p in catalog}
    if len(names) != len(catalog) or any(d not in {x[0] for x in DOMAINS} for d in names.values()):
        raise ValueError("Invalid catalog domains")
    # Older snapshots retain the repository name used when they were recorded.
    if "enterprise-data-lab" in names:
        names["power-bi-service-desk"] = names["enterprise-data-lab"]
    now = timestamp(data["observed_at"])
    groups = {d[0]: [] for d in DOMAINS}
    seen = set()
    recent = 0
    for p in data["projects"]:
        name = p["name"]
        pushed, created = timestamp(p["pushed_at"]), timestamp(p["created_at"])
        if name not in names or name in seen or not created <= pushed <= now:
            raise ValueError(f"Invalid project metadata: {name}")
        seen.add(name)
        groups[names[name]].append(name)
        recent += now - pushed <= timedelta(days=7)
    if not seen:
        raise ValueError("No public engineering projects")
    for group in groups.values():
        group.sort()
    return now, groups, recent

def render(data, catalog, theme):
    now, groups, recent = summarize(data, catalog)
    dark = theme == "dark"
    bg, panel, border = ("#0d1726","#142337","#31445b") if dark else ("#f8fafc","#ffffff","#cbd5e1")
    fg, muted, grid = ("#f2f7ff","#a9bed2","#20324a") if dark else ("#14253a","#40566d","#e2e8f0")
    count = sum(map(len, groups.values()))
    # Two columns around a center hub; the row height adapts to catalog size.
    max_rows = max(map(len, groups.values()))
    ph = max(118, 69 + max_rows * 23)
    top = 90
    bottom = top + ph + 12
    mid = top + ph + 6
    height = bottom + ph + 68
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="760" height="{height}" viewBox="0 0 760 {height}" role="img" aria-labelledby="title desc">',
        '<title id="title">Engineering constellation</title>',
        f'<desc id="desc">{count} public projects organized by engineering domain. {recent} received a repository push in the preceding seven days, including automated activity.</desc>',
        f'<rect x="1" y="1" width="758" height="{height-2}" rx="18" fill="{bg}" stroke="{border}"/>',
        f'<g font-family="Arial, Helvetica, sans-serif" fill="{fg}">',
        '<text x="26" y="35" font-size="26" font-weight="700">Engineering constellation</text>',
        f'<text x="26" y="60" font-size="16" fill="{muted}">Public projects · updated {now.date().isoformat()} UTC</text>',
    ]
    boxes = [(26,top),(26,bottom),(452,top),(452,bottom)]
    # Connections are meaningful: each branch is one catalog domain.
    for (key, _, _, a, b), (x,y) in zip(DOMAINS, boxes):
        c = b if dark else a
        if not groups[key]:
            continue
        edge = x+282 if x<380 else x
        bend = 334 if x<380 else 426
        yy = y+ph/2
        parts.append(f'<path d="M380 {mid} H{bend} V{yy} H{edge}" fill="none" stroke="{c}" stroke-width="2" opacity=".8"/>')
    for (key,title,desc,a,b),(x,y) in zip(DOMAINS, boxes):
        projects = groups[key]
        if not projects:
            continue
        c = b if dark else a
        parts += [
            f'<rect x="{x}" y="{y}" width="282" height="{ph}" rx="12" fill="{panel}" stroke="{border}"/>',
            f'<rect x="{x+12}" y="{y+13}" width="4" height="33" rx="2" fill="{c}"/>',
            f'<text x="{x+26}" y="{y+30}" font-size="19" font-weight="700">{escape(title)}</text>',
            f'<text x="{x+26}" y="{y+48}" font-size="13" fill="{muted}">{escape(desc)}</text>',
            f'<text x="{x+263}" y="{y+31}" font-size="17" font-weight="700" fill="{c}" text-anchor="end">{len(projects)}</text>'
        ]
        for i,name in enumerate(projects):
            yy = y+72+i*23
            label = LABELS.get(name,name.replace("-"," ").title())
            if len(label) > 30:
                label = label[:29]+"…"
            parts += [f'<circle cx="{x+25}" cy="{yy-5}" r="3" fill="{c}"/>',
                      f'<text x="{x+37}" y="{yy}" font-size="15">{escape(label)}</text>']
    parts += [
        f'<circle cx="380" cy="{mid}" r="54" fill="{bg}" stroke="{border}" stroke-width="2"/>',
        f'<circle cx="380" cy="{mid}" r="45" fill="{panel}" stroke="{grid}"/>',
        f'<text x="380" y="{mid-1}" text-anchor="middle" font-size="34" font-weight="700">{count}</text>',
        f'<text x="380" y="{mid+19}" text-anchor="middle" font-size="13" fill="{muted}">projects</text>',
        f'<rect x="26" y="{height-50}" width="708" height="33" rx="8" fill="{panel}" stroke="{border}"/>',
        f'<text x="39" y="{height-29}" font-size="14" fill="{muted}">{recent} of {count} repos pushed in the last 7 days · includes automated updates</text>',
        '</g></svg>',''
    ]
    return "\n".join(parts)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--refresh-from", type=Path, help="JSON array from GitHub public repository metadata")
    args = parser.parse_args()
    catalog = json.loads(CATALOG.read_text())["projects"]
    if args.refresh_from:
        raw = json.loads(args.refresh_from.read_text())
        data = collect(raw,catalog,datetime.now(timezone.utc).isoformat().replace("+00:00","Z"))
    else:
        data = json.loads(DATA.read_text())
    outputs = {theme: render(data,catalog,theme) for theme in ("light","dark")}
    if args.refresh_from:
        DATA.write_text(json.dumps(data,indent=2)+"\n",encoding="utf-8")
    for theme, svg in outputs.items():
        (OUT / f"engineering-constellation-{theme}.svg").write_text(svg,encoding="utf-8")

if __name__ == "__main__":
    main()
