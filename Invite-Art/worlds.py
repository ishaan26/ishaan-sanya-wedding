# python worlds.py <out folder> <world or all> [scale] [samples] : renders the key frame of each function
import sys, os, math
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
from kit import *
from things import instruments, mandap
import kit
ROOT = os.path.join(here, '../..'); CUT = os.path.join(ROOT, '04 GFX/Cutouts')
V = Vector


def title(lines, ink, sub, over='You are invited to', y0=560, yy=-.6, e=None):
    words(over, y0, 44, ink, ink, yy, .012, font=kit.FONT['j'])
    for t, py, s, m in lines: words(t, py, s, m, e, yy)


def steps(zs, m, edge=True, back=30):
    """wide stairs in front, each with a gold lip"""
    for i, (z, yf) in enumerate(zs):
        o = mesh('st', [(-14, yf, -14), (14, yf, -14), (14, yf, z), (-14, yf, z), (14, back, z), (-14, back, z)], [(0, 1, 2, 3), (3, 2, 4, 5)], m, False); add(o)
        if edge: tube([V((-14, yf - .02, z - .03)), V((14, yf - .02, z - .03))], .05, gold())


# ---------------------------------------------------------------- 3 February: winter sun, singing, laddoos set out on cloth
def vyah():
    cream = mat('lime', '#F6E2BE', .85, bump=.35, bscale=5); red = mat('madder', '#A8321C', .7, bump=.3, bscale=6); grn = mat('leafgreen', '#1F6148', .7, bump=.3, bscale=6); yel = mat('thread2', '#F2A623', .5, sheen=.6)
    sky([(0, '#FBE3B0'), (.42, '#FFD88A'), (.62, '#9AD0D6'), (1, '#4FA3B8')], 40, 1.15)
    add(sphere(1.9, mat('sun', '#FFC23A', 1, emit=2.2), 48), P(775, 480, 36), s=1.35)
    # paper kites
    for px, py, s, r, c1, c2 in ((262, 560, 1.35, .5, '#D6336C', '#FFD23F'), (800, 640, 1.15, -.35, '#1F8A70', '#F2F2E0'), (640, 478, .8, .3, '#E4572E', '#3BB0C9')):
        p = P(px, py, 26); o = mesh('kite', [(0, 0, 1), (.8, -.1, 0), (0, 0, -1), (-.8, -.1, 0), (0, .04, 0)], [(0, 1, 4), (0, 4, 3), (1, 2, 4), (3, 4, 2)], None, False); o.data.materials.append(mat('k' + c1, c1, .5, emit=.25)); o.data.materials.append(mat('k' + c2, c2, .5, emit=.25)); [setattr(q, 'material_index', i % 2) for i, q in enumerate(o.data.polygons)]
        add(o, p, (0, r, 0), s * 1.3); px != 640 and tube([p + V((sin(i * .25) * .25 - i * .1 * (1 if r > 0 else -1), 0, -i * .28 - 1)) for i in range(34)], .015, mat('str', '#6B5030', .8))
    # rooftop parapet with little jali openings
    for i in range(9): px = 60 + i * 120; filled([(px - 58, 1196), (px + 58, 1196), (px + 58, 1372), (px - 58, 1372)], [[(px + a * 36, 1284 + b * 62) for a, b in [(-1, 1), (-1, -.3), (-.6, -.75), (0, -1), (.6, -.75), (1, -.3), (1, 1)]]], 20, .2, .03, mat('pink', '#E79A6C', .8, bump=.3))
    plane(-7.6, mat('terr', '#D98B55', .8, bump=.3, bscale=2), -14, 24)
    for i, (px, w, h, c) in enumerate(((90, 210, 330, '#E9B98C'), (290, 190, 250, '#F0CBA0'), (480, 170, 300, '#DFA57C'), (660, 200, 235, '#F2D2A6'), (850, 190, 340, '#E3AE84'), (1030, 190, 270, '#F0CBA0'))): # old town behind the terrace
        filled([(px - w / 2, 1330 - h), (px + w / 2, 1330 - h), (px + w / 2, 1400), (px - w / 2, 1400)], [[(px + q + a * 17, 1330 - h + 62 + r * 80 + b * 26) for a, b in [(-1, 1), (-1, -.4), (0, -1.1), (1, -.4), (1, 1)]] for q in (-w * .27, 0, w * .27) for r in range(2)], 30, .4, .04, mat('town' + c, c, .9, emit=.18)); filled([(px - w / 2 - 9, 1322 - h), (px + w / 2 + 9, 1322 - h), (px + w / 2 + 9, 1338 - h), (px - w / 2 - 9, 1338 - h)], [], 29.4, .3, .03, mat('corn', '#FFF0D2', .8, emit=.2))
    picture(CUT + '/04_Relatives_Procession.png', 540, 1452, 430, 14.6, .7)
    # phulkari canopy overhead
    ph = mat('phul', '#C22F2A', .6, sheen=.8, bump=.2, bscale=30)
    for i, c in enumerate(('#C22F2A', '#F0A21F', '#1F7A57')): drape(-200, 1280, 60 + i * 34, 420 - i * 70, 9 - i * 1.5, mat('ph' + c, c, .6, sheen=.8), 5 + i, .7)
    # the cloth with laddoos set out in rows
    cl = mat('muslin', '#FFF6E2', .9, sheen=.4, bump=.25, bscale=18); n = 40; v, f = [], []
    for j in range(n + 1):
        for i in range(n + 1): x, y = (i / n - .5) * 9.4, 1 + j / n * 11; v.append((x, y, -7.35 + .07 * sin(x * 2.1 + y) + .05 * sin(y * 3.2)))
    for j in range(n):
        for i in range(n): a = j * (n + 1) + i; f.append((a, a + 1, a + n + 2, a + n + 1))
    add(mesh('cloth', v, f, cl)); dal = mat('dal', '#F0B43C', .7, bump=.9, bscale=9, vary=.12)
    md = [lathe('mg', [(0, 0), (.3, 0), (.35, .09), (.27, .24), (.12, .36), (.03, .46 + i * .03), (0, .5 + i * .03)], dal, 24, .12, 5 + i, (0, 99, 0)) for i in range(3)]
    for j in range(8):
        for i in range(10): copy(md[(i * 3 + j) % 3], (((i - 4.5) * .84) + rnd.uniform(-.06, .06), 1.9 + j * 1.2 + rnd.uniform(-.08, .08), -7.3), (rnd.uniform(-.1, .1), rnd.uniform(-.1, .1), rnd.uniform(0, 6)), rnd.uniform(.85, 1.08))
    for s in (-1, 1): tube([V((s * 4.6, 1 + i * .5, -7.25)) for i in range(23)], .09, ph)
    # parat of dal and a dholak
    lathe('parat', [(0, 0), (1.5, 0), (1.75, .1), (2.05, .5), (2.12, .52), (2.05, .44), (1.7, .16), (0, .12)], brass(), 80, loc=(2.35, -1.6, -7.2), s=.92); lathe('dalp', [(0, .75), (.5, .7), (1.0, .5), (1.5, .36), (1.8, .3)], dal, 48, .05, 7, (2.35, -1.6, -7.2), .92); [copy(md[i % 3], (1.2 + i * .55, -3.3 - (i % 2) * .3, -7.4), (0, 0, i), .9) for i in range(4)]
    o = V((-2.6, -1.2, -6.35)); wood = mat('wood', '#7A2E16', .35, coat=.6, bump=.2, bscale=4); R = (0, pi / 2, .5); lathe('dh', [(.78, -1.7), (.92, -1.2), (1.08, -.3), (1.04, .4), (.86, 1.2), (.66, 1.7)], wood, 64, loc=o, rot=R); rot = Euler(R).to_matrix()
    for z, r in ((-1.72, .8), (1.72, .68)): lathe('sk', [(0, z), (r * .96, z)], mat('skin', '#F3E3C3', .6), 48, loc=o, rot=R); tube([o + rot @ V((cos(i / 40 * 2 * pi) * r, sin(i / 40 * 2 * pi) * r, z)) for i in range(40)], .075, red, True)
    zig = [o + rot @ V((cos(i / 24 * 2 * pi) * (.86 if i % 2 else .74), sin(i / 24 * 2 * pi) * (.86 if i % 2 else .74), -1.62 if i % 2 else 1.6)) for i in range(25)]; [tube([a.lerp(b, t / 10) + (a.lerp(b, t / 10) - o - rot @ V((0, 0, (rot.transposed() @ (a.lerp(b, t / 10) - o)).z))).normalized() * (.3 * sin(t / 10 * pi)) for t in range(11)], .028, mat('rope', '#F5E7C8', .8)) for a, b in zip(zig, zig[1:])]
    g = add(diamond(yel), (0, 99, 0)); gate('haveli', 130, 950, 690, 4, cream, None, 3, mm=grn); gate('haveli', 62, 1018, 720, 0, red, g, 3, pitch=150, mm=mat('madder2', '#7E2312', .7))
    fl = [marigold('#F59A12', 'a'), marigold('#E2560F', 'b')]; mo = mogra(); swag_row(-40, 1120, 40, -1.6, 4, 1.35, fl, mo, .6, 2.3)
    lf = leafy(mat('mango', '#2F6B2C', .45, vary=.25, coat=.2), .95, .17)
    for s, px in ((1, 70), (-1, 1010)): kalash(P(px, 1660, -2.6), .98, lf, fl[0])
    ink = mat('ink', '#8C1B10', .35, coat=.8); title([('Vyah', 790, 232, mat('ink2', '#C2451A', .35, coat=.8)), ('Hath', 985, 248, ink)], ink, ink, y0=600, yy=-.9)
    area((-12, -16, 16), (0, 2, -2), 4200, '#FFEBCB', 4); area((10, -14, 4), (0, 2, -3), 1100, '#DCEBFF', 8); area((4, 22, 14), (0, 6, -7), 1400, '#FFD08A', 6); return dict(world='#FFE9C8', wstr=.5)


