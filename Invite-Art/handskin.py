# The painted skin of the two hands: palm lines, finger creases, warmth at the joints, and her mehndi. Drawn flat over the model as it lies in its file, back and palm apart,
# so every mark follows the fingers when they bend. Positions are metres on the model: z along the hand (fingers negative), y across it (thumb positive).
import numpy as np
from math import pi, sin, cos, hypot, atan2
from PIL import Image, ImageDraw, ImageFilter
N, Q = 4096, 2 # drawn at 4096, kept at 2048
FG = ('index', 'middle', 'ring', 'pinky')
px = N / .25; at = lambda z, y: ((z + .135) * px, (.125 - y) * px)
hx = lambda h: tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))


def smooth(P, n=24): # a curve through the points
    P = [np.array(p, float) for p in P]; P = [2 * P[0] - P[1], *P, 2 * P[-1] - P[-2]]; o = []
    for a, b, c, d in zip(P, P[1:], P[2:], P[3:]):
        for i in range(n): t = i / n; o.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return o + [P[-2]]


def pen(d, P, w, fill=255, taper=True): # a line that starts and ends thin
    P = smooth(P) if len(P) < 12 else P; n = len(P)
    for i in range(n):
        r = w * px / 2000 * ((sin(pi * (i + .5) / n) ** .5 * .8 + .2) if taper else 1); x, y = at(*P[i]); d.ellipse([x - r, y - r, x + r, y + r], fill=fill)
        if i: d.line([at(*P[i - 1]), (x, y)], fill=fill, width=max(1, round(2 * r)))


def finger(J, f): return [np.array([J[f'{f}-finger-{p}'][2], J[f'{f}-finger-{p}'][1]]) for p in ('phalanx-proximal', 'phalanx-intermediate', 'phalanx-distal', 'tip')]
WID = dict(index=.0088, middle=.009, ring=.0084, pinky=.0074)
def across(c, ax, w, bow, n=3): s = np.array([-ax[1], ax[0]]); return [c + s * w * t + ax * bow * (1 - t * t) for t in np.linspace(-1, 1, 2 * n + 1)]


def layers(J):
    """grey masks: lines and warmth, for the back and for the palm"""
    new = lambda: Image.new('L', (N, N), 0); bl, pl, bw, pw = new(), new(), new(), new(); B, P, BW, PW = map(ImageDraw.Draw, (bl, pl, bw, pw)); blob = lambda d, c, r, v=255: d.ellipse([at(*c)[0] - r * px, at(*c)[1] - r * px, at(*c)[0] + r * px, at(*c)[1] + r * px], fill=v)
    for f in FG: # young hands: one faint fold at a joint, three soft lines in the palm, nothing else
        a, b, c, e = finger(J, f); w = WID[f]; u, v = (b - a) / np.linalg.norm(b - a), (c - b) / np.linalg.norm(c - b); r = a + (b - a) * .47
        pen(B, across(b, u, w * .42, .0005), .5, 120); blob(BW, a, .0085, 110); blob(BW, b, .0075, 130); blob(BW, e, .0085, 210)
        pen(P, across(r, u, w * .62, .0008), .6, 120); pen(P, across(b, u, w * .58, -.0006), .6, 120); blob(PW, e + v * .002, .0095, 235); blob(PW, (a + r) / 2, .009, 130)
    c = np.array([J['thumb-tip'][2], J['thumb-tip'][1]]); [blob(D, c, .0105, 210) for D in (BW, PW)]
    pen(P, [(-.010, -.050), (-.017, -.034), (-.023, -.017), (-.031, -.003)], .8, 150); pen(P, [(-.014, .031), (-.010, .018), (-.003, .003), (.004, -.012)], .75, 130); pen(P, [(-.014, .031), (-.006, .020), (.007, .010), (.021, .006)], .8, 165)
    blob(PW, (.014, .026), .019, 150); blob(PW, (.016, -.042), .017, 110)
    return {'bl': bl, 'pl': pl, 'bw': bw.filter(ImageFilter.GaussianBlur(.0042 * px)), 'pw': pw.filter(ImageFilter.GaussianBlur(.005 * px))}


