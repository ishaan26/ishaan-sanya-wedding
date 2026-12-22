# Builds the pieces of the wedding hall: bare marble and candles from generated pictures, dressed with flowers cut from
# photographs (flowers.py). Prompts and photo sources are in wedding-art.md. Run in Invite-OnePage, with the folder of originals:
#   uv run --with pillow --with numpy --with opencv-python-headless python tools/hall.py <originals> [<output folder>]
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np
from PIL import Image, ImageFilter
from flowers import Canvas, Shop, dress, ease, fit, grey, hanging, knot, lit, outline, rope, swag

SRC = Path(sys.argv[1])
OUT = Path(sys.argv[2]) if len(sys.argv) > 2 else Path(__file__).resolve().parents[1] / 'public/art/wedding/hall'
OUT.mkdir(parents=True, exist_ok=True)
SHADE = np.array([5, 9, 26]) / 255  # the midnight blue the hall fades to; --night in WeddingScene.svelte


def load(name):
    return np.asarray(Image.open(SRC / f'{name}.png').convert('RGBA')).astype('float32') / 255


def grade(a, gain=1.0, warm=(1, 1, 1), sat=1.0):
    rgb = a[..., :3]
    rgb = (grey(rgb) + (rgb - grey(rgb)) * sat) * np.array(warm, 'float32') * gain
    a = a.copy()
    a[..., :3] = np.where(rgb < .7, rgb, .7 + .3 * np.tanh((rgb - .7) / .3)).clip(0, 1)
    return a


def moonlit(a, cool=(.72, .9, 1.36), below=.34):
    """Night: whatever the candles do not reach turns blue. What they light keeps its own colour."""
    t = np.clip(grey(a[..., :3]) / below, 0, 1)
    a = a.copy()
    a[..., :3] *= np.array(cool, 'float32') * (1 - t) + t
    return a


