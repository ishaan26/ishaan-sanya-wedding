# Real flowers for the wedding hall: cut out of photographs, strung into garlands, hung on the marble and lit by its lamps.
# Every petal is a photograph. Nothing here is drawn. The photographs are listed in wedding-art.md; hall.py uses this file.
import cv2
import numpy as np
from PIL import Image

NIGHT = np.array([5, 9, 26], 'float32') / 255
WARM, COOL = np.array([1.18, .94, .68], 'float32'), np.array([.62, .74, 1.04], 'float32')


def ease(x, a, b):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def blur(a, r):
    return cv2.GaussianBlur(a, (0, 0), r)


def grey(t):
    return (t @ np.array([.3, .59, .11], 'float32'))[..., None]


class Shop:
    """The cut flowers: jasmine and tuberose strings, rings of roses, and two bouquets."""

    def __init__(self, src):
        read = lambda n: np.asarray(Image.open(src / f'photo-{n}.png').convert('RGB')).astype('float32') / 255
        mogra, tube, bridal, pink, ivory, white = map(read, ('mogra', 'tuberose', 'bouquets', 'pink', 'ivory', 'white'))
        # (y, left edge, right edge) down each string in its photograph
        self.jasmine = [self.string(mogra, p, .5, .34, .52, (1, .96, 1.04), .85) for p in (
            [(505, 146, 224), (650, 138, 224), (800, 135, 224), (1035, 135, 226)],
            [(585, 542, 628), (700, 537, 620), (850, 528, 615), (1040, 516, 612)],
            [(545, 712, 803), (700, 706, 803), (850, 704, 803), (1050, 704, 806)],
            [(350, 1006, 1110), (500, 1014, 1118), (700, 1030, 1140), (900, 1040, 1150)])]
        self.tuberose = [self.string(tube, p, .42, .46, .64, (1.05, .98, .93), .55) for p in (
            [(720, 474, 660), (950, 486, 668), (1085, 492, 672)],
            [(575, 668, 850), (750, 670, 858), (950, 678, 866), (1110, 686, 866)],
            [(1300, 505, 688), (1500, 505, 684), (1690, 524, 690)],
            [(1310, 700, 862), (1500, 696, 862), (1690, 694, 856)])]
        self.rings = [self.ring(tube, *b) for b in ((465, 340, 650, 455), (655, 350, 840, 460), (110, 1062, 372, 1200), (490, 1092, 682, 1206), (694, 1120, 862, 1210), (845, 400, 975, 476))]
        self.tassels = [self.pale(mogra, *b) for b in ((290, 1190, 420, 1486),)]
        self.bouquets = [self.bouquet(bridal, *b) for b in (
            ([(300, 230), (370, 190), (450, 170), (560, 190), (610, 260), (640, 340), (620, 420), (690, 480), (640, 540), (560, 600), (470, 600), (390, 600), (330, 540), (270, 480), (240, 400), (260, 310)],
             [(205, 390), (215, 320), (265, 240), (285, 150), (340, 155), (400, 190), (420, 130), (470, 110), (520, 120), (580, 80), (610, 150), (605, 200), (640, 250), (655, 330), (640, 400), (700, 450), (770, 500), (760, 555), (650, 575), (655, 635), (570, 625), (540, 636), (440, 640), (330, 640), (320, 600), (270, 560), (230, 470)]),
            ([(730, 150), (790, 100), (880, 90), (930, 130), (960, 200), (950, 320), (930, 380), (860, 420), (760, 430), (700, 380), (670, 300), (690, 210)],
             [(640, 195), (690, 170), (715, 125), (765, 85), (780, 40), (860, 55), (905, 60), (945, 95), (985, 160), (980, 215), (965, 260), (1000, 330), (960, 400), (890, 440), (810, 480), (740, 470), (655, 455), (640, 330), (610, 280)]))]

        # Single blooms and leaves: (left, top, right, bottom) in the photograph
        self.pink = [self.bloom(pink, b, (1.03, 1.0, .95), .82) for b in ((568, 362, 1145, 768), (329, 692, 682, 1121), (465, 1128, 1069, 1770), (1042, 589, 1402, 868), (86, 1169, 329, 1598))]
        self.ivory = [self.bloom(ivory, b, (1.12, 1.0, .9), .5) for b in ((24, 199, 300, 560), (222, 184, 625, 552), (585, 250, 939, 612), (292, 100, 601, 250), (536, 0, 695, 121))]
        self.white = [self.bloom(white, b, (1.08, 1.0, .9), .8) for b in ((385, 441, 1170, 1062), (440, 1050, 1223, 1765))]
        self.leaves = [self.bloom(white, b, (.95, .92, .72), .9, True) for b in ((1097, 1078, 1462, 1336), (1128, 513, 1283, 799), (7, 298, 222, 465), (241, 219, 425, 417), (1247, 1514, 1535, 1825))]

    @staticmethod
    def bloom(im, box, tint, sat, leaf=False):
        x0, y0, x1, y1 = box
        m0 = 24
        X0, Y0 = max(0, x0 - m0), max(0, y0 - m0)
        t = im[Y0:y1 + m0, X0:x1 + m0]
        k = min(1, 420 / max(t.shape[:2]))
        t = cv2.resize(t, None, fx=k, fy=k, interpolation=cv2.INTER_AREA)
        h, w = t.shape[:2]
        c, ax = ((x0 + x1) / 2 - X0) * k, (x1 - x0) / 2 * k
        d, ay = ((y0 + y1) / 2 - Y0) * k, (y1 - y0) / 2 * k
        Y, X = np.mgrid[0:h, 0:w]
        e = ((X - c) / ax) ** 2 + ((Y - d) / ay) ** 2
        green = t[..., 1] - np.maximum(t[..., 0], t[..., 2])
        petal = (green > .03) & (t[..., 1] > .22) if leaf else (green < .02) & (t.max(2) > .5)
        m = np.where(e > 1.25, cv2.GC_BGD, np.where(petal, cv2.GC_PR_FGD, cv2.GC_PR_BGD)).astype('uint8')
        m[(e < .3) & petal] = cv2.GC_FGD
        cv2.grabCut((t * 255).astype('uint8')[..., ::-1].copy(), m, None, np.zeros((1, 65)), np.zeros((1, 65)), 5, cv2.GC_INIT_WITH_MASK)
        f = cv2.morphologyEx(((m == 1) | (m == 3)).astype('uint8'), cv2.MORPH_OPEN, np.ones((3, 3), 'uint8'))
        n, lab, st, _ = cv2.connectedComponentsWithStats(f)
        f = (lab == 1 + st[1:, 4].argmax()).astype('uint8')
        cs = cv2.findContours(f, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0]
        f = cv2.drawContours(np.zeros_like(f), cs, -1, 1, -1)
        a = ease(blur(f.astype('float32'), 1), .42, .85)
        ys, xs = np.where(a > .3)
        return np.dstack([((grey(t) + (t - grey(t)) * sat) * tint).clip(0, 1), a]).astype('float32')[ys.min():ys.max() + 1, xs.min():xs.max() + 1]

    @staticmethod
    def string(im, pts, core, lo, hi, tint=(1, 1, 1), sat=1, pad=1.2):
        """Follows one string down its photograph, straightens it, and takes its ragged edge from the photograph's own light."""
        p = np.array(pts, 'float32')
        y = np.arange(int(p[0, 0]), int(p[-1, 0]))
        l, r = np.interp(y, p[:, 0], p[:, 1]), np.interp(y, p[:, 0], p[:, 2])
        w = int((r - l).mean() * pad)
        u = np.linspace(-pad, pad, w)[None]
        x = ((l + r) / 2)[:, None] + u * ((r - l) / 2)[:, None]
        t = cv2.remap(im, x.astype('float32'), np.repeat(y[:, None], w, 1).astype('float32'), cv2.INTER_CUBIC).clip(0, 1)
        v = blur(t.max(2), .7)
        on = ((np.abs(u) < core) & (v > lo * .55) | (v > hi)).astype('uint8')
        lab = cv2.connectedComponentsWithStats(cv2.morphologyEx(on, cv2.MORPH_CLOSE, np.ones((5, 5), 'uint8')))[1]
        keep = blur((lab == np.bincount(lab[:, w // 2]).argmax()).astype('float32'), .8)
        far = .14 * ease(np.abs(u), .75, 1)  # out here a dimmer string behind it can show
        a = np.where(np.abs(u) < core * .7, 1, keep * ease(v, lo + far, hi + far)) * (1 - ease(np.abs(u), pad - .08, pad))
        t = grey(t) + (t - grey(t)) * sat
        return np.dstack([t * tint, np.maximum(a, keep * (np.abs(u) < core))]).astype('float32')

    @staticmethod
    def ring(im, x0, y0, x1, y1):
        """A band of roses. They were red in the photograph; the same petals are tinted dusty pink."""
        t = im[y0:y1, x0:x1]
        red = t[..., 0] - np.maximum(t[..., 1], t[..., 2])
        m = ((red > .13) & (t[..., 1] < t[..., 0] * .52)).astype('uint8')
        m = cv2.morphologyEx(cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), 'uint8')), cv2.MORPH_CLOSE, np.ones((13, 13), 'uint8'))
        n, lab, st, _ = cv2.connectedComponentsWithStats(m)
        g = t @ np.array([.45, .35, .2], 'float32')
        m = (lab == 1 + st[1:, 4].argmax()) & (blur(g, 6) > np.percentile(g[lab == 1 + st[1:, 4].argmax()], 22))
        m = cv2.morphologyEx(m.astype('uint8'), cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (31, 31)))
        a = ease(blur(cv2.dilate(m, np.ones((3, 3), 'uint8')).astype('float32'), 1.5), .4, .85)
        lo, hi = np.percentile(g[a > .5], (2, 98))
        g = np.clip((g - lo) / (hi - lo), 0, 1) ** .85
        stops = np.array([[.3, .13, .16], [.7, .42, .47], [.88, .64, .68], [.96, .8, .82], [1, .92, .92]], 'float32')
        ys, xs = np.where(a > .3)
        return np.dstack([*(np.interp(g, [0, .3, .6, .85, 1], stops[:, i]) for i in range(3)), a]).astype('float32')[ys.min():ys.max() + 1, xs.min():xs.max() + 1]

    @staticmethod
    def pale(im, x0, y0, x1, y1):
        t = im[y0:y1, x0:x1]
        m = ((t.min(2) > .56) & (t.max(2) - t.min(2) < .24)).astype('uint8')
        n, lab, st, _ = cv2.connectedComponentsWithStats(cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((5, 5), 'uint8')))
        a = ease(blur((lab == 1 + st[1:, 4].argmax()).astype('float32'), .9), .3, .8)
        ys, xs = np.where(a > .3)
        return np.dstack([t * (1, .97, .9), a]).astype('float32')[ys.min():ys.max() + 1, xs.min():xs.max() + 1]

    @staticmethod
    def bouquet(im, inside, outside):
        bgr = (im * 255).astype('uint8')[..., ::-1].copy()
        m = np.full(im.shape[:2], cv2.GC_BGD, 'uint8')
        cv2.fillPoly(m, [np.array(outside)], cv2.GC_PR_FGD)
        cv2.fillPoly(m, [np.array(inside)], cv2.GC_FGD)
        cv2.grabCut(bgr, m, None, np.zeros((1, 65)), np.zeros((1, 65)), 6, cv2.GC_INIT_WITH_MASK)
        n, lab, st, _ = cv2.connectedComponentsWithStats(((m == 1) | (m == 3)).astype('uint8'))
        a = ease(blur((lab == 1 + st[1:, 4].argmax()).astype('float32'), 1.1), .4, .85)
        t = im.copy()  # lilac turns to blush, so only one family of colour is left
        lilac = ease(t[..., 2] - t[..., 1], .04, .16) * ease(t[..., 2] - t[..., 0] * .88, 0, .08)
        t = t * (1 - lilac[..., None]) + lilac[..., None] * np.dstack([t.max(2) * 1.0, t[..., 1] * .98, t[..., 1] * .98])
        (x0, y0), (x1, y1) = np.array(outside).min(0), np.array(outside).max(0)
        return np.dstack([t, a]).astype('float32')[y0:y1, x0:x1]