# ---------------------------------------------------------------- 4 February: temple ghat at dusk
def bhajan():
    ind = mat('indigo', '#20245E', .55, bump=.35, bscale=5, coat=.15); pl = mat('plum', '#5A2A6B', .55, bump=.35, bscale=5); sf = mat('saff', '#D9702A', .6, bump=.3)
    sky([(0, '#C23B2E'), (.3, '#FF9A4A'), (.39, '#FFB65E'), (.5, '#B23A68'), (.64, '#7A2A68'), (1, '#2A2566')], 46, 1)
    add(sphere(2.7, mat('moon', '#FFE3A0', 1, emit=1.5), 64), P(540, 1085, 42), s=1.6)
    # far temples in silhouette, three depths
    for y, c, L in ((38, '#B5507A', ((170, .8), (900, .95), (640, .5))), (32, '#7A3570', ((60, 1.1), (330, .62), (1010, 1.2))), (27, '#43275F', ((210, .85), (850, .8)))):
        for px, s in L:
            b = P(px, 1150, y); m = mat('far' + c, c, .9, emit=.28); lathe('shikhara', [(1.5, 0), (1.5, .8), (1.75, .85), (1.75, 1), (1.45, 1.1), (1.4, 2), (1.15, 3.3), (.75, 4.6), (.4, 5.3), (.5, 5.45), (.5, 5.65), (.2, 5.8), (.08, 6.2), (.04, 6.9), (0, 7)], m, 48, .12, 16, b, s * 1.25)
    wt = mat('water', '#1C1B4A', .06, coat=1, bump=.35, bscale=1.6); plane(-6.9, wt, 0, 46)
    # ghat steps at the sides of the water
    st = mat('stone', '#6E3B52', .7, bump=.5, bscale=4)
    pk = [lotus('#E8709E', 'p'), lotus('#FFD9E4', 'w')]; pad = mat('pad', '#1F6B52', .4, coat=.5, vary=.2)
    for px, y, s, i in ((300, 3, 1, 0), (790, 4.5, .95, 1), (420, 9, 1, 1), (660, 10, 1.05, 0), (520, 15, 1.2, 0), (250, 14, 1.1, 1), (840, 13, 1.1, 0)):
        q = V(((px - 540) / 100 * k(y), y, -6.86)); copy(pk[i], q, (0, 0, rnd.uniform(0, 6)), s); lathe('pad', [(0, .015), (.9, .02), (1.25, .05), (1.3, .08)], pad, 40, loc=q + V((.7, .3, 0)), s=s)
    for px, y in ((540, 2.5), (400, 5.5), (690, 6.6), (560, 8), (330, 10.5), (780, 9.4), (470, 12.5), (620, 13.5), (380, 17), (700, 17), (545, 20)): diya(V(((px - 540) / 100 * k(y), y, -6.88)), .66, 30)
    gm = sprig(gold()); gate('temple', 140, 940, 640, 4.4, pl, None, 3, mm=sf); gate('temple', 66, 1014, 665, 0, ind, gm, 4, pitch=165, mm=mat('ind2', '#151844', .55))
    for px, py, s in ((118, 330, .86), (262, 215, .72), (818, 215, .72), (962, 330, .86)): bell(P(px, py, -1.5), s, 12)
    fl = [marigold('#F59A12', 'a'), marigold('#E2560F', 'b')]; mo = mogra(); string(P(-20, 120, -1.2), P(540, 60, -1.2), 1.5, fl, .33, .58); string(P(540, 60, -1.2), P(1100, 120, -1.2), 1.5, fl, .33, .58)
    for px in (190, 400, 680, 890): hang(P(px, 40, -1), 1.5 if 300 < px < 800 else 2.6, mo, fl[0], .5)
    steps([(-6.62, -2.4), (-7.6, -4.4), (-8.7, -6.6)], st, back=1.2)
    instruments(fl)
    for px, y, z, s in ((90, -1.6, -6.62, 1.1), (235, -1.9, -6.62, .78), (990, -1.6, -6.62, 1.1), (845, -1.9, -6.62, .78), (170, -3.5, -7.6, .95), (910, -3.5, -7.6, .95), (380, -3.6, -7.6, .7), (700, -3.6, -7.6, .7), (540, -3.6, -7.6, .7)): diya(V(((px - 540) / 100 * k(y), y, z)), s, 34)
    for i in range(34): y = rnd.uniform(-4.3, -.6); z = -7.6 if y < -2.4 else -6.62; copy(fl[i % 2], V((rnd.choice((-1, 1)) * rnd.uniform(1.9, 4.4), y, z + .1)), (rnd.uniform(0, 1.2), 0, rnd.uniform(0, 6)), rnd.uniform(.28, .46))
    ink = mat('ink', '#FFF1CF', .4, emit=.8); title([('Bhajan', 640, 196, mat('ink2', '#FFC85E', .35, 0, emit=.55)), ('Sandhya', 825, 206, ink)], ink, ink, y0=455, yy=-.8, e=old())
    area((-12, -17, 13), (0, 1, 0), 4200, '#FFE9D6', 5); area((12, -14, 4), (0, 0, -1), 1900, '#A9A4FF', 8); studio(['#FFD9A0', '#FFFFFF', '#FFB07A', '#C9B8FF', '#FFE9C8', '#FF9A6A'], 3, 3); return dict(world='#8C6BC0', wstr=.35)


