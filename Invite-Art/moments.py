# python moments.py <out folder> <world or all> [scale] [samples] : the moment the date appears, made from each function's own object
import sys, os
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
from worlds import *
import kit


def wall(m): return filled(RECT, [], 1.2, .1, 0, m)


def up(o, px, py, y=0, s=1, rot=(0, 0, 0), m=None): # a flat-lying thing turned to face us
    return copy(o, P(px, py, y), (pi / 2 + rot[0], rot[1], rot[2]), s, m)


def lines(L, ink, y=-.5):
    for t, py, s, f in L: o = words(t, py, s, ink, old() if f == 'u' else ink, y, .05 if f == 'u' else .012, font=kit.FONT[f]); o.visible_shadow = False


def vyah():
    """looking straight down at the cloth: the laddoos you shaped have become the date"""
    wall(mat('terr', '#B5432A', .85, bump=.4, bscale=3)); n = 70; v, f = [], []
    for j in range(n + 1):
        for i in range(n + 1): p = P(70 + i / n * 940, 130 + j / n * 1660, .6); p.y += .09 * sin(p.x * 1.7 + p.z * .6) + .07 * sin(p.z * 1.9 - p.x * .5); p.x += .06 * sin(p.z * 2.3); v.append(p)
    for j in range(n):
        for i in range(n): a = j * (n + 1) + i; f.append((a, a + n + 1, a + n + 2, a + 1))
    o = add(mesh('cloth', v, f, mat('muslin', '#FFF4DC', .9, sheen=.3, bump=.3, bscale=20))); o.modifiers.new('s', 'SOLIDIFY').thickness = .05
    ph = [mat('e' + c, c, .6, sheen=.6) for c in ('#C22F2A', '#F0A21F', '#1F7A57')]; dm = [relief([[(0, .3), (.2, 0), (0, -.3), (-.2, 0)]], m) for m in ph] # embroidered border
    for i in range(22):
        for py in (172, 1748): copy(dm[i % 3], P(105 + i * 41.4, py, .4), s=.95)
    for i in range(37):
        for px in (112, 968): copy(dm[i % 3], P(px, 214 + i * 41.4, .4), s=.95)
    dal = mat('dal', '#EFAE34', .7, bump=.9, bscale=9, vary=.14); md = [lathe('mg', [(0, 0), (.3, 0), (.35, .09), (.27, .24), (.12, .36), (.03, .46), (0, .5)], dal, 24, .14, 5 + i, (0, 99, 0)) for i in range(3)]
    seen = []
    for cy, r0, a0, a1 in ((455, 128, -2.75, pi / 2 - .32), (765, 172, -pi / 2 + .28, 2.75)): # a big 3 in three neat rows
        for q in (-46, 0, 46):
            r = r0 + q; m = max(2, round(r * (a1 - a0) / 47))
            for i in range(m + 1): a = a0 + (a1 - a0) * i / m; q2 = (525 + cos(a) * r, cy + sin(a) * r); near = any(math.dist(q2, z) < 39 for z in seen); seen.append(q2); near or up(md[rnd.randrange(3)], q2[0] + rnd.uniform(-2, 2), q2[1] + rnd.uniform(-2, 2), .42, rnd.uniform(.64, .72), (-.5 + rnd.uniform(-.1, .1), rnd.uniform(-.15, .15), 0))
    for c in range(17): up(md[c % 3], 220 + c * 40, 1432, .42, .55, (-.5, 0, 0))
    ink = mat('ink', '#A3200F', .4, coat=.7); lines([('February', 1128, 150, 'u'), ('Wednesday, 11:30 AM onwards', 1200, 46, 'j'), ('At home', 1305, 92, 'u'), ('House no. 1155, Sector 7, Panchkula', 1372, 42, 'j')], ink, .34)
    # bangles, parat, leaves and flowers pushed in from the corners
    for i, (px, py, r, c) in enumerate(((770, 1600, 1.15, '#C41E4A'), (800, 1622, 1.15, '#1F8A5A'), (742, 1636, 1.15, '#F0A21F'), (842, 1590, 1.15, '#C41E4A'))): p = P(px, py, .1 - i * .16); tube([p + V((cos(a / 48 * 2 * pi) * r, 0, sin(a / 48 * 2 * pi) * r)) for a in range(48)], .075, mat('b' + c, c, .12, coat=1), True); [copy(M.setdefault('_bd', add(sphere(.05, gold(), 8), (0, 99, 0))), p + V((cos(a / 18 * 2 * pi) * r, -.08, sin(a / 18 * 2 * pi) * r))) for a in range(18)]
    lathe('parat', [(0, 0), (1.5, 0), (1.75, .1), (2.05, .5), (2.12, .52), (2.05, .44), (1.7, .16), (0, .12)], brass(), 80, loc=P(235, 1690, .3), s=1.15, rot=(pi / 2, 0, 0)); lathe('dalp', [(0, .7), (.5, .62), (1.0, .45), (1.5, .3), (1.8, .2)], dal, 48, .05, 7, P(235, 1690, .3), 1.1, (pi / 2, 0, 0))
    fl = [marigold('#F59A12', 'a'), marigold('#E2560F', 'b')]; lf = leafy(mat('mango', '#2F6B2C', .45, vary=.25, coat=.2), 1.8, .3)
    for cx, cy, a0 in ((60, 60, 0), (1020, 60, pi / 2), (1040, 1860, pi)):
        for i in range(9): a = a0 + i / 8 * pi / 2; copy(lf, P(cx, cy, .1), (pi / 2 - .25, -a - pi / 2 + .0, 0), 1.15)
        for i in range(8): up(fl[i % 2], cx + rnd.uniform(-75, 75), cy + rnd.uniform(-75, 75), -.2 - rnd.random() * .4, rnd.uniform(1, 1.5), (rnd.uniform(-.3, .3), rnd.uniform(0, 6), rnd.uniform(-.3, .3)))
    area((-14, -9, 13), (0, 0, 0), 5200, '#FFE3B8', 1.6); area((10, -16, -2), (0, 0, 0), 900, '#CFE4FF', 8); return dict(world='#FFE9C8', wstr=.42)


