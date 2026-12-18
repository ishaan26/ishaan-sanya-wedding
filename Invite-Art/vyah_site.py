# python vyah_site.py <out> [parts or all] [samples] : Vyah Hath, a winter terrace where laddoos are set out on cloth
from series import *
CUT = os.path.join(here, '../../04 GFX/Cutouts')
DEEP = lambda: ink('#8C1B10'); RUST = lambda: ink('#A5331A', 'ink2')
FZ = -7.6


def sun_sky(): on('sky'); sky([(0, '#FBE3B0'), (.42, '#FFE0A0'), (.6, '#B4DEDC'), (1, '#5FB2C4')], 40, 1.15)
def kite(i, px, py, s, r, c1, c2):
    on(f'bell{i}'); p = P(px, py, 24); o = mesh('kite', [(0, 0, 1), (.8, -.1, 0), (0, 0, -1), (-.8, -.1, 0), (0, .04, 0)], [(0, 1, 4), (0, 4, 3), (1, 2, 4), (3, 4, 2)], None, False); [o.data.materials.append(mat('k' + c, c, .5, emit=.25)) for c in (c1, c2)]; [setattr(q, 'material_index', j % 2) for j, q in enumerate(o.data.polygons)]
    add(o, p, (0, r, 0), s * 1.3); tail = p + V((-sin(r) * 1.3 * s, 0, -cos(r) * 1.3 * s)); t = mat('kt' + c1, c1, .6, emit=.2); tube([tail + V((.16 * sin(j * .8), 0, -j * .14)) for j in range(12)], .035, t); [copy(sphere(.1, t, 8, (1.5, .4, .7)), tail + V((.16 * sin(j * .8), 0, -j * .14))) for j in (4, 7, 10)]
def terrace(y0=-14): plane(FZ, mat('terr', '#D98B55', .8, bump=.3, bscale=2), y0, 30)
def gates():
    cr = mat('lime', '#F6E2BE', .85, bump=.35, bscale=5); red = mat('madder', '#A8321C', .7, bump=.3, bscale=6); grn = mat('leafgreen', '#1F6148', .7, bump=.3, bscale=6); g = add(diamond(mat('thread2', '#F2A623', .5, sheen=.6)), (0, 99, 0))
    on('gateb'); gate('haveli', 130, 950, 690, 4, cr, None, 3, mm=grn); on('gate'); gate('haveli', 62, 1018, 720, 0, red, g, 3, pitch=150, mm=mat('madder2', '#7E2312', .7)); return red
