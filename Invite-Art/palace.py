import os
# The carved ivory palace (home page and Wedding), and their mark, I & S.
# python palace.py <out> <hall,logo,look> [samples]
from ivory import *
import ivory
from things import block


def fine_stone(glow=0):
    """smooth, warm stone; gold only at the tips"""
    mat('pstone', '#F2EADC', .5, bump=.03, bscale=2, sss=.04); mat('pshade', '#E4D6C0', .6); mat('pback', '#E2C9A6', .7, emit=glow); mat('pgold', '#D9A765', .3, 1); mat('pjali', '#EFE4D2', .55)


def palace2(Y=34, s=1.0, base=None, glow=0, wide=1400):
    """front of the palace, drawn in design px: a is across from the middle, b is up from the ground, o is forward (minus) or back"""
    fine_stone(glow); st, sh, bk, gd, ja = (M[n] for n in ('pstone', 'pshade', 'pback', 'pgold', 'pjali')); base = base or 960 + 720 / kit.k(Y); u = s * kit.k(Y) / 100
    Q = lambda a, b: (540 + a * s, base - b * s); at = lambda a, b, o=0: P(*Q(a, b), Y + o); box = lambda a0, b0, a1, b1: [Q(a0, b0), Q(a1, b0), Q(a1, b1), Q(a0, b1)]
    def cusp(a, w, b0, top): # a cusped arch standing on b0 with its tip at about top
        sp = top - w * 1.32; return [(x, y) for x, y in arch('palace', 540 + (a - w) * s, 540 + (a + w) * s, base - sp * s, base - b0 * s)]
    slab = lambda a0, b0, a1, b1, o, d, m=st, bev=.02: filled(box(a0, b0, a1, b1), [], Y + o, d, bev, m)
    line = lambda a0, a1, b, o, r, m=st: tube([at(a0, b, o), at(a1, b, o)], r * u, m)
    ring_ = lambda p, o, r, m=st: tube([P(x, y, Y + o) for x, y in p], r * u, m)
    bead = add(sphere(1, st, 14), (0, 99, 0)); gbead = add(sphere(1, gd, 16), (0, 99, 0)); fw = flowerlet(st, 8, .42); sg = sprig(st)
    ka = relief([[(-.42, 0), (-.46, .34), (-.3, .62), (-.12, .78), (0, 1.02), (.12, .78), (.3, .62), (.46, .34), (.42, 0)]], st, .1, .05); tooth = add(mesh('tt', [(x, y, z) for z in (0, 1) for x, y in ((-.5, -1 - z * .0), (.5, -1), (.5, 1), (-.5, 1))], [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], st, False), (0, 99, 0))
    def cornice(a0, a1, b, o): # mouldings, a row of brackets, a sloping eave, then leaf-shaped battlements
        for d, r in ((0, 2.6), (7, 1.6)): line(a0, a1, b + d, o - .05 - d * .01, r)
        n = max(3, int((a1 - a0) / 15)); [copy(tooth, at(a0 + (i + .5) * (a1 - a0) / n, b + 10, o - .12), s=(5 * u, .22, 9 * u)) for i in range(n)]
        e = [(-.55, 20), (-.62, 23), (-.08, 33), (.3, 33)]; v = [at(a, b + q, o + d) for a in (a0 - 7, a1 + 7) for d, q in e]; add(mesh('eave', v, [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (0, 4, 7, 3), (0, 3, 2, 1), (4, 5, 6, 7)], st, False)); line(a0 - 7, a1 + 7, b + 21, o - .58, 1.6)
        slab(a0, b + 32, a1, b + 40, o + .1, .12); m = max(3, int((a1 - a0) / 17)); [copy(ka, at(a0 + (i + .5) * (a1 - a0) / m, b + 40, o + .05), s=15.5 * u) for i in range(m)]
    def dome(a, b, r, o=2, ribs=24):
        c = at(a, b, o); q = r * u; lathe('pdome', [(1.02, -.16), (1.02, -.1), (.95, -.07), (.95, 0), (1.0, .02), (1.0, .06), (.93, .09), (1.0, .3), (1.04, .52), (1.0, .78), (.86, 1.05), (.64, 1.27), (.4, 1.43), (.22, 1.53), (.15, 1.6)], st, 16 * ribs, .022, ribs, c, q)
        pl = relief([drop(0, 0, pi / 2, .34, .085)], st, .012, .012); [copy(pl, c + V((cos(t) * .985, sin(t) * .985, .06)) * q, (0, 0, t + pi / 2), q) for t in [i / ribs * 2 * pi for i in range(ribs)]]; [copy(bead, c + V((cos(t) * .99, sin(t) * .99, -.035)) * q, s=.028 * q) for t in [i / 56 * 2 * pi for i in range(56)]]
        for i in range(14): t = i / 14 * 2 * pi; copy(pl, c + V((cos(t) * .2, sin(t) * .2, 1.56)) * q, (pi * .72, 0, t + pi / 2), q * .8) # an upturned lotus under the tip
        lathe('tip', [(.17, 1.56), (.19, 1.6), (.07, 1.66), (.06, 1.7), (.125, 1.78), (.06, 1.86), (.04, 1.9), (.085, 1.96), (.035, 2.02), (.02, 2.1), (.012, 2.34), (0, 2.38)], gd, 40, loc=c, s=q)
    def chhatri(a, b, w, o=1.5, n=8):
        c = at(a, b, o); q = w * u; h = 1.55; lathe('cb', [(1.12, 0), (1.12, .07), (1.04, .1), (1.04, .16)], st, 64, loc=c, s=q); F = lambda i: V((cos((i + .5) / n * 2 * pi), sin((i + .5) / n * 2 * pi), 0))
        for i in range(n):
            p, p2 = F(i), F(i + 1); lathe('cc', [(.1, .14), (.1, .2), (.065, .26), (.06, .34), (.052, h - .28), (.075, h - .22), (.06, h - .18), (.1, h - .06), (.1, h)], st, 20, loc=c + p * q * .93, s=q)
            A = [(x - 540, 960 - y) for x, y in arch('palace', 540 - 100, 540 + 100, 960, 960)]; W = (p2 - p).length * .93 / 2 - .05; d = (p2 - p).normalized(); mid = (p + p2) / 2 * .93; top = h - .5; V_, F_ = [], [] # the little arch between two columns
            for x, y in A: k_ = mid + d * (x / 100 * W); V_ += [c + (k_ + V((0, 0, top + y / 100 * W * .95))) * q, c + (k_ + V((0, 0, h))) * q]
            F_ = [(2 * j, 2 * j + 2, 2 * j + 3, 2 * j + 1) for j in range(len(A) - 1)]; add(mesh('ca', V_, F_, st, False))
            for z in (.34, .2): tube([c + (p * .93 + V((0, 0, z))) * q, c + (p2 * .93 + V((0, 0, z))) * q], .022 * q, st)
            for j in range(1, 5): e = p.lerp(p2, j / 5) * .93; tube([c + (e + V((0, 0, .2))) * q, c + (e + V((0, 0, .34))) * q], .013 * q, st)
        lathe('ce', [(.95, h - .02), (1.0, h + .02), (1.42, h - .04), (1.46, h - .02), (1.44, h + .03), (1.05, h + .16), (1.0, h + .2)], st, 96, loc=c, s=q); tube([c + V((cos(i / 80 * 2 * pi) * 1.44, sin(i / 80 * 2 * pi) * 1.44, h - .03)) * q for i in range(80)], .022 * q, st, True); dome(a, b + (h + .3) * w, w * .9, o, 20)
    def columns(a, b0, b1, o, r=5): lathe('pc', [(1.5, 0), (1.5, .05 * 60), (1.15, 4.2), (1.3, 5.6), (.95, 7.5), (.86, (b1 - b0) / r * .55), (.8, (b1 - b0) / r - 5), (1.15, (b1 - b0) / r - 4), (.95, (b1 - b0) / r - 3.2), (1.5, (b1 - b0) / r - 1), (1.6, (b1 - b0) / r)], st, 40, loc=at(a, b0, o), s=r * u)
    def lattice(a0, b0, a1, b1, o, p=11): # a carved stone screen: a woven diagonal grid
        n = int((a1 - a0 + b1 - b0) / p) + 1; cl = []
        for i in range(n):
            for d in (1, -1):
                x0, y0 = (a0 + i * p, b0) if i * p <= a1 - a0 else (a1, b0 + i * p - (a1 - a0)); L = min(x0 - a0, b1 - y0)
                if L > 1: q0, q1 = (x0, y0), (x0 - L, y0 + L); cl.append([q0, q1] if d > 0 else [(a0 + a1 - q0[0], q0[1]), (a0 + a1 - q1[0], q1[1])])
        for q0, q1 in cl: tube([at(*q0, o), at(*q1, o)], 1.15 * u, ja)
    def wall(a0, b0, a1, b1, o, holes, steps=3, dep=.9, step=5): # each opening steps inward, then a deep warm room behind it
        for j in range(steps): filled(box(a0, b0, a1, b1), [cusp(a, w + (steps - 1 - j) * step, h0, t + (steps - 1 - j) * step * 1.3) for a, w, h0, t in holes], Y + o + j * .22, .11, .02, st)
        slab(a0, b0, a1, b1, o + dep + steps * .22, .05, bk)
        for a, w, h0, t in holes: ring_(cusp(a, w + steps * step + 1, h0, t + steps * step * 1.3), o - .16, 1.3)

    # the long arcade
    pit, W1 = 112, wide; xs = [s_ * (206 + i * pit) for s_ in (-1, 1) for i in range(int((wide - 206) / pit))]; H = [(a, 37, 30, 196) for a in xs]
    for s_ in (-1, 1): part = [h for h in H if h[0] * s_ > 0]; wall(*(sorted((s_ * 140, s_ * wide))[i // 2] if i % 2 == 0 else (0, 238)[i // 2] for i in range(4)), 0, part, dep=1.5)
    for a in xs:
        [copy(fw, at(a + e * 41, 208, -.16), s=15 * u) for e in (-1, 1)]; [line(a - 33, a + 33, b, .5, 1.5) for b in (33, 58)]; [tube([at(a - 30 + j * 7.5, 33, .5), at(a - 30 + j * 7.5, 58, .5)], 1.1 * u, st) for j in range(9)]
    for a in [s_ * (206 - pit / 2 + i * pit) for s_ in (-1, 1) for i in range(len(xs) // 2 + 1)]: columns(a, 14, 214, -.28, 4.6)
    for b, o, d in ((0, -.6, .5), (9, -.4, .4)): slab(-wide, b, wide, b + 9, o, d)
    [cornice(*sorted((s_ * 134, s_ * wide)), 222, -.12) for s_ in (-1, 1)]
    # the upper floor, set back, with stone screens in its windows
    up = [(s_ * a, 30, 292, 396) for s_ in (-1, 1) for a in (196, 280, 364)]
    for s_ in (-1, 1): wall(*(sorted((s_ * 120, s_ * 420))[i // 2] if i % 2 == 0 else (250, 428)[i // 2] for i in range(4)), 3, [h for h in up if h[0] * s_ > 0], dep=.9, step=4); cornice(*sorted((s_ * 126, s_ * 426)), 414, 2.85)
    for a, w, b0, t in up: lattice(a - w, b0, a + w, t - 2, 3.75); line(a - w - 12, a + w + 12, b0 - 4, 2.7, 3); [copy(sg, at(a + e * 41, 356, 2.82), s=17 * u) for e in (-1, 1)]
    for a in [s_ * q for s_ in (-1, 1) for q in (154, 238, 322, 412)]: columns(a, 276, 408, 2.7, 3.8)
    # the great doorway in the middle: a tall cusped arch, a smaller door and a screen inside it
    o = -1.5; big = [(0, 84, 20, 392)]
    for j in range(5): filled(box(-140, 0, 140, 474), [cusp(0, 84 + (4 - j) * 6, 18, 392 + (4 - j) * 8)], Y + o + j * .3, .15, .025, st)
    for a in (-1, 1): slab(a * 140 - 9, 0, a * 140 + 9, 474, o - .1, .3); slab(a * 118 - .8, 24, a * 118 + .8, 452, o - .17, .02)
    line(-118, 118, 452, o - .17, .9); R_ = cusp(0, 118 - 4, 18, 440); ring_(cusp(0, 84 + 30, 18, 392 + 40), o - .2, 2.0); ring_(cusp(0, 84 + 35, 18, 392 + 46), o - .18, .9, gd); [copy(bead, P(x, y, Y + o - .2), s=1.7 * u) for x, y in resample(cusp(0, 84 + 25, 18, 392 + 33), 8 * s)]
    for e in (-1, 1): copy(fw, at(e * 92, 424, o - .19), s=44 * u); [copy(sg, at(e * 92 + cos(t) * 27, 424 + sin(t) * 27, o - .18), (0, pi / 2 - t, 0), 15 * u) for t in [i / 8 * 2 * pi for i in range(8)]]
    wall(-112, 0, 112, 400, o + 2.2, [(0, 44, 22, 206), (0, 40, 244, 330)], dep=1.0, step=5); lattice(-40, 244, 40, 328, o + 3.3, 10); line(-104, 104, 226, o + 2, 3); [copy(fw, at(e * 72, 188, o + 2.04), s=26 * u) for e in (-1, 1)]; [copy(sg, at(i * 24, 350, o + 2.04), s=18 * u) for i in (-3, -2, 2, 3)]
    for i in range(3): slab(-120 + i * 14, i * 6, 120 - i * 14, i * 6 + 6, o - .9 + i * .25, .5)
    cornice(-146, 146, 470, o - .1)
    for e in (-1, 1): lathe('tur', [(1.25, 0), (1.25, 1.2), (1, 1.6), (1, 5), (1.2, 5.4), (1.35, 5.9), (1.35, 6.2)], st, 48, loc=at(e * 146, 500, o + .3), s=10 * u); dome(e * 146, 568, 13, o + .3, 16)
    # roof: the great dome on its drum, pavilions on both sides
    lathe('drum', [(1.1, 0), (1.1, .12), (1.0, .16), (1.0, .5), (1.06, .54), (1.06, .6)], st, 128, loc=at(0, 500, 4), s=94 * u); [copy(fw, at(0, 500, 4) + V((cos(t) * .99, sin(t) * .99, .33)) * 94 * u, (0, 0, t + pi / 2), 22 * u) for t in [i / 20 * 2 * pi for i in range(20)]]; dome(0, 572, 99, 4, 32)
    for e in (-1, 1): chhatri(e * 366, 462, 42, 5); chhatri(e * 232, 462, 26, 5); [chhatri(e * a, 268, w, 1.2) for a, w in ((520, 48), (760, 38), (960, 54), (1200, 40)) if a < wide - 40]


def mark():
    """the I & S monogram from logo.py in solid gold"""
    import json; begin(); stone(); g = mat('foil', '#DDA355', .24, 1); on('s'); k = 6.6 / 122; G = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'logo/monogram.json')))
    add(relief([[(x * k, y * k) for x, y in r] for r in G], g, .05, .026), P(540, 940)); on('x'); area((-9, -15, 12), (0, 0, 0), 1700, '#FFF3E2', 5); area((12, -12, -2), (0, 0, 0), 700, '#FFFFFF', 8); area((5, -24, 9), (0, 0, 0), 1500, '#FFF0D2', 9); finish('logo', (150, 550, 780, 780), 1.6, clear=True, wstr=.5)


def amp():
    """the & of logo_amp.py in solid gold: their mark since December 2026"""
    import json; begin(); stone(); g = mat('foil', '#D2A05A', .26, 1); on('s'); G = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'logo/amp.json'))); X = [x for r in G for x, _ in r]; Y = [y for r in G for _, y in r]; k = 6.8 / (max(X) - min(X)); cx, cy = (max(X) + min(X)) / 2, (max(Y) + min(Y)) / 2
    add(relief([[((x - cx) * k, (y - cy) * k) for x, y in r] for r in G], g, .06, .034), P(540, 940)); on('x'); area((-9, -15, 12), (0, 0, 0), 1900, '#FFF3E2', 5); area((12, -12, -2), (0, 0, 0), 800, '#FFFFFF', 8); area((5, -24, 9), (0, 0, 0), 1700, '#FFF0D2', 9); finish('logo_amp', (150, 550, 780, 780), 1.6, clear=True, wstr=.5)


def home_hall():
    """the opening view of the home page: the same garden and arches as before, round the new palace"""
    import wedding_site; old_ = wedding_site.palace; wedding_site.palace = lambda Y, *a: palace2(Y, HS)
    ivory.hall(); wedding_site.palace = old_
HS = .86
def look(): # the palace alone, close
    begin(); on('s'); stone(); sky([(0, '#F8E6D2'), (.42, '#FCEFE2'), (.6, '#F8EEE4'), (.8, '#E6ECEC'), (1, '#CFDDE2')], 95, 1.0).scale = (2.2, 1, 2); palace2(34, 1); plane(-7.2, mat('marble', '#E6DED1', .35, coat=.2), -25, 94, 130); on('x'); sun(); area((-14, -16, 8), (0, 0, 0), 900, '#FFF1DF', 6); finish('look', (40, 420, 1000, 1000), 1.2)


if __name__ == '__main__':
    for w in PART.split(','): dict(hall=home_hall, logo=mark, amp=amp, look=look)[w]()