def bhajan():
    """an aarti thali fills the screen; the lamps you lit ring the date"""
    wall(mat('indigo', '#2A2E78', .6, bump=.3, bscale=4)); gm = sprig(gold())
    for r in range(17):
        for c in range(9):
            if not (1340 < 10 + r * 122 < 1700 and abs((c - 4) * 150 + (r % 2) * 75) < 400): copy(gm, P(540 + (c - 4) * 150 + (r % 2) * 75, 10 + r * 122, 1.05), s=.85)
    C = (540, 830); T = P(*C, .5); tube([T + V((cos(a / 120 * 2 * pi) * 4.62, -.35, sin(a / 120 * 2 * pi) * 4.62)) for a in range(120)], .13, gold(), True)
    lathe('thali', [(0, 0), (3.3, 0), (3.75, .05), (4.3, .22), (4.62, .42), (4.7, .4), (4.5, .1)], brass(), 160, loc=T, rot=(pi / 2, 0, 0)); lathe('enamel', [(0, .05), (3.0, .05), (3.05, .03)], mat('plum', '#4A1B52', .35, coat=.8, bump=.1), 120, loc=T, rot=(pi / 2, 0, 0))
    for R, n, s in ((3.12, 64, 1), (4.62, 96, 1.2)): b = add(sphere(.06, gold(), 10), (0, 99, 0)); [copy(b, T + V((cos(i / n * 2 * pi) * R, -.14 if R < 4 else -.48, sin(i / n * 2 * pi) * R)), s=s) for i in range(n)]
    fl = [marigold('#F59A12', 'a'), marigold('#E2560F', 'b')]; pk = [lotus('#E8709E', 'p'), lotus('#FFD9E4', 'w')]; mo = mogra()
    for i in range(11): a = pi / 2 + i / 11 * 2 * pi; diya(T + V((cos(a) * 3.82, -.75, sin(a) * 3.82 - .3)), .92, 26)
    for i in range(22):
        a = pi / 2 + (i + .5) / 22 * 2 * pi
        if i % 2 == 0: copy(fl[0], T + V((cos(a + pi / 22) * 3.82, -.4, sin(a + pi / 22) * 3.82)), (pi / 2, a, 0), .55)
    ink = mat('ink', '#FFF1CF', .4, emit=.8); words('4', 800, 400, mat('ink2', '#FFC85E', .35, 0, emit=.5), old(), .3); lines([('February', 985, 118, 'u'), ('Thursday', 1045, 40, 'j')], ink, .3); lines([('5:30 to 8:30 PM', 1470, 112, 'u'), ('The Lalit', 1590, 100, 'u'), ('IT Park, Chandigarh', 1655, 46, 'j')], ink, .9)
    for px, py, s, i in ((70, 1850, 1.7, 0), (1010, 1850, 1.7, 0), (245, 1885, 1.25, 1), (835, 1885, 1.25, 1), (400, 1905, .9, 0), (680, 1905, .9, 0)): copy(pk[i], P(px, py, -.6), (pi / 2 - .5, 0, 0), s)
    for px in (70, 190, 890, 1010): hang(P(px, -20, -.3), 2.8 if px in (190, 890) else 4.2, mo, fl[0], .6)
    for px in (70, 1010): bell(P(px, 520, -.3), .62)
    string(P(-40, 30, -.5), P(540, 20, -.5), 1.3, fl, .36, .66); string(P(540, 20, -.5), P(1120, 30, -.5), 1.3, fl, .36, .66)
    area((-12, -14, 12), (0, 0, 0), 2600, '#FFE4C4', 4); area((12, -14, -3), (0, 0, 0), 1300, '#FFD6E6', 8); studio(['#FFD9A0', '#FFFFFF', '#FFB07A', '#FFE9C8', '#FF9A6A'], 3, 2.5); return dict(world='#8C6BC0', wstr=.35)