def over(low, high):
    a = high[..., 3:]
    b = low[..., 3:] * (1 - a)
    out = a + b
    return np.dstack([(high[..., :3] * a + low[..., :3] * b) / np.maximum(out, 1e-4), out]).astype('float32')


def fit(im, width=None, height=None):
    k = width / im.shape[1] if width else height / im.shape[0]
    size = (max(1, round(im.shape[1] * k)), max(1, round(im.shape[0] * k)))
    pre = np.dstack([im[..., :3] * im[..., 3:], im[..., 3]])
    pre = cv2.resize(pre, size, interpolation=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC).clip(0, 1)
    return np.dstack([pre[..., :3] / np.maximum(pre[..., 3:], 1e-3), pre[..., 3]]).clip(0, 1).astype('float32')


class Canvas:
    """A clear sheet the size of the picture. Each thing laid on it throws a soft shadow on what is already there."""

    def __init__(self, h, w):
        self.a = np.zeros((h, w, 4), 'float32')

    def lay(self, im, x, y, turn=0, flip=False, shade=.5, reach=6):
        """Centre of im at (x, y)."""
        if flip:
            im = im[:, ::-1]
        h, w = im.shape[:2]
        H, W = self.a.shape[:2]
        m = int(np.hypot(h, w) / 2 + reach * 3 + 2)
        x0, y0, x1, y1 = max(0, int(x) - m), max(0, int(y) - m), min(W, int(x) + m), min(H, int(y) + m)
        if x1 <= x0 or y1 <= y0:
            return
        R = cv2.getRotationMatrix2D((w / 2, h / 2), turn, 1)
        R[:, 2] += (x - x0 - w / 2, y - y0 - h / 2)
        pre = cv2.warpAffine(np.dstack([im[..., :3] * im[..., 3:], im[..., 3]]), R, (x1 - x0, y1 - y0), flags=cv2.INTER_CUBIC).clip(0, 1)
        part = Canvas(0, 0)
        part.a = self.a[y0:y1, x0:x1].copy()
        part.put(np.dstack([pre[..., :3] / np.maximum(pre[..., 3:], 1e-3), pre[..., 3]]).clip(0, 1), shade, reach)
        self.a[y0:y1, x0:x1] = part.a

    def put(self, layer, shade=.5, reach=6):
        s = blur(np.roll(layer[..., 3], round(reach * .7), 0), reach) * shade
        self.a[..., :3] *= (1 - s)[..., None]
        self.a = over(self.a, layer.astype('float32'))

    def drape(self, strip, path, shade=.5, reach=6):
        """Bends a straight strip along a path of (x, y) points."""
        H, W = self.a.shape[:2]
        p = np.array(path, 'float32')
        d = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]
        s = np.arange(0, d[-1], .5)
        q = np.stack([np.interp(s, d, p[:, i]) for i in (0, 1)], 1)
        q = np.stack([blur(np.pad(q[:, i:i + 1], ((40, 40), (0, 0)), 'reflect', reflect_type='odd').astype('float32'), 9)[40:-40, 0] for i in (0, 1)], 1)
        tan = np.gradient(q, axis=0)
        tan /= np.maximum(np.hypot(*tan.T), 1e-6)[:, None]
        half = strip.shape[1] / 2
        seed = np.ones((H, W), 'uint8')
        xi, yi = q[:, 0].round().astype(int), q[:, 1].round().astype(int)
        ok = (xi >= 0) & (xi < W) & (yi >= 0) & (yi < H)
        seed[yi[ok], xi[ok]] = 0
        dist, lab = cv2.distanceTransformWithLabels(seed, cv2.DIST_L2, 5, labelType=cv2.DIST_LABEL_PIXEL)
        where = np.zeros(lab.max() + 1, 'int32')
        where[lab[yi[ok], xi[ok]]] = np.flatnonzero(ok)
        i = where[lab]
        Y, X = np.mgrid[0:H, 0:W].astype('float32')
        dx, dy = X - q[i, 0], Y - q[i, 1]
        along = dx * tan[i, 0] + dy * tan[i, 1]
        side = -dx * tan[i, 1] + dy * tan[i, 0]
        pre = np.dstack([strip[..., :3] * strip[..., 3:], strip[..., 3]])
        sy = i * .5 + along
        t = cv2.remap(pre, (half - side).astype('float32'), sy.astype('float32'), cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT)
        t[(np.abs(side) > half) | (dist > half * 1.2)] = 0
        self.put(np.dstack([t[..., :3] / np.maximum(t[..., 3:], 1e-3), t[..., 3]]).clip(0, 1), shade, reach)


