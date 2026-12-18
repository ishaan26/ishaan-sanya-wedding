# Shared parts for the storyboard pictures of the six functions (boards.py, boards2.py), in the ivory palace direction
import ivory
from ivory import *
import layers
from things import instruments
K_ = float(os.environ.get('K', .7)); WHITE = ['#FFF6E8', '#FFFFFF', '#FFE9DC', '#F4EEE4', '#FFFFFF', '#FFE8CF']
SUNUP = [(0, '#F8E6D2'), (.42, '#FBEBDB'), (.62, '#F6EADC'), (.82, '#E6EAE6'), (1, '#CFDDE0')]
BOX = [(-900, -900), (1980, -900), (1980, 2800), (-900, 2800)]
circle = lambda r, n=80, cx=540, cy=960: [(cx + cos(i / n * 2 * pi) * r, cy + sin(i / n * 2 * pi) * r) for i in range(n + 1)]


def done(name, world='#EAF0F4', wstr=.5, exp=.05, cards=WHITE, p=2.2):
    layers.R0 = (0, 0, 1080, 1920); on('x'); studio(cards, 3, p); setup(SM, world, wstr); bpy.context.scene.view_settings.exposure = exp; shoot(OUT, dict(layers={}), name, 's', 26.4, K_, solid=True)
def start(**m):
    begin()
    for n, a in m.items(): mat(n, *a)
    s = stone(); on('s'); return s
def sky_(cols): sky(cols, 95, 1).scale = (2.2, 1, 2)
def portal(kind, m, w=440, sp=620, y=-2.4, n=4, trim=True, steps=.3):
    A = lambda d: arch(kind, 540 - w - d, 540 + w + d, sp - (d if kind == 'mandap' else 0), 2500)
    for j in range(n): filled(BOX, [A((n - 1 - j) * 15)], y + j * steps, .17, .04, m)
    if trim: tube([P(a, b, y - .2) for a, b in A(n * 15 + 14)], .04, gold()); bd = add(sphere(.055, gold(), 10), (0, 99, 0)); [copy(bd, P(*q, y - .2)) for q in resample(A(n * 15 + 30), 20)]
    return A
def toparch(A): q = A(0); return lambda x: min((p for p in q if abs(p[0] - x) < 16 or abs(p[0] - x) == min(abs(r[0] - x) for r in q)), key=lambda p: p[1])[1]
def drape_flowers(A, d, fl, lf, mo, w=62, y=-3, a=0, b=1, dense=1.4):
    o = A(d)[1:-1]; n = len(o); cloud(o[int(n * a):max(int(n * b), int(n * a) + 3)], fl, lf, mo, lambda t: 12 + w * sin(pi * min(1, max(0, t))) ** 1.1, dense, y)
def face(m, y=1.2): filled(BOX, [], y, .1, 0, m)
def disc(c, r, m, y=0, h=.12): lathe('disc', [(0, h), (r * .97, h), (r, h * .5), (r, -.1)], m, 120, loc=c + V((0, y, 0)), rot=(pi / 2, 0, 0))
def floorz(z, m): plane(z, m, -25, 94, 130)
def soft(power=3800, col='#FFF3E2', fill=800): area((-10, -15, 13), (0, 0, 0), power, col, 4); area((12, -13, -2), (0, 0, 0), fill, '#FFF0EA', 8)


# ---------- numbers drawn as one pen line, to be laid in flowers or sweets
def arcp(cx, cy, rx, ry, a0, a1, n=40): return [(cx + cos(math.radians(a0 + (a1 - a0) * i / n)) * rx, cy + sin(math.radians(a0 + (a1 - a0) * i / n)) * ry) for i in range(n + 1)]
STROKES = {'3': [arcp(.46, .255, .34, .25, 205, 448) + arcp(.46, .735, .4, .26, 272, 515)], '4': [[(.64, 0), (.02, .68), (1, .68)], [(.7, .3), (.7, 1)]], '5': [[(.9, .02), (.22, .02), (.14, .45)] + arcp(.46, .68, .44, .31, 220, 500)], '8': [arcp(.5, .25, .33, .24, 90, 450) + arcp(.5, .745, .42, .255, 270, 630)]}
def numeral(ch, cx, cy, h, step): # evenly spaced points, in design px
    return [p for s in STROKES[ch] for p in resample([(cx + (x - .5) * h * .66, cy + (y - .5) * h) for x, y in s], step)]


