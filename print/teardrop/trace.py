import sys, vtracer
from PIL import Image
src = sys.argv[1]
im = Image.open(src).convert('RGBA')
bb = im.getchannel('A').point(lambda a: 255 if a > 20 else 0).getbbox()
im = im.crop(bb); print('bbox', bb, im.size)
W, H = im.size
big = im.resize((W*5, H*5), Image.LANCZOS)
# composite on white, split into dark ink and light grid
bg = Image.new('RGBA', big.size, (255,255,255,255)); bg.alpha_composite(big)
g = bg.convert('L')
dark = g.point(lambda v: 0 if v < 110 else 255).convert('1')
grid = g.point(lambda v: 0 if 110 <= v < 235 else 255).convert('1')
dark.save('ink.png'); grid.save('grid.png')
for name in ('ink','grid'):
    vtracer.convert_image_to_svg_py(f'{name}.png', f'{name}.svg', colormode='binary', mode='spline',
        filter_speckle=8, corner_threshold=60, length_threshold=4.0, splice_threshold=45, path_precision=2)
print(big.size)
