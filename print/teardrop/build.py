"""Build the GCIG teardrop flag artwork (flag.html) from logo-vector.svg.
viewBox 1000 x 2800, pole sleeve on the left. Re-run after any copy change,
then render with render.ps1."""
import re
logo = open('logo-vector.svg').read()
logo_inner = re.search(r'<svg[^>]*>(.*)</svg>', logo, re.S).group(1)

SHAPE = "M40 2800 L40 520 C40 200 300 20 600 20 C860 20 990 220 990 560 C990 1400 760 2250 40 2800 Z"
P0, P1, P2, P3 = (990, 560), (990, 1400), (760, 2250), (40, 2800)

def right_edge(y):
    # x of the curved edge at height y (binary search on t)
    lo, hi = 0.0, 1.0
    for _ in range(60):
        t = (lo + hi) / 2
        yt = (1-t)**3*P0[1] + 3*(1-t)**2*t*P1[1] + 3*(1-t)*t**2*P2[1] + t**3*P3[1]
        lo, hi = (t, hi) if yt < y else (lo, t)
    t = lo
    return (1-t)**3*P0[0] + 3*(1-t)**2*t*P1[0] + 3*(1-t)*t**2*P2[0] + t**3*P3[0]

def cx(y):  # centre of the usable width at y (sleeve is 0-40)
    return round((40 + 30 + (right_edge(y) if y > 560 else 990)) / 2)

def text(y, s, cls):
    return f'<text x="{cx(y)}" y="{y}" class="{cls}">{s}</text>'

lines = [
    text(800, 'NGO · KENYA', 'eyebrow'),
    text(885, 'Global Community', 'name'),
    text(960, 'Initiative for Growth', 'name'),
    f'<rect x="{cx(1030)-60}" y="1022" width="120" height="8" rx="4" fill="#d9821f"/>',
    text(1190, 'No one', 'tag'),
    text(1330, 'left out', 'tag'),
    text(1470, 'of <tspan fill="#d9821f">growth.</tspan>', 'tag'),
    text(1580, 'Standing with persons', 'body'),
    text(1636, 'with disabilities and', 'body'),
    text(1692, 'communities across Kenya', 'body'),
    f'<text x="{cx(1955)}" y="1915" class="web">gcigkenya.org</text>',
    f'<text x="{cx(1955)}" y="1995" class="phone">0722 967 058</text>',
    '<circle cx="112" cy="2160" r="8" fill="#d9821f"/><text x="136" y="2172" class="prog">Disability inclusion</text>',
    '<circle cx="112" cy="2214" r="8" fill="#d9821f"/><text x="136" y="2226" class="prog">Education support</text>',
    '<circle cx="112" cy="2268" r="8" fill="#d9821f"/><text x="136" y="2280" class="prog">Women and youth</text>',
    '<circle cx="112" cy="2322" r="8" fill="#d9821f"/><text x="136" y="2334" class="prog">Care for the elderly</text>',
]

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 2800" width="1000" height="2800">
<defs><clipPath id="tear"><path d="{SHAPE}"/></clipPath></defs>
<style>
 .eyebrow{{font:700 30px Karla,sans-serif;letter-spacing:.32em;fill:#ac5129;text-anchor:middle}}
 .name{{font:600 64px Fraunces,serif;fill:#143f2d;text-anchor:middle}}
 .tag{{font:700 140px Fraunces,serif;fill:#1d2b23;text-anchor:middle;letter-spacing:0}}
 .body{{font:600 42px Karla,sans-serif;fill:#43554a;text-anchor:middle}}
 .web{{font:700 70px Karla,sans-serif;fill:#faf5ec;text-anchor:middle}}
 .prog{{font:600 34px Karla,sans-serif;fill:#faf5ec;fill-opacity:.88}}
 .phone{{font:700 58px Karla,sans-serif;fill:#f0b45c;text-anchor:middle;letter-spacing:.03em}}
</style>
<g clip-path="url(#tear)">
  <rect width="1000" height="2800" fill="#faf5ec"/>
  <path d="M0 1790 C260 1740 520 1730 1000 1690 L1000 2800 L0 2800 Z" fill="#1e5c41"/>
  <path d="M0 1790 C260 1740 520 1730 1000 1690" fill="none" stroke="#d9821f" stroke-width="14"/>
  <path d="M0 2140 C300 2100 600 2080 1000 2040 L1000 2800 L0 2800 Z" fill="#143f2d"/>
  <svg x="{cx(470)-285}" y="190" width="570" height="564" viewBox="0 0 3155 3120">{logo_inner}</svg>
  {''.join(lines)}
</g>
</svg>'''
open('flag.svg', 'w', encoding='utf8').write(svg)

html = f'''<!doctype html><html><head><meta charset="utf-8"><title>GCIG teardrop flag</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600;9..144,700&family=Karla:wght@600;700&display=block" rel="stylesheet">
<style>@page{{size:1000px 2800px;margin:0}}html,body{{margin:0;background:transparent}}svg{{display:block}}</style>
</head><body>{svg}</body></html>'''
open('flag.html', 'w', encoding='utf8').write(html)
for y in (2172, 2374):
    print(y, 'right edge', round(right_edge(y)), 'usable width', round(right_edge(y) - 70 - 30), 'centre', cx(y))
