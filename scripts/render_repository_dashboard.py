"""Render a versioned dashboard from public repository metadata; no network."""
from collections import Counter
from datetime import date
from html import escape
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SNAPSHOT = ROOT / 'docs/metrics/snapshot-2026-12-22.json'
OUTPUT = ROOT / 'assets/brand/repository-dashboard.svg'

def render(data):
    rows = data['repositories']
    names = {row['name'] for row in rows}
    if len(rows) != len(names) or not rows:
        raise ValueError('Repository names must be unique and nonempty')
    observed = date.fromisoformat(data['observed_date'])
    years = Counter()
    for row in rows:
        created = date.fromisoformat(row['created_at'][:10])
        if created > observed:
            raise ValueError('Creation date is after snapshot')
        years[created.year] += 1
    projects = [r for r in rows if not r['archived'] and r['name'] not in {'Vivekp088', 'vivekp088.github.io'}]
    languages = Counter(r['primary_language'] or 'Unspecified' for r in projects)
    width = 760
    h = 265 + 38 * len(languages)
    lines = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{h}" viewBox="0 0 {width} {h}" role="img" aria-labelledby="t d">',
             '<title id="t">Repository growth and composition</title>',
             '<desc id="d">Counts based on repository metadata, not commit volume or proficiency.</desc>',
             f'<rect x="1" y="1" width="{width-2}" height="{h-2}" rx="17" fill="#142337" stroke="#31445b"/>',
             '<g font-family="Arial, Helvetica, sans-serif" fill="#f2f7ff">',
             '<text x="28" y="39" font-size="23" font-weight="700">Public engineering activity</text>',
             f'<text x="28" y="65" fill="#a9bed2" font-size="14">Snapshot {observed.isoformat()} · {len(rows)} public repositories · {len(projects)} active lab and engineering projects</text>',
             '<text x="28" y="104" font-size="17" font-weight="700">Creation history · currently public repositories</text>']
    total = 0
    year_rows = sorted(years.items())
    for i, (year, count) in enumerate(year_rows):
        total += count
        y = 128 + i * 26
        lines += [f'<text x="28" y="{y+14}" font-size="14">{year}</text>',
                  f'<rect x="100" y="{y}" width="{max(1, 540*total/len(rows)):.2f}" height="19" rx="4" fill="#63d8c7"/>',
                  f'<text x="654" y="{y+14}" fill="#a9bed2" font-size="14">{total}</text>']
    y0 = 128 + len(year_rows)*26 + 30
    lines.append(f'<text x="28" y="{y0}" font-size="17" font-weight="700">GitHub primary language · project count</text>')
    for i, (lang, count) in enumerate(languages.most_common()):
        y = y0 + 16 + i*30
        lines += [f'<text x="28" y="{y+14}" font-size="14">{escape(lang)}</text>',
                  f'<rect x="135" y="{y}" width="{450*count/max(1,len(projects)):.2f}" height="19" rx="4" fill="#63d8c7"/>',
                  f'<text x="654" y="{y+14}" fill="#a9bed2" font-size="14">{count}</text>']
    lines += ['</g></svg>','']
    return '\n'.join(lines)

if __name__ == '__main__':
    data = json.loads(SNAPSHOT.read_text(encoding='utf-8'))
    output = render(data)
    OUTPUT.write_text(output, encoding='utf-8')
    print(f'Wrote {OUTPUT.relative_to(ROOT)}')
