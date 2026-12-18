# python tools/cards.py : the home page's pictures, put together from each invite's own opening scene, so a card always matches what it opens
# Each card is a little window: far (sky and ground), mid (what the day is about), live (the part that moves), near (its own frame: canopy, banana pillars, stage or carved gate)
import os, json, numpy as np
from PIL import Image
here = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); O = f'{here}/site/home'; os.makedirs(O, exist_ok=True)
X0, Y0, W, H, S = -70, 210, 1220, 1500, .78 # design px shown, plus a margin for the parallax
CARD = dict(
    vyah=dict(far='sky t1 t2 floor', mid='lot2 music', live='bell0 bell1', near='canopy toran pots'),
    bhajan=dict(far='sky t1 t2 floor lot2 lot1', mid='', live='FLAMES', near='gateb gate toran bell0 bell1 bell2 bell3 steps lamps music', top=1),
    haldi=dict(far='sky t1', mid='t2 lot1', live='', near='gateb gate toran pots'),
    saant=dict(far='sky t1 t2 floor lot2', mid='music', live='FLAMES', near='canopy toran'),
    music=dict(far='sky floor', mid='eq', live='ball', near='steps music bell0 bell1 bell2 bell3'),
    wedding=dict(far='sky t1 floor lot2 lot1', mid='fw0 fw1 fw2', live='FLAMES', near='gateb gate toran curtain steps lamps mandap', top=1),
)
size = (round(W * S), round(H * S))


def flames(rows):
    a = np.zeros((size[1], size[0], 4)); ss = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
    for x, y, h, L, s in rows:
        if s != 'a': continue
        w2, h2 = h * .62 * S, h * 1.12 * S; cx, by = (x - X0) * S, (y - Y0) * S; x0, x1, y0, y1 = int(cx - w2 / 2), int(cx + w2 / 2) + 1, int(by - h2), int(by) + 1
        if x0 < 0 or y0 < 0 or x1 >= size[0] or y1 >= size[1]: continue
        X, Y = np.meshgrid((np.arange(x0, x1) + .5 - cx) / w2, (by - np.arange(y0, y1) - .5) / h2); drop = lambda px, py, w: (lambda q: w * q ** .5 * (1 - q) ** .95 * 2.15 - abs(px))(np.clip(py, 0, 1)); n = .012 * np.sin(Y * 17 + x)
        m = 1 / max(8, w2); o = drop(X + n, Y, .42); i = drop(X + n * .6, Y * 1.65 - .06, .25); al = ss(0, max(.045, m), o) * ss(0, .02, Y); t = ss(.15, .95, Y)[..., None]; c = np.array([1, .72, .2]) * (1 - t) + np.array([.94, .26, .05]) * t; t = ss(0, .07, i)[..., None]; c = c * (1 - t) + np.array([1, .9, .52]) * t
        p = a[y0:y1, x0:x1]; al = al[..., None]; p[..., :3] = c * al + p[..., :3] * (1 - al); p[..., 3:] = al + p[..., 3:] * (1 - al)
    a[..., :3] = np.where(a[..., 3:] > 0, a[..., :3] / np.maximum(a[..., 3:], 1e-6), 0); return Image.fromarray((a * 255).round().astype('uint8'), 'RGBA')


tot = 0
for f, c in CARD.items():
    w = f'{here}/work/{f}'; m = json.load(open(f'{w}/a.json')); n = []
    for part in ('far', 'mid', 'live', 'near'):
        im = Image.new('RGBA', size); L = c[part].split()
        for k in L:
            if k == 'FLAMES': im = flames(m['flames']); continue
            x, y, ww, hh = m['layers']['a_' + k]['r']; p = Image.open(f'{w}/a_{k}.png').convert('RGBA').resize((max(1, round(ww * S)), max(1, round(hh * S))), Image.LANCZOS); t = Image.new('RGBA', size); t.paste(p, (round((x - X0) * S), round((y - Y0) * S))); im = Image.alpha_composite(im, t)
        if not L: continue
        p = f'{O}/{f}_{part}.webp'; (im.convert('RGB') if part == 'far' else im).save(p, quality=82, method=6); n.append((part, os.path.getsize(p) // 1024)); tot += os.path.getsize(p)
    print(f, n)
print('cards', tot // 1024, 'KB')


# the two garlands that close into a ring round the names: both halves on one square, so they always meet
m = json.load(open(f'{here}/work/home/g.json'))['layers']; q = 1124
for nm in ('left', 'right'):
    x, y, ww, hh = m[nm]['r']; t = Image.new('RGBA', (q, q)); t.paste(Image.open(f'{here}/work/home/{nm}.png').convert('RGBA').resize((round(ww), round(hh)), Image.LANCZOS), (round(x - 542 + q / 2), round(y - 963 + q / 2)))
    t = t.resize((900, 900), Image.LANCZOS); z = np.asarray(t).astype(float) / 255; g = z[..., :3].mean(-1, keepdims=True); z = np.concatenate([np.clip(1 - (1 - np.clip(g + (z[..., :3] - g) * 1.08, 0, 1)) ** 1.55, 0, 1), z[..., 3:]], -1); Image.fromarray((z * 255).round().astype('uint8'), 'RGBA').save(f'{O}/{nm}.webp', quality=84, method=6); print(nm, os.path.getsize(f'{O}/{nm}.webp') // 1024, 'KB')

# loose flowers for the ring and the air: one strip of eight
g = Image.new('RGBA', (8 * 112, 112))
for i, (f, c) in enumerate((('wedding', 0), ('wedding', 1), ('wedding', 2), ('wedding', 4), ('wedding', 5), ('wedding', 7), ('vyah', 0), ('vyah', 2))): t = Image.open(f'{here}/work/{f}/petals.png').convert('RGBA'); u, v = t.width / 4, t.height / 3; g.paste(t.crop((round(c % 4 * u), round(c // 4 * v), round(c % 4 * u + u), round(c // 4 * v + v))).resize((112, 112), Image.LANCZOS), (i * 112, 0))
g.save(f'{O}/bits.webp', quality=86, method=6); print('bits', os.path.getsize(f'{O}/bits.webp') // 1024, 'KB')