def saant():
    """flowers offered to the fire settle into a rangoli on marble, the date in the middle"""
    wall(mat('marble', '#FBF1DF', .3, coat=.4, bump=.05, bscale=2)); br = mat('inlay', '#C9A24E', .3, 1); C = (540, 800)
    for R in (4.75, 2.62): tube([P(*C, 1.06) + V((cos(a / 160 * 2 * pi) * R, 0, sin(a / 160 * 2 * pi) * R)) for a in range(160)], .035, br, True)
    F = dict(y=marigold('#F7B21A', 'y'), o=marigold('#EE6A10', 'o'), w=marigold('#FFFBEF', 'w'), r=rose('#B3122B', 'r'), p=lotus('#E8709E', 'p')); lf = leafy(mat('mango', '#2F7030', .42, vary=.25, coat=.25), .95, .2); lb = leafy(mat('ban', '#5FA33E', .42, vary=.2, coat=.25), 1.5, .3)
    ctr = P(*C, .85)
    def ring(o, R, n, s, off=0, wob=.03): [copy(o, ctr + V((cos(a) * R, rnd.uniform(-wob, wob), sin(a) * R)), (pi / 2 + rnd.uniform(-.15, .15), rnd.uniform(0, 6), rnd.uniform(-.15, .15)), s * rnd.uniform(.94, 1.06)) for a in [(i + off) / n * 2 * pi for i in range(n)]]
    def rays(o, R, n, s, off=0, lift=.28): [copy(o, ctr + V((cos(a) * R, 0, sin(a) * R)), (pi / 2 - lift, pi / 2 - a, 0), s) for a in [(i + off) / n * 2 * pi for i in range(n)]]
    ring(F['r'], 2.85, 34, .5); ring(F['w'], 3.2, 40, .5); ring(F['y'], 3.55, 44, .52)
    for i in range(12): # twelve petals of marigold filled with white
        a = i / 12 * 2 * pi; q = ctr + V((cos(a) * 4.02, 0, sin(a) * 4.02)); copy(F['o' if i % 2 else 'r'], q, (pi / 2, i, 0), 1.0); [copy(F['w' if i % 2 else 'y'], q + V((cos(b) * .42, .06, sin(b) * .42)), (pi / 2, b, 0), .36) for b in [j / 9 * 2 * pi for j in range(9)]]
    rays(lf, 4.42, 48, .85); rays(lb, 4.3, 12, .9, .5)
    ink = mat('ink', '#A32312', .3, coat=.9); words('8', 830, 360, ink, gold(), .94); lines([('February', 940, 112, 'u'), ('Monday', 996, 38, 'j')], ink, .94); lines([('10:30 AM onwards', 1500, 108, 'u'), ('At home', 1618, 88, 'u'), ('House no. 1155, Sector 7, Panchkula', 1688, 42, 'j')], ink, .94)
    for s in (-1, 1): # corner fans, and the havan spoon pouring in
        for cy in (40, 1880):
            c0 = P(540 + s * 540, cy, .8)
            for i in range(13): a = i / 12 * 2 * pi; copy(lb, c0, (pi / 2 - .3, a, 0), 1.35)
            for R, n, o, q in ((1.35, 22, 'o', .55), (.95, 16, 'w', .52), (.55, 9, 'r', .55)): [copy(F[o], c0 + V((cos(i / n * 2 * pi) * R, -.15, sin(i / n * 2 * pi) * R)), (pi / 2, i, 0), q) for i in range(n)]
            copy(F['p'], c0 + V((0, -.2, 0)), (pi / 2, 0, 0), .5)
    for py, d in ((60, .9), (1800, .45)): string(P(150, py, .7), P(930, py, .7), d, [F['o'], F['w'], F['y']], .36, .62)
    for s in (-1, 1): # a small flower either side of the time
        for j in range(3): copy(F['ryo'[j]], P(540 + s * (345 + j * 48), 1608, .85), (pi / 2, j, 0), .5 - j * .1)
    area((-14, -10, 13), (0, 0, 0), 4300, '#FFEBC8', 2); area((11, -14, 0), (0, 0, 0), 1300, '#FFF6EA', 8); return dict(world='#FFF8E8', wstr=.62)


