# python tools/sheet.py <folder of jpgs> [columns] : every picture on one sheet
import sys, glob
from PIL import Image
F = sorted(glob.glob(sys.argv[1] + '/*.jpg')); n = int(sys.argv[2]) if len(sys.argv) > 2 else 9; i0 = Image.open(F[0]); w = 280; h = w * i0.height // i0.width; c = Image.new('RGB', (n * (w + 4), ((len(F) + n - 1) // n) * (h + 4)))
for i, f in enumerate(F): c.paste(Image.open(f).resize((w, h)), (i % n * (w + 4), i // n * (h + 4)))
c.save(sys.argv[1] + '/sheet.png')