def clean(a, low=.88, high=.96):
    """Drops the pale haze a generated cut-out leaves in its opening, and gives the edge the colour of the solid part."""
    solid = (a[..., 3] > high).astype('float32')
    def soft(v):
        return np.asarray(Image.fromarray((v * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(3))).astype('float32') / 255
    near = np.stack([soft(a[..., i] * solid) for i in range(3)], -1) / np.maximum(soft(solid), .02)[..., None]
    out = np.empty_like(a)
    out[..., :3] = np.where(solid[..., None] > 0, a[..., :3], near.clip(0, 1))
    out[..., 3] = np.clip((a[..., 3] - low) / (high - low), 0, 1)
    return out


def save(a, name, quality=84, alpha=90):
    im = Image.fromarray((a.clip(0, 1) * 255).round().astype('uint8'), 'RGBA' if a.shape[2] == 4 else 'RGB')
    im.save(OUT / f'{name}.webp', quality=quality, method=6, alpha_quality=alpha)
    print(name, im.size, (OUT / f'{name}.webp').stat().st_size // 1024, 'KB')


def reflect(a, share, strength):
    """What a polished floor gives back: upside down, softer and fainter the further down it goes."""
    h = round(a.shape[0] * share)
    im = Image.fromarray((a[::-1][:h] * [255, 255, 255, 255]).astype('uint8'), 'RGBA')
    near, far = (np.asarray(im.filter(ImageFilter.GaussianBlur(r))).astype('float32') / 255 for r in (2, 9))
    t = np.linspace(0, 1, h, dtype='float32')[:, None, None]
    r = near * (1 - t) + far * t
    r[..., 3:] *= strength * (1 - t) ** 1.6
    return r


def arch(name, zoom, gain, side, top, glow, flowers, lamps, seed):
    """flowers(canvas, shop, rng, at, line): at(x, y) turns a place in the original picture into one on the canvas."""
    a = grade(clean(load(name))[2:-2, 3:-3], 1, (1.03, 1, .97), .96)
    a[..., :3] *= gain + (1.08 - gain) * ease(grey(a[..., :3]), .5, .75)  # the stone goes darker, the flames do not
    a = fit(moonlit(a, below=.56), width=round((a.shape[1] + 6) * zoom))
    h, w = a.shape[:2]
    line = outline(a, *(v * zoom for v in glow))
    m = round(w * side)
    # Walls carry on past the picture: the mouldings run on and sink into the night.
    ramp = np.linspace(0, 1, m, dtype='float32')[None, :, None]
    def run(edge):
        strip = np.repeat(edge.mean(1)[:, None], m, 1)
        strip[..., :3] = strip[..., :3] * (1 - .85 * ramp) + SHADE * .85 * ramp
        strip[..., 3] = 1
        return strip
    a = np.concatenate([run(a[:, :6])[:, ::-1], a, run(a[:, -6:])], 1)
    n = round(h * top)
    up = np.repeat(a[:8].mean(0, keepdims=True), n, 0)
    t = np.linspace(1, 0, n, dtype='float32')[:, None, None] ** .6
    up[..., :3] = up[..., :3] * (1 - t) + SHADE * t
    up[..., 3] = 1
    a = np.concatenate([up, a])
    c = Canvas(*a.shape[:2])
    flowers(c, Shop(SRC), np.random.default_rng(seed), lambda x, y: (x * zoom + m, y * zoom + n), line + [m, n])
    W = w + 2 * m
    a = dress(a, lit(c.a, [((x * w + m) / W, (y * h + n) / W, s, r * w / W) for x, y, s, r in lamps], .25), .6, 8 * zoom)
    save(np.concatenate([a, reflect(a[n:], .25, .6)]), name, 80)


def length(line):
    return np.hypot(*np.diff(line, axis=0).T).sum()


def tall():
    k = 1.2
    def flowers(c, shop, rng, at, line):
        pins = [(66, 352), (178, 338), (300, 338)]
        for m in (lambda x: x, lambda x: 862 - x):
            for (x0, y0), (x1, y1) in zip(pins, pins[1:]):
                swag(c, shop, rng, at(m(x0), y0), at(m(x1), y1), 42 * k, 17 * k)
            for (x, y), l in zip(pins, (150, 78, 44)):
                q = hanging(shop, rng, l * k * rng.uniform(.85, 1.15), 15 * k)
                X, Y = at(m(x), y)
                c.lay(q, X, Y + len(q) / 2, 0, False, .5, 4 * k)
            for x, y in pins:
                knot(c, shop, rng, *at(m(x), y), 42 * k, 7)
        c.drape(rope(shop, rng, length(line), 64 * k, 'tuberose', 150 * k), line, .55, 6 * k)
        for x, l, w in ((84, 300, 25), (112, 395, 26), (56, 235, 24), (138, 250, 23), (776, 340, 25), (748, 250, 24), (804, 215, 24), (722, 170, 22)):
            q = hanging(shop, rng, l * k, w * k)
            X, Y = at(x, 770)
            c.lay(q, X, Y + len(q) / 2, rng.uniform(-.6, .6), False, .5, 4 * k)
        knot(c, shop, rng, *at(70, 764), 104 * k, 12)
        knot(c, shop, rng, *at(116, 790), 92 * k, 10)
        knot(c, shop, rng, *at(790, 768), 98 * k, 11)
        knot(c, shop, rng, *at(744, 786), 98 * k, 11)
    arch('arch-tall', k, .94, .22, .15, (30, 16, 800), flowers, [(x, y, s, d) for x0, y, s, d in ((.055, .69, .9, .17), (.09, .5, .85, .2), (.25, .33, .78, .2), (.1, .2, .5, .16)) for x in (x0, 1 - x0)] + [(.5, .24, .72, .2)], 7)


def wide():
    k = 1.15
    def flowers(c, shop, rng, at, line):
        for m, f in (lambda x: x, False), (lambda x: 1671 - x, True):
            pins = [(350 - 118 * i, 146) for i in range(6)]
            for (x0, y0), (x1, y1) in zip(pins, pins[1:]):
                swag(c, shop, rng, at(m(x0), y0), at(m(x1), y1), 34 * k, 14 * k)
            for x, y in pins:
                q = hanging(shop, rng, rng.uniform(34, 52) * k, 12 * k)
                X, Y = at(m(x), y)
                c.lay(q, X, Y + len(q) / 2, 0, False, .5, 3 * k)
                knot(c, shop, rng, X, Y, 34 * k, 7)
            # a bouquet in each silver vase
            X, Y = at(m(180), 497)
            for _ in range(16):
                c.lay(fit(shop.leaves[rng.integers(5)], width=rng.uniform(28, 44) * k), X + rng.uniform(-88, 88) * k, Y + rng.uniform(-78, 62) * k, rng.uniform(0, 360), f, .4, 5 * k)
            c.lay(fit(shop.bouquets[0], width=206 * k), X, Y, -14 if f else 10, f, .5, 7 * k)
            for dx, dy, i in ((-52, 44, 1), (38, -58, 0), (62, 34, 3), (-30, -34, 2)):
                c.lay(fit(shop.pink[i], width=rng.uniform(46, 56) * k), X + dx * k * (-1 if f else 1), Y + dy * k, rng.uniform(-40, 40), f, .55, 5 * k)
        c.drape(rope(shop, rng, length(line), 46 * k, 'tuberose', 118 * k), line, .55, 5 * k)
        for x, l, w in ((360, 210, 17), (383, 84, 17), (405, 66, 17), (427, 92, 17), (449, 250, 18), (470, 176, 17), (1311, 176, 17), (1288, 90, 17), (1266, 62, 17), (1244, 80, 17), (1222, 232, 18), (1201, 200, 17)):
            q = hanging(shop, rng, l * k, w * k)
            X, Y = at(x, 372)
            c.lay(q, X, Y + len(q) / 2, rng.uniform(-.6, .6), False, .5, 3 * k)
        knot(c, shop, rng, *at(408, 366), 82 * k, 11)
        knot(c, shop, rng, *at(446, 384), 70 * k, 9)
        knot(c, shop, rng, *at(1264, 368), 78 * k, 11)
        knot(c, shop, rng, *at(1226, 380), 74 * k, 9)
    arch('arch-wide', k, .82, .15, .40, (22, 12, 372), flowers, [(x, y, s, d) for x0, y, s, d in ((.242, .52, .85, .06), (.25, .38, .52, .07), (.107, .72, .7, .09), (.107, .5, .46, .08), (.36, .25, .72, .09), (.13, .17, .55, .1)) for x in (x0, 1 - x0)] + [(.5, .14, .7, .1)], 11)


def ceiling():
    """Strings of flowers that hang from the ceiling between two arches: short in the middle, where the names are, longer at the sides."""
    for name, w, h, rise, step, size, seed in (('hang-tall', 634, 1000, 190, 38, 21, 3), ('hang-wide', 752, 760, 170, 34, 15, 5)):
        k, shop, rng = 1.2, Shop(SRC), np.random.default_rng(seed)
        c = Canvas(round(h * k), round(w * k))
        xs = np.arange(step * .7, w - step * .4, step)
        for i in rng.permutation(len(xs)):
            x = xs[i] + rng.uniform(-6, 6)
            u = abs(x / w * 2 - 1)
            low = h - rise * (1 - np.clip((u - .3) / .6, 0, 1) ** 1.5) - rng.uniform(0, 46)
            s = size * rng.uniform(.9, 1.15) * (1.25 if i % 4 == 1 else 1)
            tail = s * 2.7
            q = hanging(shop, rng, (low - tail + 30) * k, s * k, 'tuberose' if i % 4 == 1 else 'jasmine')
            c.lay(q, x * k, low * k - len(q) / 2, rng.uniform(-.4, .4), False, .45, 4 * k)
        a = lit(c.a, [(x, y * h / w, s, .3) for x, y, s in ((.05, .95, .75), (.95, .95, .75), (.5, .8, .5), (.2, .6, .35), (.8, .6, .35))], .2)
        save(a, name, 62, 60)


def rest():
    shop, rng = Shop(SRC), np.random.default_rng(2)
    wall = grade(load('wall')[..., :3], 1.08, (1.1, 1.04, .94), .9)
    c = Canvas(*wall.shape[:2])
    pins = [(x, 1184) for x in range(24 - 134, 1400, 134)]
    for p, q in zip(pins, pins[1:]):
        swag(c, shop, rng, p, q, 30, 19)
    for x, y in pins:
        knot(c, shop, rng, x, y - 4, 54, 8)
    wall = dress(np.dstack([wall, np.ones(wall.shape[:2], 'float32')]), lit(c.a, [((91 + 134 * i) / 1254, .925, .8, .06) for i in range(9)], .5))
    save(wall[..., :3], 'wall', 88)
    # The doors stand open beside the first candles, so they are lit from below.
    door = grade(load('door')[..., :3], 1.3, (1.1, .98, .82), .8)
    y = np.linspace(0, 1, len(door), dtype='float32')
    save(moonlit(door * np.interp(y, [0, .45, 1], [.34, .66, 1.05]).astype('float32')[:, None, None], below=.2), 'door', 80)
    floor = grade(load('floor')[..., :3], .4, (.78, .93, 1.36), .3)
    floor[-5:] *= .55  # the joint between two rows of slabs
    save(floor, 'floor', 78)
    # The garland around the 9: jasmine buds sewn over a string of tuberose, a small bloom at six places, a tassel below.
    rng, r, c = np.random.default_rng(4), 349, Canvas(900, 900)
    at = lambda t, out=0: (448 + (r + out) * np.cos(t), 409 + (r + out) * np.sin(t))
    c.lay(fit(shop.tassels[0], height=112), 448, 409 + r + 66, 0, False, 0)
    c.drape(rope(shop, rng, 2 * np.pi * r, 60, 'tuberose'), np.stack(at(np.linspace(.5 * np.pi, 2.5 * np.pi, 400)), 1), 0)
    for k in range(96):
        t = np.pi / 2 + 2 * np.pi * (k + rng.uniform(-.2, .2)) / 96
        p = fit(shop.jasmine[rng.integers(4)], width=round(rng.uniform(46, 54)))
        o = rng.integers(0, len(p) - 44)
        p = p[o:o + 44].copy()
        v, u = np.mgrid[-1:1:44j, -1:1:p.shape[1] * 1j]
        p[..., 3] *= 1 - ease(np.hypot(u * .92, v), .72, 1)
        c.lay(p, *at(t, rng.uniform(-5, 5)), rng.uniform(-16, 16) - np.degrees(t), rng.random() < .5, .3, 3)
    for i in range(6):
        t = np.pi / 2 + np.pi * i / 3
        for s in (-1, 1):
            c.lay(fit(shop.leaves[(i + (s > 0)) % 5], width=30), *at(t + s * .085, s * 10), 90 + s * 80 - np.degrees(t), s > 0, .4, 3)
        c.lay(fit(shop.white[i % 2], width=36), *at(t + .075, -6), rng.uniform(-60, 60), False, .45, 4)
        c.lay(fit(shop.pink[(1, 2, 0)[i % 3]], width=52), *at(t), rng.uniform(-40, 40), i % 2 == 0, .5, 5)
    save(np.dstack([(c.a[..., :3] * (1.1, 1.06, .98)).clip(0, 1), c.a[..., 3]]), 'garland', 86)


def lights():
    im = Image.open(SRC / 'lantern.png').convert('RGBA')
    im = im.crop(im.getchannel('A').point(lambda v: 255 * (v > 12)).getbbox())
    a = fit(np.asarray(im).astype('float32') / 255, height=900)
    save(grade(a, 1.25, (1.06, .97, .84), 1.1), 'lantern', 84)
    # Candles, standing in a bed of flowers
    shop, rng = Shop(SRC), np.random.default_rng(4)
    a = np.pad(grade(load('candles'), .98, (1.05, .97, .86), 1.05), ((0, 70), (110, 110), (0, 0)))
    c = Canvas(*a.shape[:2])
    for x, y, w, t, f in ((320, 1075, 440, 24, False), (1150, 1075, 440, -28, True)):
        c.lay(fit(shop.bouquets[0], width=w), x, y, t, f, .5, 14)
    for x, y, w in ((560, 1176, 320), (900, 1180, 330), (170, 1190, 250), (1304, 1190, 250), (735, 1196, 260)):
        knot(c, shop, rng, x, y, w, 13, .7)
    r = a.shape[0] / a.shape[1]
    a = dress(a, lit(c.a, [(.3, .72 * r, .75, .2), (.7, .74 * r, .75, .2), (.5, .8 * r, .5, .2)], .24), .5, 16)
    ys, xs = np.where(a[..., 3] > .05)
    a = fit(a[ys.min():ys.max() + 1, xs.min():xs.max() + 1], height=760)
    save(np.concatenate([a, reflect(a, .3, .5)]), 'candles', 82)


if __name__ == '__main__':
    with ProcessPoolExecutor(4) as pool:
        for job in [pool.submit(f) for f in (tall, wide, ceiling, rest, lights)]:
            job.result()
