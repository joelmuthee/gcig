"""GCIG roll-up banner, 850 x 2000 mm + 3 mm bleed. Units are millimetres.
Edit here, then render (see README). Outputs banner.html (and banner.svg)."""
import re

def inner(path):
    s = open(path, encoding='utf8').read()
    return re.search(r'<svg[^>]*>(.*)</svg>', s, re.S).group(1)

logo = inner('../teardrop/logo-vector.svg')
icon = {n: re.sub(r'<!--.*?-->', '', inner(f'icons/{n}.svg'), flags=re.S).strip()
        for n in ('accessibility', 'graduation-cap', 'hand-heart', 'users', 'droplets',
                  'scale', 'phone', 'globe', 'facebook', 'map-pin')}

def ico(name, x, y, size, colour, sw=2):
    s = size / 24
    return (f'<g transform="translate({x},{y}) scale({s})" fill="none" stroke="{colour}" '
            f'stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">{icon[name]}</g>')

W, H = 850, 2000
PAPER, GREEN, DEEP, AMBER, CLAY, INK = '#faf5ec', '#1e5c41', '#143f2d', '#d9821f', '#ac5129', '#1d2b23'

out = []
add = out.append

# background with bleed
add(f'<rect x="-3" y="-3" width="{W+6}" height="{H+6}" fill="{PAPER}"/>')
# soft corner swoosh under the logo (decoration only)
add(f'<path d="M-3 455 C240 445 560 445 853 425 L853 450 C560 470 240 470 -3 482 Z" fill="{GREEN}"/>')
add(f'<path d="M-3 494 C250 482 560 480 853 462" fill="none" stroke="{AMBER}" stroke-width="5"/>')

# logo + name
add(f'<svg x="{W/2-122}" y="45" width="244" height="241" viewBox="0 0 3155 3120">{logo}</svg>')
add(f'<text x="{W/2}" y="318" class="eyebrow">NGO · KENYA</text>')
add(f'<text x="{W/2}" y="364" class="name">Global Community</text>')
add(f'<text x="{W/2}" y="412" class="name">Initiative for Growth</text>')

# programmes
add(f'<text x="{W/2}" y="574" class="h2">Our programmes</text>')
rows = [('accessibility', 'Disability inclusion', True),
        ('graduation-cap', 'Education support', False),
        ('hand-heart', 'Children and the elderly', False),
        ('users', 'Women and youth empowerment', False),
        ('droplets', 'Health, water and environment', False),
        ('scale', 'Rights and governance', False)]
y0, ph, gap, x0, x1 = 602, 78, 12, 55, 795
for i, (ic, label, core) in enumerate(rows):
    y = y0 + i * (ph + gap)
    fill, stroke, txt = (GREEN, GREEN, PAPER) if core else ('#ffffff', '#d6cdbb', INK)
    add(f'<rect x="{x0}" y="{y}" width="{x1-x0}" height="{ph}" rx="{ph/2}" fill="{fill}" stroke="{stroke}" stroke-width="2.5"/>')
    cx, cy, r = x0 + ph / 2, y + ph / 2, ph / 2 - 7
    add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{AMBER if core else GREEN}"/>')
    add(ico(ic, cx - 21, cy - 21, 42, PAPER, 2.1))
    add(f'<text x="{x0+ph+18}" y="{cy+12}" class="pill" fill="{txt}">{label}</text>')
    if core:
        add(f'<rect x="{x1-176}" y="{cy-19}" width="158" height="38" rx="19" fill="{AMBER}"/>')
        add(f'<text x="{x1-97}" y="{cy+7}" class="tagc">CORE FOCUS</text>')

# GCIG in action
yl = 1184
add(f'<line x1="55" y1="{yl-9}" x2="270" y2="{yl-9}" stroke="{CLAY}" stroke-width="2.5"/>')
add(f'<line x1="580" y1="{yl-9}" x2="795" y2="{yl-9}" stroke="{CLAY}" stroke-width="2.5"/>')
add(f'<rect x="285" y="{yl-36}" width="280" height="54" rx="27" fill="{CLAY}"/>')
add(f'<text x="{W/2}" y="{yl}" class="lbl">GCIG IN ACTION</text>')
add('<defs>' + ''.join(f'<clipPath id="t{i}"><rect x="{55+i*250}" y="1222" width="240" height="270" rx="14"/></clipPath>' for i in range(3)) + '</defs>')
for i, f in enumerate(('crutches', 'gift', 'meal')):
    add(f'<image href="photos/{f}.jpg" x="{55+i*250}" y="1222" width="240" height="270" '
        f'preserveAspectRatio="xMidYMid slice" clip-path="url(#t{i})"/>')
    add(f'<rect x="{55+i*250}" y="1222" width="240" height="270" rx="14" fill="none" stroke="{PAPER}" stroke-width="3"/>')