# ---------------------------------------------------------------- 8 February, morning: white mandap, havan, mango leaves
def saant():
    wh = mat('plaster', '#FFF6E3', .8, bump=.3, bscale=5); gr = mat('sage', '#8FB07A', .75, bump=.3, bscale=5); ver = mat('roli', '#C5301D', .5, coat=.3)
    sky([(0, '#FFF1CC'), (.45, '#FFF7E0'), (.7, '#D6EBCB'), (1, '#8FC3A8')], 40, 1.1); add(sphere(2.2, mat('sun', '#FFF0B8', 1, emit=2.6), 48), P(540, 470, 36), s=1.5)
    for y, c, n, w in ((36, '#B9D8AE', 900, 2.0), (30, '#8DBB86', 900, 1.7), (25, '#5F9A62', 700, 1.35)): # misty mango trees built from leaves
        lf0 = leafy(mat('tr' + c, c, .8, emit=.22, vary=.25), 1, .3); tr = [(rnd.uniform(-60, 1140), rnd.uniform(1010, 1170), rnd.uniform(90, 170)) for _ in range(9)]
        for i in range(n): tx, ty, r = tr[i % 9]; a, q = rnd.uniform(0, 6.28), r * rnd.random() ** .5; copy(lf0, P(tx + cos(a) * q, ty + sin(a) * q * .75, y + rnd.uniform(-1.5, 1.5)), (rnd.uniform(0, 3), rnd.uniform(0, 3), rnd.uniform(0, 6)), w * rnd.uniform(.7, 1.2))
        for i in range(n // 2): copy(lf0, P(rnd.uniform(-80, 1160), {36: 1235, 30: 1262, 25: 1300}[y] - rnd.random() ** 2 * 90, y + rnd.uniform(-1, 1)), (rnd.uniform(0, 3), rnd.uniform(0, 3), rnd.uniform(0, 6)), w * rnd.uniform(.7, 1.1))
        for tx, ty, r in tr: p = P(tx, ty + 20, y); tube([p + (V((p.x + rnd.uniform(-.3, .3), y, -7.2)) - p) * (t / 6) + V((sin(t * 1.4) * .2, 0, 0)) for t in range(7)], .2, mat('trunk%d' % y, {36: '#9DB58E', 30: '#7C8F62', 25: '#6A5A3A'}[y], .9, emit=.15))
    plane(-7.1, mat('marble', '#FBF1DD', .25, coat=.5, bump=.04, bscale=2), -14, 40)
    bl = mat('banana', '#4E9A37', .4, vary=.2, coat=.25, sss=.1); lf = leafy(mat('mango', '#2F7030', .42, vary=.28, coat=.25), .95, .17)
    # four banana-stem posts and a flower roof, standing in depth
    for x, y in ((-4.15, 3), (4.15, 3), (-4.9, 9), (4.9, 9)):
        lathe('stem', [(.42, 0), (.4, 2), (.36, 6), (.3, 11)], mat('stem', '#A8C46A', .5, bump=.4, bscale=2, coat=.2), 32, loc=(x, y, -7.1))
        for i in range(7):
            v, f = petal(4.6, .78, .5, -.32, n=16, r=8, ruffle=.15, tip=.8); a = i / 7 * 2 * pi + x; o = mesh('bl', v, f, bl); add(o, (x, y, 3.1 + (i % 3) * .3), (.95 + (i % 2) * .25, 0, a))
        for j in range(9): tube([V((x + cos(i / 24 * 2 * pi) * .47, y + sin(i / 24 * 2 * pi) * .47, -6.2 + j * 1.05 + i / 24 * 1.05)) for i in range(25)], .05, ver)
    fl = [marigold('#F59A12', 'a'), marigold('#FFFDF2', 'w')]; mo = mogra(); rd = marigold('#D93A1C', 'r')
    for y, py in ((3, 330), (9, 380)): string(P(165, py, y), P(540, py - 10, y), .9, [fl[0], fl[1]], .36, .8); string(P(540, py - 10, y), P(915, py, y), .9, [fl[0], fl[1]], .36, .8)
    # rows of mogra curtains either side, open in the middle
    for i in range(7):
        for s in (-1, 1): hang(P(540 + s * (300 + i * 14), 400, 5 + i * .4), 4.4 + i * .8, mo, fl[i % 2], .42)
    # havan
    br = mat('brick', '#B4512F', .85, bump=.6, bscale=7); wp = mat('paste', '#FFF8E8', .8); o = V((0, 1.2, -7.1))
    for i, (w, h) in enumerate(((2.5, .42), (2.05, .84), (1.6, 1.26))):
        z0 = h - .42; v = [(a * w, b * w, z) for z in (z0, h) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; add(mesh('kund', v, [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 6, 7)], br, False), o, (0, 0, .0)); tube([o + V((a * w, b * w, h)) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], .06, wp, True)
        nn = 13 - i * 2; [copy(M.setdefault('_tri%d' % j if 0 else '_tri', relief([[(-.12, -.1), (.12, -.1), (0, .13)]], wp)), o + V(((j - (nn - 1) / 2) * w * 1.8 / nn, -w - .04, h - .2)), s=1.1) for j in range(nn)]
    for i in range(8): a = i * .8; tube([o + V((cos(a) * 1.1, sin(a) * 1.1, 1.3)), o + V((-cos(a) * .35, -sin(a) * .35, 1.75))], .11, mat('log', '#4A2A18', .9, bump=.6))
    for i in range(11): a = i * 2.4; r = .17 * i ** .72; h = 2.5 - r * 1.25 + rnd.uniform(-.2, .25); q = flame(o + V((cos(a) * r * 1.2, sin(a) * r * .6 - .1, 1.3)), h, 9); q.scale = (h * 1.45, h * 1.2, h)
    # flowers offered around the fire
    for i in range(70): a = rnd.uniform(0, 2 * pi); r = rnd.uniform(3, 4.4); p = o + V((cos(a) * r, sin(a) * r, .1)); copy([fl[0], fl[1], rd][i % 3], p, (rnd.uniform(-.4, .4), 0, rnd.uniform(0, 6)), rnd.uniform(.4, .62))
    gm = sprig(mat('sageraise', '#7FA06A', .7)); gate('mandap', 60, 1020, 330, 0, wh, gm, 3, pitch=150, mm=gr)
    for j, (py, dip, o2) in enumerate(((46, .55, 0),)): # mango-leaf toran
        for a, b in ((-40, 350), (350, 730), (730, 1120)):
            p0, p1 = P(a, py, -1.4), P(b, py, -1.4)
            for i in range(15): t = i / 14; q = p0.lerp(p1, t) - V((0, 0, dip * 4 * t * (1 - t))); copy(lf, q, (pi + rnd.uniform(-.3, -.05), 0, rnd.uniform(-.35, .35)), 1.5); copy(lf, q + V((.1, .12, .05)), (pi - .25, 0, rnd.uniform(-.5, .5)), 1.25)
            string(p0, p1, dip, [rd, fl[1], fl[0]], .36, .62)
    for px in (75, 1005): kalash(P(px, 1640, -2.4), 1.0, lf, rd)
    ink = mat('ink', '#A32312', .3, coat=.9); title([('Sant', 815, 290, ink)], mat('ink3', '#7A2413', .5), ink, y0=580, yy=-.7)
    area((-13, -15, 16), (0, 2, -2), 2300, '#FFF0CE', 6); area((11, -14, 6), (0, 2, -3), 700, '#DFF2E6', 9); area((0, 24, 16), (0, 2, -7), 2200, '#FFEBB5', 6); return dict(world='#FFF8E8', wstr=.6)


# ---------------------------------------------------------------- 8 February, 8 PM: sheesh mahal
def music():
    nt = mat('night', '#34143F', .35, coat=.4, bump=.2, bscale=5); em = mat('emer', '#12645F', .5, coat=0, bump=.2, bscale=5); mg = mat('mag', '#9A1F68', .38, coat=.5, bump=.2, bscale=5); mir = mat('mirror', '#E8EEF2', .03, 1)
    # end wall: hundreds of tilted mirror tiles
    o = mesh('tile', [(-.5, 0, -.5), (.5, 0, -.5), (.5, 0, .5), (-.5, 0, .5), (0, -.16, 0)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)], mir, False); add(o, (0, 99, 0)); filled(RECT, [], 19, .1, 0, nt)
    gl0 = mat('velv', '#6A1757', .6, sheen=.6, bump=.2); filled(RECT, [], 18.6, .05, 0, gl0)
    for r in range(24):
        for c in range(15):
            if 560 < 60 + r * 78 < 1080 and abs((c - 7) * 78 + (r % 2) * 39) < 330: continue
            copy(o, P(540 + (c - 7) * 78 + (r % 2) * 39, 60 + r * 78, 18.4), (rnd.uniform(-.2, .2), pi / 4, rnd.uniform(-.2, .2)), .3)
    plane(-7.2, mat('gloss', '#12080F', .05, coat=1), -14, 19)
    for s in (-1, 1): # mirrored side walls
        for i in range(9):
            for j in range(12): copy(o, (s * 7.2, 2 + i * 1.8, -6 + j * 1.25), (rnd.uniform(-.2, .2), 0, pi / 2 + rnd.uniform(-.2, .2)), 1.15)
    # equaliser of glowing jharokha columns
    H = [2.6, 1.5, 3.2, 2, 2.9, 1.4, 2.3, 1.5, 3.1, 2.1, 3.3, 1.6, 2.7]; cs = ['#FF3D7F', '#FF7A3D', '#FFC23D', '#3DD6B0', '#4A8CFF']
    for i, h in enumerate(H): c = cs[i % 5]; x = (i - 6) * .98; lathe('eq', [(.3, 0), (.3, h), (.36, h + .05), (.3, h + .2), (.18, h + .5), (.04, h + .75), (0, h + .95)], mat('eq' + c, c, .3, emit=1.1), 24, loc=(x, 14, -7.2)); tube([V((x + cos(a / 24 * 2 * pi) * .38, 14 + sin(a / 24 * 2 * pi) * .38, -7.1)) for a in range(24)], .06, gold(), True)
    # mirror ball with a lotus crown
    b = P(540, 395, 6); R = 1.6; n = 17; fac = mesh('fc', [(-.5, 0, -.5), (.5, 0, -.5), (.5, 0, .5), (-.5, 0, .5)], [(0, 1, 2, 3)], mir, False); add(fac, (0, 99, 0)); spk = [mir] + [mat('spk' + c, c, .1, .9, emit=e) for c, e in (('#FFFFFF', .9), ('#FFD08A', .7), ('#FF7DB8', .6), ('#7FE0D8', .5), ('#B9A8E8', .25), ('#8E7CC0', .2))]; facs = [copy(fac, (0, 99, 0), m=q) for q in spk]; copy(sphere(R * .98, old(), 32), b)
    for j in range(1, n):
        t = j / n * pi; m = max(4, int(2 * pi * R * sin(t) / .33))
        for i in range(m): a = i / m * 2 * pi; d = V((cos(a) * sin(t), sin(a) * sin(t), cos(t))); copy(facs[rnd.randrange(7)], b + d * R, (d * -1).to_track_quat('Y', 'Z').to_euler(), .31)
    tube([b, b + V((0, 0, 12))], .05, gold()); copy(lotus('#E8B04A', 'g'), b + V((0, 0, R - .1)), (0, 0, 0), .75, gold())
    # gramophone, record and horn
    g = V((2.45, -1.4, -7.05)); wood = mat('wood', '#5A1E12', .25, coat=.9, bump=.15, bscale=3)
    v = [(a * 1.35, c * 1.1, z) for z in (0, 1) for a, c in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; add(mesh('box', v, [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 6, 7)], wood, False), g, (0, 0, -.25)); rz = Euler((0, 0, -.25)).to_matrix(); [tube([g + rz @ V((a * 1.37, c * 1.12, z)) for a, c in ((-1, -1), (1, -1), (1, 1), (-1, 1))], .06, gold(), True) for z in (.04, .98)]; copy(flowerlet(gold(), 8, .42), g + rz @ V((0, -1.14, .5)), (0, 0, -.25), .85)
    vin = mat('vinyl', '#0A080A', .18, coat=1); lathe('rec', [(0, 1.1), (1.05, 1.1), (1.08, 1.13), (0, 1.15)], vin, 64, loc=g); lathe('lab', [(0, 1.17), (.36, 1.17)], mat('lab', '#D62C56', .4), 40, loc=g)
    neck = [g + V((.75, .55, 1.1)), g + V((.95, .7, 1.9)), g + V((.8, .7, 2.6)), g + V((.2, .4, 3))]; tube([neck[0].lerp(neck[1], t / 8) if t < 8 else neck[1].lerp(neck[2], (t - 8) / 8) if t < 16 else neck[2].lerp(neck[3], (t - 16) / 8) for t in range(25)], .14, gold()); lathe('horn', [(.14, 0), (.2, .5), (.36, 1), (.7, 1.5), (1.3, 1.95), (1.85, 2.15), (2, 2.14)], gold(), 120, .12, 12, g + V((.35, .45, 2.95)), .88, (1.0, 0, -.62))
    # sitar leaning on the other side
    s0 = V((-3.75, -1.2, -6.0)); rs = Euler((.05, -.06, 0)).to_matrix(); w2 = mat('sit', '#A8481C', .22, coat=1, bump=.1, bscale=3); S = lathe('gourd', [(0, -1.1), (.7, -.95), (1.1, -.3), (1.08, .3), (.75, .9), (.3, 1.3), (.22, 1.5)], w2, 64, loc=s0, rot=(.05, -.06, 0)); S.scale = (1, .75, 1); tube([s0 + rs @ V((0, 0, 1.2 + i * .55)) for i in range(11)], .2, w2); fb = lathe('face', [(0, 0), (.82, 0), (.86, -.05)], mat('tabli', '#E6A24C', .4, coat=.6), 48, loc=s0 + rs @ V((0, -.72, -.1)), rot=(pi / 2, 0, .0))
    [tube([s0 + rs @ V(((i - 2.5) * .05, -.8, -.6)), s0 + rs @ V(((i - 2.5) * .045, -.27, 6.6))], .009, mat('wire', '#FFE9B0', .2, 1)) for i in range(6)]; [tube([s0 + rs @ V((-.24, -.2, 1.6 + i * .33)), s0 + rs @ V((.24, -.2, 1.6 + i * .33))], .03, gold()) for i in range(14)]; [copy(sphere(.11, mat('peg', '#F6E6C0', .3), 12), s0 + rs @ V((.36, 0, 4.2 + i * .42))) for i in range(6)]; copy(sphere(.5, w2, 24), s0 + rs @ V((0, 0, 6.9)))
    # lanterns of coloured glass
    for px, py, y, c in ((110, 380, -1.6, '#E0307A'), (262, 250, -1.2, '#1FB59A'), (818, 250, -1.2, '#FF9A2E'), (970, 380, -1.6, '#5B6CFF')):
        p = P(px, py, y); lathe('lan', [(.06, -.95), (.2, -.8), (.55, -.35), (.62, .1), (.42, .55), (.2, .75)], mat('gl' + c, c, .15, trans=.55, emit=.9), 12, loc=p, s=1.05); light(p + V((0, -.9, 0)), 45, c, .3); tube([p + V((0, 0, .7)), p + V((0, 0, 14))], .03, gold())
        for z, r in ((-.35, .56), (.1, .635), (.55, .43)): tube([p + V((cos(i / 12 * 2 * pi) * r, sin(i / 12 * 2 * pi) * r, z)) * 1.0 for i in range(12)], .035, gold(), True)
        lathe('cap', [(.46, .55), (.4, .7), (.16, .95), (.05, 1.2), (0, 1.3)], gold(), 24, loc=p); copy(sphere(.1, gold(), 12), p + V((0, 0, -1.05)))
    mir2 = mat('mirror2', '#CFE9EE', .08, 1, emit=.28); gm = relief([[(.0, .3), (.3, 0), (0, -.3), (-.3, 0)]], mir2, .02, .05); gate('sheesh', 138, 942, 620, 4, mg, None, 3, mm=em); gate('sheesh', 64, 1016, 650, 0, em, gm, 4, 'pearl', 150, nt)
    steps([(-7.1, -3.4), (-8.1, -5.6)], mat('stage', '#2A0B20', .22, coat=.8))
    ink = mat('ink', '#FFF3D6', .4, emit=.85); title([('Musical', 790, 196, mat('ink2', '#FFA34F', .4, emit=.75)), ('Night', 990, 226, ink)], ink, ink, y0=640, yy=-.8)
    area((-12, -16, 13), (0, 1, 0), 4200, '#FFE8D0', 5); area((12, -14, 3), (0, 1, -1), 1700, '#FF8FC0', 7); area((0, 8, 12), (0, 12, -4), 900, '#7FD8FF', 8); light((0, 10, -3), 500, '#FF8A4A', 1.5).visible_glossy = False; studio(['#FF5FA8', '#FFD9A0', '#FFFFFF', '#6FE3D0', '#FFB04A', '#FFFFFF', '#8F8CFF', '#FFE0B0'], 2.4, 7); return dict(world='#3A2A5A', wstr=.5)