def mehndi(J):
    im = Image.new('L', (N, N), 0); d = ImageDraw.Draw(im); W = lambda mm: max(1, round(mm * px / 1000))
    def dot(c, r, v=255): x, y = at(*c); r = r * px / 1000; d.ellipse([x - r, y - r, x + r, y + r], fill=v)
    def ring(c, r, w): x, y = at(*c); r = r * px / 1000; d.ellipse([x - r, y - r, x + r, y + r], outline=255, width=W(w))
    pol = lambda c, r, a: (c[0] + r * cos(a) / 1000, c[1] + r * sin(a) / 1000)
    def leaf(c, a, l, w, fill=0, line=.4, vein=False): # a pointed petal growing from c
        def q(s, k): x, y = s * l, k * w * sin(pi * s ** .75) ** .9; return (c[0] + (x * cos(a) - y * sin(a)) / 1000, c[1] + (x * sin(a) + y * cos(a)) / 1000)
        P = [at(*q(i / 18, 1)) for i in range(19)] + [at(*q(i / 18, -1)) for i in range(18, -1, -1)]; fill and d.polygon(P, fill=fill); d.line(P, fill=255, width=W(line), joint='curve'); vein and d.line([at(*q(.12, 0)), at(*q(.7, 0))], fill=255, width=W(line * .8))
    def flower(c, r, k=8, off=0): [leaf(pol(c, r * .28, i / k * 2 * pi + off), i / k * 2 * pi + off, r * .75, r * .24, 0, .38) for i in range(k)]; dot(c, r * .24)
    def lace(zc, y0, y1, r, flip, w=.42): # scallops with a dot in each
        n = round((y1 - y0) * 1000 / (2 * r))
        for i in range(n): y = y0 + (i + .5) * 2 * r / 1000; x, Y = at(zc, y); R = r * px / 1000; d.arc([x - R, Y - R, x + R, Y + R], 90 if flip else 270, 270 if flip else 90, fill=255, width=W(w)); dot((zc + (-1 if flip else 1) * r * .42 / 1000, y), r * .24); dot((zc + (-1 if flip else 1) * r * 1.55 / 1000, y), r * .2)
    band = lambda z, w: d.line([at(z, -.1), at(z, .1)], fill=255, width=W(w))
    # the wheel on the back of the hand
    c = (.0035, -.0125); dot0, ring0, leaf0, pol0, G = dot, ring, leaf, pol, 1.3; dot, ring, pol = (lambda c, r: dot0(c, r * G)), (lambda c, r, w: ring0(c, r * G, w * 1.1)), (lambda c, r, a: pol0(c, r * G, a)); leaf = lambda c, a, l, w, *q: leaf0(c, a, l * G, w * G, *q); dot(c, 1.5); ring(c, 2.5, .4); [leaf(pol(c, 2.7, i / 12 * 2 * pi), i / 12 * 2 * pi, 4.2, 1.0, 255 if i % 2 else 0, .38) for i in range(12)]; ring(c, 7.3, .5); [dot(pol(c, 8.35, i / 36 * 2 * pi), .34) for i in range(36)]; ring(c, 9.4, .7)
    [leaf(pol(c, 9.6, (i + .5) / 16 * 2 * pi), (i + .5) / 16 * 2 * pi, 4.6, 1.5, 0, .45) for i in range(16)]; [leaf(pol(c, 10.1, (i + .5) / 16 * 2 * pi), (i + .5) / 16 * 2 * pi, 2.7, .62, 255, .2) for i in range(16)]; [dot(pol(c, 12.4, i / 16 * 2 * pi), .42) for i in range(16)]; [dot(pol(c, 15.2, (i + .5) / 16 * 2 * pi), .42) for i in range(16)]; [dot(pol(c, 14.2, i / 16 * 2 * pi), .28) for i in range(16)]
    dot, ring, leaf, pol = dot0, ring0, leaf0, pol0
    # a trailing vine from the wheel to the thumb side, and one to the outer edge
    for P, sg in (([(-.013, .011), (-.008, .020), (.002, .027), (.013, .030), (.022, .026)], 1), ([(.020, -.033), (.022, -.041), (.017, -.048), (.007, -.050)], -1)):
        C = smooth(P, 10); pen(d, C, .5, 255)
        for i in range(4, len(C) - 2, 5): a = atan2(*(C[i + 1] - C[i])[::-1]); leaf(C[i], a + .9, 3.4, .85, 255, .25); leaf(C[i], a - .9, 3.4, .85, 0, .38)
        e = C[-1]; flower(e, 3.0, 7)
    # every finger: buds over the long bone, a worked panel between the joints, a dipped tip
    for f in FG:
        a, b, g, t = finger(J, f); w = WID[f] * 1.6; u, v = (b - a) / np.linalg.norm(b - a), (g - b) / np.linalg.norm(g - b); L1, L2 = np.linalg.norm(b - a), np.linalg.norm(g - b); cross = lambda o, ax, k, q, lw: pen(d, across(o, ax, w * q, k), lw, 255, False); s1, s2 = np.array([-u[1], u[0]]), np.array([-v[1], v[0]]); au, av = atan2(u[1], u[0]), atan2(v[1], v[0])
        p = a + u * .0015; buds = f != 'pinky'; buds and flower(p, 3.3, 8); buds and (dot(p - u * .0052, .5), dot(p - u * .0072, .34))
        for i in range(3 if buds else 0): q = a + u * (.0075 + i * .0042); leaf(q, au + .62, 3.5, .8, 255, .2); leaf(q, au - .62, 3.5, .8, 255, .2); leaf(q + u * .0012, au, 2.6, .6, 0, .36)
        z0, z1 = .56 * L1, L1 - .0048; cross(a + u * z0, u, .0012, 1, .6); cross(a + u * (z0 + .0016), u, .0012, 1, .32)
        n = max(2, round((z1 - z0 - .003) * 1000 / 3.1)); zs = np.linspace(z0 + .0026, z1 - .0012, n + 1) # lattice
        for i in range(n):
            for k in range(-4, 4): y0, y1 = k * .0031, (k + 1) * .0031; m = (zs[i] + zs[i + 1]) / 2; d.line([at(*(a + u * zs[i] + s1 * (y0 + y1) / 2)), at(*(a + u * m + s1 * y0)), at(*(a + u * zs[i + 1] + s1 * (y0 + y1) / 2))], fill=255, width=W(.34)); d.line([at(*(a + u * zs[i] + s1 * (y0 + y1) / 2)), at(*(a + u * m + s1 * y1)), at(*(a + u * zs[i + 1] + s1 * (y0 + y1) / 2))], fill=255, width=W(.34)); dot(a + u * m + s1 * (y0 + y1) / 2, .36)
        cross(a + u * z1, u, .0012, 1, .32); cross(a + u * (z1 + .0016), u, .0012, 1, .6)
        cross(b + v * .0052, v, .0012, 1, .55); flower(b + v * (L2 * .5 + .0014), min(3.3, L2 * 1000 * .16), 8); cross(b + v * (L2 - .0036), v, .0012, 1, .55); cross(b + v * (L2 - .0018), v, .0012, 1, .32)
        for s in (-1, 1): dot(b + v * (L2 * .5 + .0014) + s2 * s * .0046, .4)
        e0 = g + v * .0008; d.polygon([at(*(e0 + s2 * w + v * 0)), at(*(e0 + v * .0016)), at(*(e0 - s2 * w)), at(*(e0 - s2 * w + v * .03)), at(*(e0 + s2 * w + v * .03))], fill=255) # dipped
    # the wrist: lace, bands, lace
    lace(.0290, -.064, .064, 1.9, True); band(.0292, .5); band(.0310, .9); [dot((.0331, y / 1000), .5) for y in np.arange(-60, 60, 1.9)]; band(.0352, .9)
    for i, y in enumerate(np.arange(-60, 60, 5.2)): leaf((.0372, y / 1000), .0, 4.2, 1.25, 255 if i % 2 else 0, .42); dot((.0392, (y + 2.6) / 1000), .45)
    band(.0428, .9); band(.0446, .4); lace(.0450, -.064, .064, 1.9, False); return im


