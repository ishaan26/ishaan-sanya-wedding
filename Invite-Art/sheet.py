# python sheet.py <folder> <out.png> [width] : the five key frames side by side
import sys
from PIL import Image
d, o = sys.argv[1:3]; w = int(sys.argv[3]) if len(sys.argv) > 3 else 432; h = w * 16 // 9; c = Image.new('RGB', (5 * (w + 8), h))
for i, n in enumerate(['vyah', 'bhajan', 'saant', 'music', 'wedding']): c.paste(Image.open(f'{d}/{n}.png').convert('RGB').resize((w, h), Image.LANCZOS), (i * (w + 8), 0))
c.save(o)
