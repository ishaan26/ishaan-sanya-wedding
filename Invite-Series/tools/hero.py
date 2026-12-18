# python tools/hero.py <folder with the renders of ../Invite-Art/hands.py> : packs the home page's opening scene and the closed covers of its cards
# The hands themselves are packed by tools/hands.py
import os, sys
from PIL import Image
here = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); O, W, R = f'{here}/site/home', f'{here}/work', sys.argv[1]; tot = 0


def save(im, name, q=82, rgb=False):
    global tot
    p = f'{O}/{name}.webp'; (im.convert('RGB') if rgb else im).save(p, quality=q, method=6, alpha_quality=80) if not rgb else im.convert('RGB').save(p, quality=q, method=6); tot += os.path.getsize(p); print(name, im.size, os.path.getsize(p) // 1024, 'KB')


# ---------- the world round them
fit = lambda im, w: im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
save(Image.open(f'{R}/lantern.png').convert('RGBA'), 'lantern', 80); save(Image.open(f'{R}/lamp.png').convert('RGBA'), 'lamp', 84); save(Image.open(f'{R}/garland.png').convert('RGBA'), 'garland', 80)
p = Image.open(f'{R}/palace.png').convert('RGBA'); p = p.crop((0, 0, p.width, round(p.height * .8))); save(fit(p, 1800), 'palace', 78)

# ---------- covers. The doors are drawn on the invite's own 1440 x 3140 sheet; a card shows 1220 x 1500 of it
def sheet(f):
    im = Image.open(f'{W}/{f}/door.png').convert('RGB'); k = im.width / 1440; return im.crop((round(110 * k), round(820 * k), round(1330 * k), round(2320 * k))).resize((860, 1057), Image.LANCZOS)
for f in ('vyah', 'music', 'wedding'): save(sheet(f), f'{f}_cover', 78, True)
save(fit(Image.open(f'{W}/bhajan/petal.png').convert('RGBA'), 380), 'bhajan_cover', 80); save(fit(Image.open(f'{W}/saant/leaf.png').convert('RGBA'), 260), 'saant_cover', 80)
save(fit(Image.open(f'{R}/silk.png').convert('RGBA'), 440), 'haldi_cover', 80)
for f in ('vyah', 'bhajan', 'saant', 'music'): save(fit(Image.open(f'{W}/{f}/seal.png').convert('RGBA'), 280), f'{f}_seal', 84)
print('total', tot // 1024, 'KB')