def rope(shop, rng, length, width, kind='jasmine', every=0, first=None, end=False):
    """One long string, sewn from pieces of the photographed ones. A ring of roses covers each place where two pieces meet."""
    pieces, y = [], 0
    pool = getattr(shop, kind)
    out = np.zeros((max(4, round(length)), round(width * 1.7), 4), 'float32')
    W = out.shape[1]
    joins, last = [], -1
    while y < length:
        k = rng.choice([i for i in range(len(pool)) if i != last])
        last = k
        p = fit(pool[k][:, ::rng.choice([-1, 1])], width=round(width * 1.16))
        cut = min(len(p), round(every)) if every else round(len(p) * rng.uniform(.8, 1))
        o = rng.integers(0, len(p) - cut + 1)
        p = p[o:o + cut].copy()
        f = min(8, cut // 4)
        if y:
            p[:f, :, 3] *= np.linspace(0, 1, f)[:, None]
        y0 = max(0, y - f)
        n = min(len(p), out.shape[0] - y0)
        x = (W - p.shape[1]) // 2
        out[y0:y0 + n, x:x + p.shape[1]] = over(out[y0:y0 + n, x:x + p.shape[1]], p[:n])
        y = y0 + len(p)
        joins.append(y)
    c = Canvas(*out.shape[:2])
    c.a = out
    for j in ([first] if first else []) + [j for j in joins if every]:
        if j < length - width * .5:
            r = fit(shop.rings[rng.integers(len(shop.rings))], width=round(width * rng.uniform(1.2, 1.36)))
            c.lay(r, W / 2, j, rng.uniform(-5, 5), rng.random() < .5, .55, width * .07)
    return c.a


def hanging(shop, rng, length, width, kind='jasmine', every=0):
    """A string that ends the way a real one does: a ring of roses, then a small tassel."""
    s = rope(shop, rng, length, width, kind, every)
    t = fit(shop.tassels[0], height=round(width * rng.uniform(2.2, 2.7)))
    reach = min(len(p) / p.shape[1] for p in getattr(shop, kind)) * width * 1.05
    every = every or (length / np.ceil(length / reach) if length > reach else 0)  # no join without a ring over it
    c = Canvas(round(length + width * 2.7), max(s.shape[1], t.shape[1]))
    c.lay(t, c.a.shape[1] / 2, length + width * 1.35, 0, rng.random() < .5, 0)
    o = (c.a.shape[1] - s.shape[1]) // 2
    pad = np.zeros_like(c.a)
    pad[:len(s), o:o + s.shape[1]] = s
    c.put(pad, 0)
    c.lay(fit(shop.rings[rng.integers(len(shop.rings))], width=round(width * 1.4)), c.a.shape[1] / 2, length, rng.uniform(-5, 5), rng.random() < .5, .5, width * .07)
    return c.a


def knot(c, shop, rng, x, y, size, n=9, tall=1.0):
    """The small tight bunch of roses that hides where strings are tied: a few leaves, then blooms of nearly one size."""
    for i in range(n):
        t, d = 2 * np.pi * (i + rng.random()) / n, size * rng.uniform(.3, .47)
        c.lay(fit(shop.leaves[rng.integers(5)], width=size * rng.uniform(.22, .38)), x + np.cos(t) * d, y + np.sin(t) * d * tall, rng.uniform(0, 360), rng.random() < .5, .5, size * .04)
    picks = [('pink', i) for i in (1, 2, 0, 4, 1, 2, 3)] + [('white', i) for i in (0, 1, 0, 1)]
    order = rng.permutation(len(picks))
    for i in range(n):
        kind, k = picks[order[i % len(picks)]]
        t, d = i * 2.4 + rng.uniform(-.3, .3), np.sqrt((n - i - .6) / n) * size * .4
        c.lay(fit(getattr(shop, kind)[k], width=size * rng.uniform(.3, .4) * (.72 if k == 4 and kind == 'pink' else 1)), x + np.cos(t) * d, y + np.sin(t) * d * tall, rng.uniform(-60, 60), rng.random() < .5, .6, size * .05)


def swag(c, shop, rng, a, b, sag, width):
    """A string pinned at a and b, hanging between them by its own weight."""
    u = np.linspace(-1, 1, 60)
    q = np.stack([np.interp(u, (-1, 1), (a[0], b[0])), np.interp(u, (-1, 1), (a[1], b[1])) + sag * (1 - (np.cosh(1.3 * u) - 1) / (np.cosh(1.3) - 1))], 1)
    c.drape(rope(shop, rng, np.hypot(*np.diff(q, axis=0).T).sum(), width), q, .5, width * .25)


def lit(a, lamps, base=.3):
    """Night: lamps (x, y, strength, reach), in shares of the width, warm the petals around them; the rest is dim and blue."""
    h, w = a.shape[:2]
    y, x = np.mgrid[0:h, 0:w].astype('float32') / w
    glow = sum(s * np.exp(-((x - lx) ** 2 + (y - ly) ** 2) / (2 * r * r)) for lx, ly, s, r in lamps)[..., None]
    rgb = a[..., :3] ** 1.45 * (base * COOL + glow * WARM)
    rgb = np.where(rgb < .74, rgb, .74 + .25 * np.tanh((rgb - .74) / .25))
    return np.dstack([rgb, a[..., 3]]).astype('float32')


def dress(wall, flowers, shade=.62, reach=9):
    """Lays the lit flowers on the marble, with their shadow on it."""
    s = blur(np.roll(flowers[..., 3], round(reach * .9), 0), reach) * shade
    low = wall.copy()
    low[..., :3] *= (1 - s)[..., None]
    return over(low, flowers)


def outline(wall, out, soften, floor):
    """The line that runs along the arch at a distance, left foot to right foot, with its cusps smoothed."""
    hole = (wall[..., 3] < .5).astype('uint8')
    d = cv2.distanceTransform(1 - hole, cv2.DIST_L2, 5) - cv2.distanceTransform(hole, cv2.DIST_L2, 5)
    m = (blur(d.astype('float32'), soften) < out).astype('uint8')
    m[round(floor):] = 0
    c = max(cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0], key=len)[:, 0].astype('float32')
    c = c[c[:, 1] < floor - 2]
    c = np.roll(c, -int(np.hypot(*np.diff(c, axis=0, append=c[:1]).T).argmax()) - 1, 0)
    return c if c[0, 0] < c[-1, 0] else c[::-1]