def toran(n=4, dip=1.35):
    on('toran'); fl = [marigold('#F59A12', 'a'), marigold('#E2560F', 'b')]; mo = mogra(); swag_row(-320, 1400, 40, -1.6, n * 6 // 4, dip, fl, mo, .6, 2.3)
    for px in (-320, 34, 320, 607, 893, 1180): hang(P(px, -690, -1.5), 7.3, mo, fl[0], .5)
    return fl, mo
def day(): area((-12, -16, 16), (0, 2, -2), 4200, '#FFEBCB', 4); area((10, -14, 4), (0, 2, -3), 1100, '#DCEBFF', 8); area((4, 22, 14), (0, 6, -7), 1400, '#FFD08A', 6)


def title():
    m = begin(); sun_sky(); add(sphere(1.9, mat('sun', '#FFD25A', 1, emit=1.6), 48), P(800, 470, 38), s=1.2); on('floor'); terrace()
    kite(0, 250, 560, 1.2, .5, '#D6336C', '#FFD23F'); kite(1, 862, 640, 1.05, -.35, '#1F8A70', '#F2F2E0')
    on('t1')
    for i, (px, w, h, c) in enumerate(((-20, 190, 280, '#E3AE84'), (130, 210, 330, '#E9B98C'), (310, 190, 250, '#F0CBA0'), (490, 170, 300, '#DFA57C'), (660, 200, 235, '#F2D2A6'), (850, 190, 340, '#E3AE84'), (1030, 190, 270, '#F0CBA0'))):
        filled([(px - w / 2, 1392 - h), (px + w / 2, 1392 - h), (px + w / 2, 1400), (px - w / 2, 1400)], [[(px + q + a * 17, 1392 - h + 62 + r * 80 + b * 26) for a, b in [(-1, 1), (-1, -.4), (0, -1.1), (1, -.4), (1, 1)]] for q in (-w * .27, 0, w * .27) for r in range(2)], 30, .4, .04, mat('town' + c, c, .9, emit=.18)); filled([(px - w / 2 - 9, 1384 - h), (px + w / 2 + 9, 1384 - h), (px + w / 2 + 9, 1400 - h), (px - w / 2 - 9, 1400 - h)], [], 29.4, .3, .03, mat('corn', '#FFF0D2', .8, emit=.2))
    on('t2')
    for i in range(11): px = -60 + i * 120; filled([(px - 58, 1196), (px + 58, 1196), (px + 58, 1390), (px - 58, 1390)], [[(px + a * 36, 1284 + b * 62) for a, b in [(-1, 1), (-1, -.3), (-.6, -.75), (0, -1), (.6, -.75), (1, -.3), (1, 1)]]], 20, .2, .03, mat('pink', '#E79A6C', .8, bump=.3))
    on('lot2'); kit.picture(CUT + '/04_Relatives_Procession.png', 540, 1452, 430, 14.6, .7); bpy.context.scene.collection.objects[-1]['L'] = 'lot2'
    on('canopy')
    for i, c in enumerate(('#C22F2A', '#F0A21F', '#1F7A57')): drape(-400, 1480, -340 + i * 34, 420 - i * 70, 9 - i * 1.5, mat('ph' + c, c, .6, sheen=.8), 7 + i, .7)
    on('floor'); cl = mat('muslin', '#FFF6E2', .9, sheen=.4, bump=.25, bscale=18); n = 40; v, f = [], []
    for j in range(n + 1):
        for i in range(n + 1): x, y = (i / n - .5) * 9.4, 1 + j / n * 11; v.append((x, y, FZ + .12 + .05 * sin(x * 2.1 + y) + .04 * sin(y * 3.2)))
    for j in range(n):
        for i in range(n): a = j * (n + 1) + i; f.append((a, a + 1, a + n + 2, a + n + 1))
    add(mesh('cloth', v, f, cl)); md = [laddoo(i) for i in range(3)]
    for j in range(8):
        for i in range(10): copy(md[(i * 3 + j) % 3], (((i - 4.5) * .84) + rnd.uniform(-.06, .06), 1.9 + j * 1.2 + rnd.uniform(-.08, .08), FZ + .14), (rnd.uniform(-.1, .1), rnd.uniform(-.1, .1), rnd.uniform(0, 6)), rnd.uniform(.85, 1.08))
    ph = mat('phul', '#C22F2A', .6, sheen=.8, bump=.2, bscale=30); [tube([V((s * 4.6, 1 + i * .5, FZ + .2)) for i in range(23)], .09, ph) for s in (-1, 1)]
    on('music'); red = mat('madder', '#A8321C', .7, bump=.3, bscale=6); z = FZ
    lathe('parat', [(0, 0), (1.5, 0), (1.75, .1), (2.05, .5), (2.12, .52), (2.05, .44), (1.7, .16), (0, .12)], brass(), 80, loc=(2.35, -1.6, z), s=.92); heap((2.35, -1.6, z + .02), md, .95); [copy(md[i % 3], (1.2 + i * .55, -3.3 - (i % 2) * .3, z), (0, 0, i), .9) for i in range(4)]
    o = V((-2.45, -1.2, z + 1.12)); wood = mat('wood', '#7A2E16', .35, coat=.6, bump=.2, bscale=4); R = (0, pi / 2, .5); lathe('dh', [(.78, -1.7), (.92, -1.2), (1.08, -.3), (1.04, .4), (.86, 1.2), (.66, 1.7)], wood, 64, loc=o, rot=R); rot = Euler(R).to_matrix()
    for zz, r in ((-1.72, .8), (1.72, .68)): lathe('sk', [(0, zz), (r * .96, zz)], mat('skin', '#F3E3C3', .6), 48, loc=o, rot=R); tube([o + rot @ V((cos(i / 40 * 2 * pi) * r, sin(i / 40 * 2 * pi) * r, zz)) for i in range(40)], .075, red, True)
    zig = [o + rot @ V((cos(i / 24 * 2 * pi) * (.86 if i % 2 else .74), sin(i / 24 * 2 * pi) * (.86 if i % 2 else .74), -1.62 if i % 2 else 1.6)) for i in range(25)]; [tube([a.lerp(b, t / 10) + (a.lerp(b, t / 10) - o - rot @ V((0, 0, (rot.transposed() @ (a.lerp(b, t / 10) - o)).z))).normalized() * (.3 * sin(t / 10 * pi)) for t in range(11)], .028, mat('rope', '#F5E7C8', .8)) for a, b in zip(zig, zig[1:])]
    fl, mo = toran(); lf = leafy(mat('mango', '#2F6B2C', .45, vary=.25, coat=.2), .95, .17); on('pots'); [kalash(P(px, 1690, -2.6), .98, lf, fl[0]) for px in (70, 1010)]
    on('words'); say('You are invited to', 600, 46, DEEP(), y=-.9, f='j'); say('Vyah', 790, 232, RUST(), y=-.9); say('Hath', 985, 248, DEEP(), y=-.9)
    on('x'); day(); setup(SM, '#FFE9C8', .5); q = shots(m, 'a'); q('sky', 'sky floor', 36, .6, solid=True, hole=1); q('t1', 't1', 35.6, .6, cut=1); q('t2', 't2', 35, .7, cut=1); q('lot2', 'lot2', 34.4, cut=1); q('floor', 'floor', 0, .75, floor=FZ, dry=1, near=12, cut=1); q('canopy', 'canopy', 32.5, .6)
    for i in (0, 1): q(f'bell{i}', f'bell{i}', 35.3, swing=1, bell=i, cut=1)
    q('toran', 'toran', 25, swing=1); q('music', 'music', 25.2); q('pots', 'pots', 23.8); q('words', 'words', 25.5, 1.1); m['mid'] = [540, 1130]; end(m, 'a')


def cloth():
    """looking straight down at the cloth: the laddoos you shape become the 3"""
    m = begin(); on('wall'); filled(RECT, [], 1.2, .1, 0, mat('terr', '#B5432A', .85, bump=.4, bscale=3)); dm = [relief([[(0, .3), (.2, 0), (0, -.3), (-.2, 0)]], mat('e' + c, c, .6, sheen=.6)) for c in ('#C22F2A', '#F0A21F', '#1F7A57')]
    n = 70; v, f = [], []
    for j in range(n + 1):
        for i in range(n + 1): p = P(70 + i / n * 940, 130 + j / n * 1660, .6); p.y += .09 * sin(p.x * 1.7 + p.z * .6) + .07 * sin(p.z * 1.9 - p.x * .5); p.x += .06 * sin(p.z * 2.3); v.append(p)
    for j in range(n):
        for i in range(n): a = j * (n + 1) + i; f.append((a, a + n + 1, a + n + 2, a + 1))
    on('cloth'); o = add(mesh('cloth', v, f, mat('muslin', '#FFF4DC', .9, sheen=.3, bump=.3, bscale=20))); o.modifiers.new('s', 'SOLIDIFY').thickness = .05
    for i in range(22): [copy(dm[i % 3], P(105 + i * 41.4, py, .4), s=.95) for py in (172, 1748)]
    for i in range(37): [copy(dm[i % 3], P(px, 214 + i * 41.4, .4), s=.95) for px in (112, 968)]
    from three import three; m['bits'] = dict(rows=three(), d=26.75) # the 3 in laddoos
    on('date'); say('February', 1128, 150, DEEP(), y=.34); say('Wednesday, 11:30 AM onwards', 1200, 46, DEEP(), y=.34, f='j'); on('time'); say('At home', 1305, 92, DEEP(), y=.34); say('House no. 1155, Sector 7, Panchkula', 1372, 42, DEEP(), y=.34, f='j')
    on('ask'); say('Shape the', 660, 150, RUST(), y=.34); say('laddoos', 800, 150, DEEP(), y=.34)
    on('parat'); lathe('parat', [(0, 0), (1.5, 0), (1.75, .1), (2.05, .5), (2.12, .52), (2.05, .44), (1.7, .16), (0, .12)], brass(), 80, loc=P(225, 1640, .3), s=1.1, rot=(pi / 2, 0, 0)); heap(P(225, 1640, .28), [laddoo(i) for i in range(3)], 1.08, True)
    for i, (px, py, r, c) in enumerate(((800, 1570, 1.15, '#C41E4A'), (830, 1592, 1.15, '#1F8A5A'), (772, 1606, 1.15, '#F0A21F'), (872, 1560, 1.15, '#C41E4A'))): p = P(px, py, .1 - i * .16); tube(ringpts(p, r, 48), .075, mat('b' + c, c, .12, coat=1), True); [copy(M.setdefault('_bd', add(sphere(.05, gold(), 8), (0, 99, 0))), w) for w in ringpts(p, r, 18, -.08)]
    on('toran'); fl = [marigold('#F59A12', 'a'), marigold('#E2560F', 'b')]; lf = leafy(mat('mango', '#2F6B2C', .45, vary=.25, coat=.2), 1.8, .3)
    for cx, cy in ((-10, 40), (1090, 40), (1100, 1930), (-20, 1930)):
        for i in range(18): a = i / 18 * 2 * pi; copy(lf, P(cx, cy, .1), (pi / 2 - .25, a, 0), 1.15)
        for i in range(26): copy(fl[i % 2], P(cx + rnd.uniform(-110, 110), cy + rnd.uniform(-110, 110), -.2 - rnd.random() * .5), (pi / 2 + rnd.uniform(-.3, .3), rnd.uniform(0, 6), rnd.uniform(-.3, .3)), rnd.uniform(1, 1.5))
    on('x'); area((-14, -9, 13), (0, 0, 0), 5200, '#FFE3B8', 1.6); area((10, -16, -2), (0, 0, 0), 900, '#CFE4FF', 8); setup(SM, '#FFE9C8', .42); q = shots(m, 'b')
    q('wall0', 'wall', 27.6, .6, solid=True, hole=1); q('disc0', 'cloth', 27, .8, hole=1)
    q('date', 'date', 26.6, 1.1); q('time', 'time', 26.6, 1.1); q('ask', 'ask', 26.6, 1); q('parat', 'parat', 26.3); q('corner', 'toran', 25.8); m['mid'] = [525, 700]; end(m, 'b')


def venue():
    m = begin(); sun_sky(); on('floor'); terrace(); fl = [marigold('#F59A12', 'a'), marigold('#E2560F', 'b')]; mo = mogra(); red = marigold('#D93A1C', 'r'); w = marigold('#FFFDF2', 'w')
    for R, n, o, s in ((1.9, 40, fl[0], .5), (1.5, 32, red, .46), (1.1, 22, w, .46), (.7, 14, fl[1], .46), (.3, 6, fl[0], .46)): [copy(o, (cos(i / n * 2 * pi) * R, -3.2 + sin(i / n * 2 * pi) * R, FZ + .08), (0, 0, i), s) for i in range(n)]
    on('t1'); trees(26, '#7FA86A', 260, 1.5, ((60, 1285, 120), (300, 1285, 90), (780, 1285, 95), (1020, 1280, 125), (-100, 1290, 110), (1180, 1295, 110)), 1330); on('t2'); trees(12, '#4F8A45', 280, .9, ((175, 1300, 95), (915, 1295, 95)), 1490)
    on('lot1'); home(7, 1561, mat('hw', '#F7DDB4', .85, bump=.25, bscale=5), mat('ht', '#A8321C', .7, bump=.2), mat('hd', '#1F6148', .5, bump=.2), fl, mo)
    toran(); lf = leafy(mat('mango', '#2F6B2C', .45, vary=.25, coat=.2), .95, .17); on('pots'); [kalash(P(px, 1690, -2.6), .98, lf, fl[0]) for px in (70, 1010)]
    on('words'); say('at', 520, 46, DEEP(), f='j'); say('Home', 690, 216, RUST()); say('House no. 1155, Sector 7, Panchkula', 772, 44, DEEP(), f='j')
    on('x'); day(); setup(SM, '#FFE9C8', .5); q = shots(m, 'c'); q('sky', 'sky floor', 36, .6, solid=True, hole=1); q('t1', 't1', 35.4, .7, cut=1); q('floor', 'floor', 0, .75, floor=FZ, dry=1, near=12, cut=1); q('t2', 't2', 35, cut=1); q('lot1', 'lot1', 32.6, 1.1, cut=1)
    q('toran', 'toran', 25, swing=1); q('pots', 'pots', 23.8); q('words', 'words', 25.6, 1.1); m['mid'] = [540, 900]; end(m, 'c')


def lock(C):
    plate(C); md = [laddoo(i) for i in range(3)]; [copy(md[(i + j) % 3], p, (pi / 2 - .12, 0, 0), .82) for j, (R, n) in enumerate(((1.62, 18), (1.1, 12), (.58, 6), (0, 1))) for i, p in enumerate(ringpts(C, R, n, -.2))]
def ground():
    filled(RECT, [], 1.2, .1, 0, mat('muslin', '#FFF1D6', .9, sheen=.3, bump=.35, bscale=14)); dm = [relief([[(0, .3), (.2, 0), (0, -.3), (-.2, 0)]], mat('e' + c, c, .6, sheen=.6)) for c in ('#C22F2A', '#F0A21F', '#1F7A57')]; [copy(dm[(r + c) % 3], P(540 + (c - 9) * 78 + (r % 2) * 39, -600 + r * 78, 1.05), s=.5) for r in range(42) for c in range(19)]


if __name__ == '__main__':
    J = [('Join us for', 742, 44, lambda: ink('#FFF1CF', 'iw', .7), 0, 'j'), ('Vyah Hath', 872, 148, lambda: ink('#FFC85E', 'iy', .55), 1, 'u'), ('At home', 985, 96, lambda: ink('#FFF1CF', 'iw', .7), 0, 'u'), ('3 February 2027', 1088, 78, lambda: ink('#FFF1CF', 'iw', .7), 0, 'u'), ('11:30 AM onwards', 1168, 46, lambda: ink('#FFF1CF', 'iw', .7), 0, 'j')]
    run(dict(a=title, b=cloth, c=venue, d=lambda: ending(ground, lambda: mat('dm', '#8C1F14', .45, coat=.5, bump=.12), J, '#FFE9C8', wstr=.5), door=lambda: doors('haveli', lambda: mat('dg', '#1F6148', .55, bump=.35, bscale=6), lambda: mat('dr', '#8E2A17', .6, bump=.3), diamond, lock, '#FFE0B8', lights=((4300, '#FFEBCB'), (1300, '#FFD9B0'))),
        petals=lambda: cells([pet('#F59A12'), pet('#E2560F', 1.6, .5), pet('#FFD36A', 1.6, .44), pet('#C41E4A', 1.5, .42), up(lambda: marigold('#EE7A12', 'o'), 1.7), up(lambda: marigold('#FFC02E', 'y'), 1.7), lambda x, z: copy(laddoo(0), V((x, 0, z - .36)), (pi / 2 - .5, 0, 0), 2.1), lambda x, z: copy(laddoo(2), V((x, 0, z - .36)), (pi / 2 - .5, 0, 0), 2.1), up(lambda: marigold('#FFFDF6', 'w'), 1.7), pet('#2F7A44', 1.8, .4, .4, .15, 0), up(lambda: marigold('#D93A1C', 'r'), 1.7), pet('#1F8A5A', 1.5, .4)])))
