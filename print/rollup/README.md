# GCIG roll-up banner (2026-12-05)

The client chose a roll-up (pull-up) banner over the teardrop flag. Layout follows the reference
they liked: logo on top, a pill list of what they do, a row of three photos, a slogan, and a dark
contact band at the bottom. Brand and logo are shared with `../teardrop/`.

## Files
- `GCIG-rollup-banner-850x2000mm.pdf`: print file, 856 x 2006 mm (850 x 2000 plus 3 mm bleed all
  round). Text, logo, icons and shapes are vector; the three photos are embedded at 163 dpi.
- `banner.png`: 3424 x 8024 (~102 dpi at full size) for printers that want an image.
- `GCIG-rollup-mockup.jpg`: the banner on a stand, for the client to approve.
- `build.py` writes `banner.html`; `crop_photos.py` writes `photos/`; `mockup.html` frames `banner.png`.
- `icons/`: Lucide line icons (lucide-static 0.460.0, ISC licence).

## Content (all from gcigkenya.org)
Programme names are the site's six programme areas; "Core focus" is the site's own label on
Disability inclusion. Photos are real GCIG photos (site gallery g04, g02, g08), cropped from the
full-size originals in `images/`, never retouched. The first version used g13 (young man on a
hand-cranked wheelchair); it is a soft Facebook copy that looked smoothed up close, so on
2026-12-07 it was swapped for g04 (members with a walking stick and crutches at a meeting),
which holds up at full size. If GCIG sends the phone original of g13, it can go back in.

## Print zones
Units in `build.py` are millimetres. Nothing sits in the top 30 mm (rail) or the bottom 100 mm
(inside the cassette); the last contact line ends at about 1860 mm. Text keeps 55 mm from the
sides. `banner.html` writes every text box in mm into `#report`, so after an edit run
`chrome --headless=new --dump-dom banner.html` and check the numbers rather than eyeballing.

## Render
- PDF: `chrome --headless=new --no-pdf-header-footer --virtual-time-budget=12000 --print-to-pdf=... banner.html`
- PNG: same page with `#px`, `--window-size=856,2006 --force-device-scale-factor=4 --screenshot=...`
Fonts come from Google Fonts, so render online.

## Before printing
Standard roll-up is 85 x 200 cm; if the printer's stand is 80 x 200 or wants different bleed or
safe zones, get their template and refit.