# slogan
add(f'<text x="{W/2}" y="1570" class="slogan">No one left out of <tspan fill="{AMBER}">growth.</tspan></text>')

# contact band (bottom 100 mm sits in the cassette, so contacts end above 1890)
add(f'<path d="M-3 1645 C260 1618 560 1620 853 1598 L853 2003 L-3 2003 Z" fill="{DEEP}"/>')
add(f'<path d="M-3 1645 C260 1618 560 1620 853 1598" fill="none" stroke="{AMBER}" stroke-width="6"/>')
lines = [('phone', '0722 967 058  ·  0720 615 606', 'c1', 1700, 40),
         ('globe', 'gcigkenya.org', 'c2', 1758, 34),
         ('facebook', 'Global Community Initiative For Growth (GCIG)', 'c3', 1808, 30),
         ('map-pin', 'Our office: Ngong, Kajiado County', 'c3', 1852, 30)]
for ic, t, cls, y, s in lines:
    add(f'<g class="cl" data-icon="{ic}" data-size="{s}" data-y="{y}"><text x="{W/2}" y="{y}" class="{cls}">{t}</text></g>')

STYLE = f'''
 .eyebrow{{font:700 17px Karla,sans-serif;letter-spacing:.32em;fill:{CLAY};text-anchor:middle}}
 .name{{font:600 44px Fraunces,serif;fill:{DEEP};text-anchor:middle}}
 .h2{{font:700 58px Fraunces,serif;fill:{INK};text-anchor:middle}}
 .pill{{font:700 34px Karla,sans-serif}}
 .tagc{{font:700 17px Karla,sans-serif;letter-spacing:.12em;fill:#fff;text-anchor:middle}}
 .lbl{{font:700 24px Karla,sans-serif;letter-spacing:.18em;fill:#fff;text-anchor:middle}}
 .slogan{{font:700 50px Fraunces,serif;fill:{INK};text-anchor:middle}}
 .c1{{font:700 40px Karla,sans-serif;fill:#fff;text-anchor:middle}}
 .c2{{font:700 34px Karla,sans-serif;fill:#f0b45c;text-anchor:middle}}
 .c3{{font:600 26px Karla,sans-serif;fill:#e8e1d3;text-anchor:middle}}
'''
icons_js = {k: icon[k] for k in ('phone', 'globe', 'facebook', 'map-pin')}
svg = (f'<svg id="art" xmlns="http://www.w3.org/2000/svg" viewBox="-3 -3 {W+6} {H+6}">'
       f'<style>{STYLE}</style>{"".join(out)}</svg>')

import json
html = f'''<!doctype html><html><head><meta charset="utf-8"><title>GCIG roll-up banner</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600;9..144,700&family=Karla:wght@600;700&display=block" rel="stylesheet">
<style>@page{{size:{W+6}mm {H+6}mm;margin:0}}html,body{{margin:0}}#art{{display:block;width:{W+6}mm;height:{H+6}mm}}
body.px #art{{width:100vw;height:auto}}</style></head><body>{svg}
<pre id="report" style="display:none"></pre>
<script>
if (location.hash === '#px') document.body.classList.add('px');
const ICONS = {json.dumps(icons_js)};
document.fonts.ready.then(() => {{
  // centre icon + text together on each contact line, now that real text widths are known
  document.querySelectorAll('g.cl').forEach(g => {{
    const t = g.querySelector('text'), s = +g.dataset.size, y = +g.dataset.y;
    const w = t.getBBox().width, isz = s * 0.95, gap = s * 0.45, total = isz + gap + w;
    const left = 425 - total / 2;
    t.setAttribute('text-anchor', 'start'); t.style.textAnchor = 'start'; t.setAttribute('x', left + isz + gap);
    const ns = 'http://www.w3.org/2000/svg', ig = document.createElementNS(ns, 'g');
    ig.setAttribute('transform', `translate(${{left}},${{y - s * 0.78}}) scale(${{isz / 24}})`);
    ig.setAttribute('fill', 'none'); ig.setAttribute('stroke', '#f0b45c'); ig.setAttribute('stroke-width', '2');
    ig.setAttribute('stroke-linecap', 'round'); ig.setAttribute('stroke-linejoin', 'round');
    ig.innerHTML = ICONS[g.dataset.icon]; g.appendChild(ig);
  }});
  // measurement report: every text box in mm
  const rep = [...document.querySelectorAll('#art text')].map(t => {{
    const b = t.getBBox(); return [t.textContent.slice(0, 40), +b.x.toFixed(1), +b.y.toFixed(1), +(b.x + b.width).toFixed(1), +(b.y + b.height).toFixed(1)];
  }});
  document.getElementById('report').textContent = JSON.stringify(rep);
  document.body.dataset.ready = '1';
}});
</script></body></html>'''
open('banner.html', 'w', encoding='utf8').write(html)
print('ok', len(html))
