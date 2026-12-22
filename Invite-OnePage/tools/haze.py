"""The wedding courtyard out of focus, for when the varmalas come forward. Run from Invite-OnePage, again whenever
src/lib/scenes.js changes:

uv run --with pillow tools/haze.py
"""
import json
import subprocess
from pathlib import Path

from PIL import Image, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
scene, eye, (left, top, width, height) = json.loads(subprocess.check_output(
    ['node', '--input-type=module', '-e', "import { court, EYE, HAZE } from './src/lib/scenes.js'; console.log(JSON.stringify([court, EYE, HAZE]))"], cwd=ROOT))

UNIT = .5  # pixels per drawing unit while putting the picture together
sheet = Image.new('RGBA', (round(width * UNIT), round(height * UNIT)), '#ecdcc4')
for layer in scene['layers']:
    x, y, w, h = layer['r']
    scale = layer['d'] / (layer['d'] - scene['end'])  # as the page draws it when the walk is over
    art = Image.open(ROOT / f"public/art/wedding/a/{layer['n']}.webp").convert('RGBA')
    art = art.resize((round(w * scale * UNIT) + 1, round(h * scale * UNIT)), Image.LANCZOS)
    places = [(x, art)]
    if layer.get('row'):  # mirrored neighbours, turned over at the edges of the drawing
        turned = art.transpose(Image.FLIP_LEFT_RIGHT)
        places += [(2 * edge - x - w, turned) for edge in (-180, 1260)]
        places += [(x + shift, art) for shift in (-2880, 2880)]
    for at, picture in places:
        spot = [round((e + (p - e) * scale - o) * UNIT) for e, p, o in zip(eye, (at, y), (left, top))]
        piece = Image.new('RGBA', sheet.size)
        piece.paste(picture, spot)
        sheet.alpha_composite(piece)

soft = sheet.convert('RGB').filter(ImageFilter.GaussianBlur(48 * UNIT))
soft.resize((1400, round(1400 * height / width)), Image.LANCZOS).save(ROOT / 'public/art/wedding/haze.webp', quality=80, method=6)