def music():
    """the needle drops: the record is the date"""
    wall(mat('velv', '#4A1048', .55, sheen=.5, bump=.2)); mir = mat('mirror', '#E8EEF2', .05, 1); sp = [mat('spk' + c, c, .1, .9, emit=e) for c, e in (('#FFFFFF', .7), ('#FFD08A', .5), ('#FF7DB8', .5), ('#7FE0D8', .4))]
    t = relief([[(0, .3), (.3, 0), (0, -.3), (-.3, 0)]], mir, .02, .05); ts = [copy(t, (0, 99, 0), m=q) for q in sp] + [t] * 3
    for r in range(22):
        for c in range(13): copy(ts[rnd.randrange(7)], P(540 + (c - 6) * 92 + (r % 2) * 46, 10 + r * 92, 1.05), (rnd.uniform(-.2, .2), 0, rnd.uniform(-.2, .2)), .55)
    C = P(540, 860, .4); vin = mat('vinyl', '#0B070C', .16, coat=1); lathe('rec', [(0, 0), (4.7, 0), (4.76, .05), (4.7, .12), (4.6, .1), (0, .1)], vin, 200, loc=C, rot=(pi / 2, 0, 0))
    gv = mat('groove', '#2A2030', .22, coat=1)
    for i in range(34): R = 2.42 + i * .064 + (i // 9) * .05; tube([C + V((cos(a / 150 * 2 * pi) * R, -.1, sin(a / 150 * 2 * pi) * R)) for a in range(150)], .017, gv, True)
    cs = ['#FF3D7F', '#FF7A3D', '#FFC23D', '#3DD6B0', '#4A8CFF'] # the song, standing up around the rim as light
    for i in range(60): a = i / 60 * 2 * pi; h = .25 + .75 * abs(sin(i * .9) * cos(i * .37 + 1)); d = V((cos(a), 0, sin(a))); tube([C + d * 4.92 + V((0, -.15, 0)), C + d * (4.92 + h * .62) + V((0, -.15, 0))], .075, mat('eq' + cs[i * 5 // 60], cs[i * 5 // 60], .3, emit=1.15))
    lathe('label', [(0, .12), (2.3, .12), (2.34, .1)], mat('lab', '#C21E56', .38, coat=.5, bump=.1), 120, loc=C, rot=(pi / 2, 0, 0)); [tube([C + V((cos(a / 120 * 2 * pi) * R, -.14, sin(a / 120 * 2 * pi) * R)) for a in range(120)], .035, gold(), True) for R in (2.3, 2.12)]
    ink = mat('ink', '#FFF3D6', .4, emit=.75); words('8', 840, 235, mat('ink2', '#FFC25A', .4, emit=.7), old(), .22); lines([('February', 938, 92, 'u'), ('Monday', 990, 36, 'j')], ink, .22)
    filled([(-100, 1445), (1180, 1445), (1180, 2100), (-100, 2100)], [], .2, .2, .06, mat('mag', '#5A1040', .6, bump=.2)); tube([P(-60, 1445, -.1), P(1140, 1445, -.1)], .07, gold()); b = add(sphere(.07, mat('pearl', '#FFF4E0', .18, coat=.6), 12), (0, 99, 0)); [copy(b, P(10 + i * 22, 1464, -.12)) for i in range(50)]
    lines([('8 PM onwards', 1585, 112, 'u'), ('Ziva Hall', 1705, 96, 'u'), ('Noura Resort & Villas, Dera Bassi', 1770, 42, 'j')], ink, -.15)
    # tone arm in gold
    p0 = P(985, 345, -1.0); lathe('piv', [(0, 0), (.62, 0), (.66, .12), (.5, .3), (.3, .5), (.3, .8), (0, .86)], gold(), 64, loc=P(985, 345, .7), s=1, rot=(pi / 2, 0, 0)); L = [P(985, 345, -.5), P(975, 520, -.6), P(930, 690, -.55), P(850, 800, -.35), P(815, 835, -.2)]
    Q = [];
    for i in range(len(L) - 1):
        a, b1, c1, d = L[max(0, i - 1)], L[i], L[i + 1], L[min(len(L) - 1, i + 2)]
        for j in range(10): u = j / 10; Q.append(.5 * (2 * b1 + (c1 - a) * u + (2 * a - 5 * b1 + 4 * c1 - d) * u * u + (3 * b1 - a - 3 * c1 + d) * u ** 3))
    tube(Q + [L[-1]], .1, gold()); copy(sphere(.2, gold(), 20, (1, 1, 1.6)), L[-1], (0, -.7, 0))
    for px, py, c in ((105, 190, '#E0307A'), (290, 120, '#1FB59A'), (790, 110, '#5B6CFF')):
        p = P(px, py, -.6); lathe('lan', [(.06, -.95), (.2, -.8), (.55, -.35), (.62, .1), (.42, .55), (.2, .75)], mat('gl' + c, c, .15, trans=.55, emit=.9), 12, loc=p, s=1.05); light(p + V((0, -1, -.3)), 50, c, .3); lathe('cap', [(.46, .55), (.4, .7), (.16, .95), (.05, 1.2), (0, 1.3)], gold(), 24, loc=p); tube([p + V((0, 0, 1)), p + V((0, 0, 9))], .03, gold())
        for z, r in ((-.35, .56), (.1, .635), (.55, .43)): tube([p + V((cos(i / 12 * 2 * pi) * r, sin(i / 12 * 2 * pi) * r, z)) for i in range(12)], .035, gold(), True)
    area((-12, -13, 12), (0, 0, 0), 3000, '#FFE0C8', 3); area((12, -13, -2), (0, 0, 0), 1400, '#FF8FC0', 6); studio(['#FF5FA8', '#FFD9A0', '#FFFFFF', '#6FE3D0', '#FFB04A', '#8F8CFF'], 2.2, 4); return dict(world='#4A2A5A', wstr=.45)


def wedding():
    """two varmalas meet; petals part to show the date"""
    wall(mat('crim', '#3D0614', .6, sheen=.5, bump=.2, bscale=5)); gm = flowerlet(gold(), 8, .34)
    for r in range(17):
        for c in range(9):
            if not (1380 < 10 + r * 122 < 1760 and abs((c - 4) * 150 + (r % 2) * 75) < 440) and not (500 < 10 + r * 122 < 960 and abs((c - 4) * 150 + (r % 2) * 75) < 190): copy(gm, P(540 + (c - 4) * 150 + (r % 2) * 75, 10 + r * 122, 1.05), s=.62)
    rs = [rose('#E01B36', 'r'), rose('#FFF3EA', 'w'), rose('#F7A3B2', 'p')]; mo = mogra(); lf = leafy(mat('rl', '#2E5F34', .45, vary=.2, coat=.2), .95, .22)
    def mala(cx, w, py0, py1, seq, y): # one long garland: thick roses, pearls between
        n = 400; L = [P(cx + w * sin(a) * (1 - .16 * cos(a)), (py0 + py1) / 2 - (py1 - py0) / 2 * cos(a), y) for a in [i / n * 2 * pi for i in range(n + 1)]]; acc = 0; j = 0
        for a, b in zip(L, L[1:]):
            acc += (b - a).length
            if acc > .5:
                acc -= .5; q = b + V((0, rnd.uniform(-.05, .05), 0)); j += 1; d = (b - a).normalized(); s = V((d.z, 0, -d.x))
                copy(seq[j % len(seq)], q, (pi / 2 + rnd.uniform(-.2, .2), rnd.uniform(0, 6), rnd.uniform(-.2, .2)), rnd.uniform(.92, 1.06))
                for e in (-1, 1): copy(rs[(j + 1) % 3], q + s * e * .36 + V((0, .22, 0)), (pi / 2, j, e * .4), .62); copy(lf, q + s * e * .42 + V((0, .3, 0)), (pi / 2 - .3, math.atan2(s.x * e, s.z * e) + rnd.uniform(-.5, .5), 0), .8)
        e = P(cx, py1, y - .2); copy(rs[0], e, (pi / 2, 0, 0), 2); [hang(e + V((x, .1, -.3)), 1.5 - abs(x) * .7, mo, rs[1], .6) for x in (-.5, -.17, .17, .5)]
    mala(428, 366, 110, 1250, [rs[0], rs[0], rs[0], rs[1]], .1); mala(652, 366, 110, 1250, [rs[1], rs[2], rs[1]], -.5)
    ink = mat('ink', '#FFF3D6', .4, emit=.8); g2 = mat('ink2', '#FFCB6A', .35, emit=.55)
    words('9', 690, 330, g2, old(), .9); lines([('February', 850, 80, 'u'), ('Tuesday', 902, 38, 'j')], ink, -1); lines([('8 PM onwards', 1530, 112, 'u'), ('The Palace Banquet Hall', 1640, 84, 'u'), ('Near Ramgarh Fort, Ramgarh–Derabassi Road', 1705, 40, 'j')], ink, .9)
    v, f = petal(.42, .24, .7, .25); pt = [add(mesh('pt', v, f, mat('pp' + c, c, .5, sss=.2, vary=.15)), (0, 99, 0)) for c in ('#C4152F', '#E9879A', '#FFE3DA')]
    for i in range(150):
        px, py = rnd.uniform(0, 1080), rnd.uniform(0, 1920)
        if 170 < px < 910 and 480 < py < 1760 or 40 < px < 1040 and 1430 < py < 1740: continue
        copy(pt[i % 3], P(px, py, rnd.uniform(-2.5, .6)), [rnd.uniform(0, 6) for _ in range(3)], rnd.uniform(.7, 1.3))
    for i in range(60): copy(rs[i % 3], P(rnd.uniform(-20, 1100), 1920 - abs(rnd.gauss(0, 34)), rnd.uniform(-.8, .6)), (pi / 2 + rnd.uniform(-.5, .5), rnd.uniform(0, 6), rnd.uniform(-.5, .5)), rnd.uniform(.9, 1.4))
    area((-13, -12, 13), (0, 0, 0), 4600, '#FFE6CC', 2.5); area((12, -14, -2), (0, 0, 0), 2400, '#FFE4DE', 8); studio(['#FFE2B0', '#FFFFFF', '#FFC9C0', '#FFE9C8', '#FFB86A'], 3, 3); return dict(world='#FFE8E0', wstr=.4)


if __name__ == '__main__':
    out, which = sys.argv[1], sys.argv[2]; res = float(sys.argv[3]) if len(sys.argv) > 3 else .4; sm = int(sys.argv[4]) if len(sys.argv) > 4 else 64; os.makedirs(out, exist_ok=True)
    for n in ('vyah', 'bhajan', 'saant', 'music', 'wedding') if which == 'all' else which.split(','):
        reset(); fonts(os.path.join(here, 'fonts')); o = globals()[n](); render(os.path.join(out, n + '.png'), res, sm, **o); print('done', n, flush=True)