def paint(J, who, out):
    """writes <out>_b.png (back) and <out>_p.png (palm)"""
    L = layers(J); a = lambda i: np.asarray(i.resize((N // Q, N // Q), Image.LANCZOS), np.float32)[..., None] / 255
    T = dict(his=dict(b='#DDA67F', p='#E9BC9B', wb='#D28D6B', wp='#E0A085', lb='#B0734F', lp='#C48664', k=(.5, .5, .5, .6)), her=dict(b='#F5D3BA', p='#F8DCC8', wb='#E9A38C', wp='#EFA898', lb='#D9A086', lp='#DBA38A', k=(.5, 0, .42, .4)))[who]; c = {q: np.array(hx(v), np.float32) for q, v in T.items() if q != 'k'}; mx = lambda x, y, m: x * (1 - m) + y * m
    b = mx(mx(c['b'], c['wb'], a(L['bw']) * T['k'][0]), c['lb'], a(L['bl']) * T['k'][1]); p = mx(mx(c['p'], c['wp'], a(L['pw']) * T['k'][2]), c['lp'], a(L['pl']) * T['k'][3])
    z = np.clip((np.arange(N // Q) / (N // Q) * .25 - .135 - .022) / .032, 0, 1); z = (z * z * (3 - 2 * z))[None, :, None]; p = mx(p, c['b'], z * .95) # the palm takes on the colour of the arm toward the wrist
    if who == 'her': m = a(mehndi(J)); b = mx(b, np.array(hx('#943A22'), np.float32), m * .93)
    for q, v in (('b', b), ('p', p)): Image.fromarray(np.clip(v + .5, 0, 255).astype(np.uint8)).save(f'{out}_{q}.png')


# ---------- the shape of each hand: the file holds one, with a long palm. thick: how full each finger is. ball: the base of the thumb. long: how far fingers and thumb are drawn out
ZK, PALM = -.030, .86 # the palm is shortened behind the knuckles
def finer(H, F, thick, ball, long, tlong, PALM=PALM):
    V, W, J, names = H['V'], H['W'], H['J'], H['N']; out = V.copy()
    for f, parts in F.items():
        for i, p in enumerate(parts[:-1]):
            n = f'{f}-{p}'
            if p == 'metacarpal' and f != 'thumb': continue
            s = ball if p == 'metacarpal' else thick[f.split('-')[0]]; A, B = J[n], J[f'{f}-{parts[i + 1]}']; ax = (B - A) / np.linalg.norm(B - A); r = V - A; r = r - (r @ ax)[:, None] * ax; out += W[:, [names.index(n)]] * r * (s - 1)
    for f, parts in F.items():
        q = parts[1:-1] if f == 'thumb' else [p for p in parts if p not in ('metacarpal', 'tip')]; k = tlong if f == 'thumb' else long; A, B = J[f'{f}-{q[0]}'], J[f'{f}-tip']; L = np.linalg.norm(B - A); ax = (B - A) / L; w = W[:, [names.index(f'{f}-{p}') for p in q]].sum(1, keepdims=True); s = ((out - A) @ ax)[:, None]; out = out + w * s * (k - 1) * ax
        J = {**J, **{n: J[n] + ((J[n] - A) @ ax) * (k - 1) * ax for n in [f'{f}-{p}' for p in (*q[1:], 'tip')]}}
    k = np.clip((V[:, 2] - .040) / .030, 0, 1); k = (k * k * (3 - 2 * k))[:, None]; c = np.array([.0385, -.0103, 0]); r = (out - c) * [1, 1, 0]; out = out - r * .34 * k # the open end of the hand tucks inside the wrist
    sq = lambda v: np.concatenate([v[..., :2], np.where(v[..., 2:] > ZK, ZK + (v[..., 2:] - ZK) * PALM, v[..., 2:])], -1)
    t = W[:, [names.index(n) for n in names if n.startswith('thumb')]].sum(1, keepdims=True); A = J['thumb-metacarpal']; shift = sq(A) - A; out = sq(out) * (1 - t) + (out + shift) * t; J = {n: (v + shift if n.startswith('thumb') else sq(v)) for n, v in J.items()} # the thumb keeps its own length and moves with the palm
    return {**{q: v for q, v in H.items() if q != 'bvh'}, 'V': out, 'J': J, 'V0': V}
