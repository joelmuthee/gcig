import vtracer
from PIL import Image, ImageFilter, ImageChops
ink = Image.open('ink.png').convert('L')          # 0 = ink
near = ink.filter(ImageFilter.MinFilter(15))       # grow ink by 7px
g = Image.open('grid.png').convert('L')           # 0 = grey
# grey pixel AND not near ink -> keep
out = ImageChops.lighter(g, ImageChops.invert(near))
out = out.filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.MinFilter(3))
out.convert('1').save('grid2.png')
vtracer.convert_image_to_svg_py('grid2.png','grid.svg', colormode='binary', mode='spline',
    filter_speckle=30, corner_threshold=60, length_threshold=4.0, splice_threshold=45, path_precision=2)
