"""Crop (never retouch) the three GCIG originals to the banner tile aspect.
focus = vertical centre of the crop as a fraction of image height."""
from PIL import Image, ImageOps
SRC = '../../images/'
TILES = [  # (output, original, focus_y)
    ('crutches.jpg', '480970621_122144633516574271_2450036434602155641_n.jpg', 0.55),
    ('gift.jpg',  '480511107_122144633570574271_668595414238412392_n.jpg', 0.45),
    ('meal.jpg',  '509592427_122165440988574271_6802863348924113043_n.jpg', 0.50),
]
AR = 240 / 270
for out, src, fy in TILES:
    im = ImageOps.exif_transpose(Image.open(SRC + src)).convert('RGB')
    W, H = im.size
    if W / H > AR:
        w = round(H * AR); box = ((W - w) // 2, 0, (W - w) // 2 + w, H)
    else:
        h = round(W / AR); top = min(max(0, round(fy * H - h / 2)), H - h); box = (0, top, W, top + h)
    c = im.crop(box)
    c.save('photos/' + out, quality=92, progressive=False, optimize=True)
    print(out, c.size, 'dpi at 240mm:', round(c.width / (240 / 25.4)))