# ---------- things
def chandelier(x, py, y, s=1, power=260):
    g = gold(); c = P(x, py, y); cr = mat('crystal', '#FFFDF8', .06, coat=1, trans=.55); bl = mat('bulb', '#FFE2B0', 1, emit=5); b = add(sphere(.05, cr, 8), (0, 99, 0)); q = add(sphere(.09, cr, 8, (.7, .7, 1.7)), (0, 99, 0)); u = add(sphere(.075, bl, 8, (.8, .8, 1.7)), (0, 99, 0)); wx = mat('wax', '#FFF6E6', .5)
    tube([c, c + V((0, 0, 14))], .03 * s, g); lathe('stem', [(0, -.5), (.16, -.35), (.06, -.1), (.2, .2), (.07, .6), (.16, 1), (.05, 1.5), (.22, 1.9), (.05, 2.2)], g, 24, loc=c, s=s)
    for R, z, n in ((1.7, 0, 18), (1.05, .95, 12)):
        tube([c + V((cos(i / 60 * 2 * pi) * R, sin(i / 60 * 2 * pi) * R, z)) * s for i in range(60)], .05 * s, g, True)
        for i in range(n):
            a = i / n * 2 * pi; e = V((cos(a) * R, sin(a) * R, z)); copy(u, c + (e + V((0, 0, .34))) * s, s=s); tube([c + e * s, c + (e + V((0, 0, .24))) * s], .035 * s, wx); copy(q, c + (e - V((0, 0, .26))) * s, s=s)
            for j in range(13): t = j / 12; copy(b, c + V((cos(a) * R * (1 - t * .9), sin(a) * R * (1 - t * .9), z + (2.1 - z) * t - .5 * sin(pi * t))) * s, s=s)
            for j in range(1, 8): w = a + j / 8 * 2 * pi / n; copy(b, c + V((cos(w) * R, sin(w) * R, z - .28 * sin(pi * j / 8) - .05)) * s, s=s * .9)
    for i in range(9): copy(b, c + V((0, 0, -.55 - i * .09)) * s, s=s * (1.5 - i * .09))
    light(c + V((0, -.3, .3)), power * s, '#FFD9A0', .6 * s)
