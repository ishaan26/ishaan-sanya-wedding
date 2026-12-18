# python tools/sheet.py <dir> <cols> <width>  -> <dir>.png contact sheet
import sys, glob
from PIL import Image
d, c, w = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
a = [Image.open(x).convert('RGB') for x in sorted(glob.glob(d + '/*.png'))]
h = round(a[0].height * w / a[0].width); s = Image.new('RGB', (c * (w + 4), -(-len(a) // c) * (h + 4)))
for i, x in enumerate(a): s.paste(x.resize((w, h)), (i % c * (w + 4), i // c * (h + 4)))
s.save(d + '.png')