# ---------------------------------------------------------------- 9 February, 8 PM: the palace
def wedding():
    iv = mat('ivory', '#FFEBD0', .6, bump=.3, bscale=5, coat=.1); rd = mat('crimson', '#8E0F1E', .5, bump=.3, bscale=5, coat=.2); dk = mat('maroon', '#4A0712', .5, bump=.3)
    sky([(0, '#7A1836'), (.35, '#3A1650'), (.65, '#191447'), (1, '#0B0B2E')], 50, 1)
    for i in range(130): copy(M.setdefault('_star', add(sphere(.05, mat('star', '#FFF3D0', 1, emit=5), 8), (0, 99, 0))), P(rnd.uniform(60, 1020), rnd.choice((rnd.uniform(150, 530), rnd.uniform(790, 960))), 48), s=rnd.uniform(.5, 1.6))
    # fireworks drawn as fine sparks
    for px, py, R, c in ((335, 385, 2.9, '#FFC24A'), (765, 400, 3, '#FF6A8A'), (560, 300, 2.1, '#FFF0C0')):
        o = P(px, py, 44); m = mat('fw' + c, c, 1, emit=5); s = add(sphere(.07, m, 8), (0, 99, 0))
        for i in range(34):
            a = i / 34 * 2 * pi; q = R * rnd.uniform(.75, 1.08); L = [o + V((cos(a) * q * t, 0, sin(a) * q * t - .55 * t * t)) for t in [j / 10 for j in range(3, 11)]]; tube(L, .02, m); copy(s, L[-1], s=1.3)
    # the palace: domes and chhatris, lit from below
    ps = mat('palace', '#F3C99A', .7, bump=.25, bscale=3); dm = mat('dome', '#FFD27A', .34, .75, bump=.1, emit=.12); win = mat('win', '#FFB54A', 1, emit=3.2); Y = 30
    def dome(x, z, s): lathe('dome', [(.95, 0), (1.02, .1), (1.2, .55), (1.12, 1.1), (.72, 1.6), (.28, 1.95), (.1, 2.2), (.16, 2.32), (.05, 2.5), (.02, 3), (0, 3.05)], dm, 64, .05, 16, V((x, Y, z)), s)
    def chhatri(x, z, s):
        for i in range(6): a = i / 6 * 2 * pi; lathe('col', [(.09, 0), (.07, .2), (.07, 1), (.11, 1.15)], ps, 12, loc=V((x + cos(a) * .85 * s, Y + sin(a) * .85 * s, z)), s=s)
        lathe('eave', [(1.25, 1.1), (1.3, 1.16), (.9, 1.3)], ps, 40, loc=V((x, Y, z)), s=s); dome(x, z + 1.25 * s, s * .85); light((x, Y - .2, z + .5 * s), 60, '#FFB45A', .2)
    def block(x0, x1, z0, z1, y=Y): add(mesh('blk', [(a, b, c) for c in (z0, z1) for a, b in ((x0, y - 1), (x1, y - 1), (x1, y + 2), (x0, y + 2))], [(0, 1, 5, 4), (1, 2, 6, 5), (3, 0, 4, 7), (4, 5, 6, 7)], ps, False)); tube([V((x0, y - 1.05, z1)), V((x1, y - 1.05, z1))], .1, gold())
    block(-11, 11, -10, -3.8); block(-5.6, 5.6, -3.8, -1); dome(0, -1, 1.6)
    for x in (-4.4, 4.4): chhatri(x, -1, .95)
    for x in (-8.6, 8.6): chhatri(x, -3.8, 1.35)
    ar = lambda cx, cz, w, h: [(cx - w, cz), (cx - w, cz + h * .6), (cx - w * .7, cz + h * .85), (cx, cz + h), (cx + w * .7, cz + h * .85), (cx + w, cz + h * .6), (cx + w, cz)]
    for z, xs, w, h in ((-7.4, [i * 1.9 for i in range(-4, 5)], .62, 2.6), (-3.4, [i * 1.75 for i in range(-2, 3)], .55, 1.9)):
        for x in xs: q = ar(x, z, w, h); add(mesh('w', [(a, Y - 1.04, b) for a, b in q], [tuple(range(7))], win, False)); tube([V((a, Y - 1.08, b)) for a, b in q], .05, gold())
    plane(-7.0, mat('pool', '#2A0A22', .05, coat=1, bump=.12, bscale=1.2), -3, 46)
    # an aisle of petals between two rows of lamps
    rs = [rose('#B3122B', 'r'), rose('#FFE9E0', 'w'), rose('#E2788C', 'p')]
    for i in range(7):
        y = 3 + i * 3.1
        for s in (-1, 1): x = s * 3.4; lathe('lamp', [(.4, 0), (.42, .1), (.16, .25), (.1, .9), (.16, 1.05), (.09, 1.2), (.09, 2.1), (.42, 2.35), (.46, 2.42)], gold(), 32, loc=(x, y, -7), s=1); flame(V((x, y, -4.62)), .9, 60); [copy(rs[j % 3], (x + cos(j) * .5, y + sin(j) * .5, -6.8), (rnd.uniform(0, .6), 0, j), .55) for j in range(7)]
    # varmala: two garlands of roses sweeping in from the sides
    gl = [rs[0], rs[0], rs[1]]; mo = mogra(); gate('palace', 140, 940, 690, 4.4, iv, None, 3, mm=rd); gm = flowerlet(gold(), 8, .4); gate('palace', 62, 1018, 720, 0, rd, gm, 4, 'pearl', 150, dk)
    swag_row(-30, 1110, 30, -1.6, 3, 1.5, gl, mo, .72, 2.1)
    vel = mat('velvet', '#7D0A1C', .7, sheen=1); drape(-150, 190, -40, 1760, -2.2, vel, 5, .3, .55, 1); drape(890, 1230, -40, 1760, -2.2, vel, 5, .3, .55, -1)
    for s, px in ((1, 62), (-1, 1018)): string(P(px - 70, 1010, -2.9), P(px + 70, 1010, -2.9), .5, [rs[1], rs[0]], .3, .6)
    steps([(-7.05, -2.4), (-7.95, -4.6), (-8.95, -6.8)], mat('carpet', '#6A0A1A', .85, sheen=.8, bump=.2, bscale=20))
    mandap(rs, mo)
    for i in range(90): y = rnd.uniform(-6.6, -2.6); z = -7.95 if y < -4.6 else -7.05; x = rnd.choice((-1, 1)) * rnd.uniform(1.5, 4.5); copy(rs[i % 3], (x, y, z + .12), (rnd.uniform(0, .8), 0, rnd.uniform(0, 6)), rnd.uniform(.32, .62))
    for px, y, z in ((205, -5.2, -7.95), (875, -5.2, -7.95)): diya(V(((px - 540) / 100 * k(y), y, z)), .9, 36)
    ink = mat('ink', '#FFF3D6', .4, emit=.8); words('You are invited to the wedding of', 592, 42, ink, ink, -.8, .012, font=kit.FONT['j']); words('Ishaan & Sanya', 718, 134, ink, gold(), -.8)
    area((-12, -17, 13), (0, 1, -1), 4600, '#FFEBD2', 5); area((12, -14, 4), (0, 0, -1), 1700, '#FFC4B8', 8); area((0, 16, -5), (0, 30, 0), 2600, '#FFB066', 14, 3); studio(['#FFE2B0', '#FFFFFF', '#FFC9C0', '#FFE9C8', '#FFB86A', '#FFFFFF'], 3, 3); return dict(world='#5A3A7A', wstr=.45)


if __name__ == '__main__':
    out, which = sys.argv[1], sys.argv[2]; res = float(sys.argv[3]) if len(sys.argv) > 3 else .4; sm = int(sys.argv[4]) if len(sys.argv) > 4 else 64; os.makedirs(out, exist_ok=True)
    for n in ('vyah', 'bhajan', 'saant', 'music', 'wedding') if which == 'all' else which.split(','):
        reset(); fonts(os.path.join(here, 'fonts')); o = globals()[n](); render(os.path.join(out, n + '.png'), res, sm, **o); print('done', n, flush=True)