def pot(x, y, z, s, m=None): lathe('pot', [(0, 0), (.4, 0), (.45, .06), (.85, .5), (.95, .85), (.8, 1.25), (.42, 1.5), (.4, 1.65), (.6, 1.82), (.58, 1.88), (.36, 1.7)], m or brass(), 64, loc=(x, y, z), s=s)
def bunch(c, r, fl, lf, n=90, s=.6, mix=(0, 0, 1, 1, 2, 3)):
    for i in range(n): a, b = rnd.uniform(0, 2 * pi), rnd.uniform(-.1, pi / 2); v = V((cos(a) * cos(b), sin(a) * cos(b), sin(b))); copy(fl[rnd.choice(mix)], V(c) + v * r * rnd.uniform(.82, 1), v.to_track_quat('Z', 'Y').to_euler(), s * rnd.uniform(.8, 1.2))
    for i in range(n // 3): a, b = rnd.uniform(0, 2 * pi), rnd.uniform(-.2, .9); v = V((cos(a) * cos(b), sin(a) * cos(b), sin(b))); copy(lf, V(c) + v * r * .85, v.to_track_quat('Y', 'Z').to_euler(), rnd.uniform(.5, .9))
def swag_flowers(f, lf, mo, py, y, w=44, n=3, dip=110):
    for i in range(n): a, b = -60 + i * 1200 / n, -60 + (i + 1) * 1200 / n; cloud([(a + (b - a) * t / 30, py + dip * 4 * t / 30 * (1 - t / 30)) for t in range(31)], f, lf, mo, lambda t: w, 1.3, y)
    [hang(P(-60 + i * 1200 / n, py + 10, y), 4 if i % 2 else 3, mo, f[i % 2], .5) for i in range(n + 1)]
def leafmat(): return mat('banana', '#6E9455', .42, coat=.25, sss=.1, vary=.16)
def banana(m, l, w):
    """a banana leaf: long, a raised middle rib, fine ribs running to the edge"""
    n, r, v, f = 70, 24, [], []
    for i in range(n + 1):
        t = i / n; W = w * max(0, sin(pi * min(1, t * .96 + .04) ** .75)) ** .55
        for j in range(r + 1): s = j / r * 2 - 1; v.append((s * W, t * l, -.16 * w * abs(s) ** 1.4 + .012 * w * sin(i * 2.6 + abs(s) * 5) + .1 * (1 - abs(s)) ** 14 - .05 * l * t * t))
    for i in range(n):
        for j in range(r): a = i * (r + 1) + j; f.append((a, a + 1, a + r + 2, a + r + 1))
    return add(mesh('ban', v, f, m), (0, 99, 0))
def plant(x, y, z, s=1, flip=1):
    lathe('stalk', [(.3, 0), (.26, 1.5), (.2, 3.6), (.1, 4.6)], mat('stalk', '#A8B681', .6, bump=.1), 24, loc=(x, y, z), s=s); L = banana(leafmat(), 4.4, .75)
    for a, up in ((-1.1, 3.6), (-.62, 4.0), (-.2, 4.3), (.28, 4.3), (.7, 4.0), (1.15, 3.5)): copy(L, (x, y - .05 + abs(a) * .1, z + up * s), (pi / 2 - .22, a * flip + .05, 0), s * rnd.uniform(.85, 1.05))
def urli(c, f, s=1, n=420):
    """a wide brass bowl of floating flowers"""
    c = V(c); lathe('urli', [(0, 0), (1.3, 0), (1.5, .12), (2.7, .7), (3.1, 1.15), (3.35, 1.22), (3.3, 1.3), (3.0, 1.2), (2.6, .85), (0, .8)], brass(), 96, loc=c, s=s)
    for i in range(n): a, r = rnd.uniform(0, 2 * pi), 2.9 * rnd.random() ** .5; copy(f[rnd.choice((0, 0, 1, 2, 3))], c + V((cos(a) * r, sin(a) * r, 1.15 + (1 - (r / 3) ** 2) + rnd.uniform(-.05, .05))) * s, (rnd.uniform(-.3, .6), rnd.uniform(-.3, .3), i), rnd.uniform(.62, .9) * s)
def clear_near(): # keeps the palace and trees, empties the courtyard
    for o in list(bpy.context.scene.collection.objects):
        if o.name.startswith(('urn', 'pool')) or (0 < o.location.y < 14 and abs(o.location.x) < 5.8): bpy.data.objects.remove(o)


# ---------- a front door at home
def door(x, w, sp, y, m, kind):
    """a pair of carved wooden leaves filling an arch"""
    filled(arch(kind, x - w, x + w, sp, 2300), [], y + .5, .1, .02, m); g = gold(); fw = flowerlet(g, 8, .42); tube([P(x, sp - w * .9, y + .34), P(x, 2100, y + .34)], .05, g)
    for s in (-1, 1):
        for a, b in ((sp + 20, sp + 190), (sp + 230, sp + 420), (sp + 460, sp + 640)): c = x + s * w * .5; q = w * .36; tube([P(*p, y + .36) for p in ((c - q, a), (c + q, a), (c + q, b), (c - q, b))], .035, g, True); copy(fw, P(c, (a + b) / 2, y + .36), s=min(1.5, q / 48))
        copy(sphere(.13, g, 16), P(x + s * 26, sp + 210, y + .25))
def home_(name, wall, dcol, f, extra, kind='haveli'):
    m = M['ivory']; lf, mo = green(), mogra(); W, sp = 235, 1060; filled(BOX, [arch(kind, 540 - W, 540 + W, sp, 2500)], .6, .3, .04, wall); door(540, W + 4, sp, 1, mat('wood', dcol, .5, coat=.3, bump=.25, bscale=5), kind)
    A = lambda d: arch(kind, 540 - W - d, 540 + W + d, sp, 2500); top = sp - W - 190; filled([(540 - W - 120, top), (540 + W + 120, top), (540 + W + 120, 2500), (540 - W - 120, 2500)], [A(12)], .1, .2, .05, m); tube([P(a, b, -.14) for a, b in A(34)], .04, gold()); tube([P(a, top, -.05) for a in (540 - W - 150, 540 + W + 150)], .16, m); fw = flowerlet(m, 8, .42); [copy(fw, P(540 + s * 262, top + 95, -.14), s=1.6) for s in (-1, 1)]
    floorz(-7.2, mat('tile', '#DCCBB6', .55, bump=.1, bscale=3)); [block(-a, a, -1.2 - i * .7, .2, -7.4 + (2 - i) * .22 - .3, -7.2 + (2 - i) * .22, m, bev=.03) for i, a in enumerate((3.4, 3.9, 4.4))]
    o = A(60)[1:-1]; cloud(o[:int(len(o) * .72)], f, lf, mo, lambda t: 14 + 52 * sin(pi * t), 1.6, -.5); extra(f, lf, mo); sun(); done(name)


def run(ns):
    import traceback
    for w in ns['ALL'] if PART == 'all' else PART.split(','):
        if w not in ns['ALL']: continue
        try: ns[w]()
        except Exception: print('FAIL', w, traceback.format_exc()[-700:], flush=True)
