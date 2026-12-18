# python boards.py <out> <names or all> [samples] : storyboard pictures for Vyah Hath, Bhajan Sandhya and Haldi. The other three are in boards2.py
from boards_kit import *

# ---------- Vyah Hath: a haveli courtyard in the morning. Soft orange plaster, beige, a touch of red, brass
VP = dict(ivory=('#F0E0C8', .75, 0, 0, 0, 0, 0, .25, 5)); CLAY = lambda: mat('clay2', '#E6B080', .8, bump=.3, bscale=4)
vfl = lambda: [garden_rose('#F0934A', 'y1', 30, 1.15, 3), garden_rose('#F9D3A8', 'y2', 34, 1, 2), garden_rose('#BF3528', 'y3', 30, 1.15, 4), garden_rose('#FFF4E8', 'w', 34, 1, 1), star()]
def laddoo(s): return add(sphere(s, mat('laddoo', '#E3A544', .85, bump=1.1, bscale=16, vary=.1), 28), (0, 99, 0))
def vyah1():
    start(**VP); drape(-80, 1160, -60, 1990, 0, mat('silk', '#D98445', .42, sheen=.6, bump=.05, bscale=60), 9, .2); g = gold(); fw = flowerlet(g, 8, .3)
    for r in range(17):
        for c in range(8):
            x, y = 45 + c * 141 + (r % 2) * 70, 60 + r * 118
            if math.hypot(x - 540, y - 960) > 330 and 190 < y < 1780: copy(fw, P(x, y, -.42), s=.62)
    for y in (1815, 1845, 1900): tube([P(x, y, -.4) for x in (-50, 1130)], .04, g)
    f, lf, mo = vfl(), green(), mogra(); C = P(540, 960, -.6); disc(C, 2.1, g); disc(C, 1.75, mat('ivory'), -.1); tube(ringpts(C, 1.75, 90, -.24), .05, g, True); sg = sprig(g); copy(flowerlet(g, 8, .5), C + V((0, -.24, 0)), s=1.2); [copy(sg, C + V((cos(a) * 1.1, -.24, sin(a) * 1.1)), (0, pi / 2 - a, 0), .85) for a in [i / 8 * 2 * pi for i in range(8)]]
    cloud(circle(235), f, lf, mo, lambda t: 34, 1.6, -.7); swag_flowers(f, lf, mo, 70, -.8); soft(); done('vyah1')
def court_wall(wall, y, top):
    """the far side of the courtyard: an arcade below, carved windows above"""
    X = [540 + i * 330 for i in range(-5, 6)]; out = [(-2400, top), (3480, top), (3480, 2300), (-2400, 2300)]; hol = [arch('haveli', x - 112, x + 112, 1290, 2290) for x in X] + [arch('haveli', x - 62, x + 62, 965, 1085) for x in X]
    filled(out, hol, y, .3, .05, wall); filled(out, [], y + 1.6, .1, 0, mat('shade', '#B0703F', .9)); iv = M['ivory']; [tube([P(a, b, y - .34) for a, b in h], .07, iv) for h in hol]
    for py, r in ((top, .22), (1140, .12), (top + 45, .07)): tube([P(-2400, py, y - .35), P(3480, py, y - .35)], r, iv)
    for x in [540 + i * 165 for i in range(-9, 10)]: lathe('mer', [(.0, 0), (.42, .02), (.5, .35), (.3, .7), (.06, 1), (0, 1.05)], iv, 24, loc=P(x, top, y))
def vyah2():
    m = start(**VP); sky_(SUNUP); floorz(-7.2, mat('tile', '#E3C9A6', .6, bump=.15, bscale=3)); court_wall(CLAY(), 13, 870); A = portal('haveli', m, 440, 560); f, lf, mo = vfl(), green(), mogra(); drape_flowers(A, 70, f, lf, mo, 85, -3, 0, .62); cloud([(30, 1250), (40, 900), (70, 560)], f, lf, mo, lambda t: 30 + 35 * t, 1.5, -3)
    for x, y, s in ((-3.5, -1, 1.25), (-2.2, -1.9, .85), (3.5, -1, 1.1)): pot(x, y, -7.2, s)
    bunch((-3.5, -1, -4.9), .95, f, lf, 90, .55); bunch((3.5, -1, -5.2), .85, f, lf, 80, .5); lathe('parat', [(0, .1), (1.2, .1), (1.5, .3), (1.55, .34), (1.5, .36), (1.2, .18)], brass(), 64, loc=(1.1, -2, -7.2)); L = laddoo(.3); [copy(L, (1.1 + cos(i * 1.05) * .68 * (i < 6), -2 + sin(i * 1.05) * .68 * (i < 6), -6.8)) for i in range(7)]; [copy(L, (1.1 + cos(i * 2.1) * .33, -2 + sin(i * 2.1) * .33, -6.38)) for i in range(3)]
    sun(); done('vyah2')
def vyah3():
    start(**VP); face(mat('table', '#EAD8C5', .7, bump=.15, bscale=3)); C = P(540, 960, .7); lathe('pt', [(0, 0), (3.7, 0), (4.1, .25), (4.35, .55), (4.42, .52), (4.3, .1), (4.1, -.1)], brass(), 140, loc=C + V((0, .2, 0)), rot=(pi / 2, 0, 0)); [tube(ringpts(C, r, 120, .16), .03, gold(), True) for r in (3.6, 3.45)]
    L = laddoo(.36); [copy(L, P(x, y, .45), (i, i, 0), rnd.uniform(.95, 1.05)) for i, (x, y) in enumerate(numeral('3', 540, 960, 540, 70))]
    f, lf, mo = vfl(), green(), mogra(); cloud([(-20, 1500), (60, 1800), (330, 1950)], f, lf, mo, lambda t: 110, 1.5, .5); cloud([(1100, 420), (1060, 130), (820, -30)], f, lf, mo, lambda t: 85, 1.5, .5); soft(); done('vyah3')
def vyah4():
    start(**VP)
    def ex(f, lf, mo):
        for s in (-1, 1): pot(s * 3.95, -2, -7.2, 1.1); bunch((s * 3.95, -2, -5.1), .95, f, lf, 100, .55)
        cloud([(-40, 60), (60, 170), (40, 480), (10, 800)], f, lf, mo, lambda t: 80 * (1 - t * .75), 1.5, 0)
    home_('vyah4', CLAY(), '#7C3022', vfl(), ex)


# ---------- Bhajan Sandhya: a white marble temple on still water, just after sunset. Purple evening, pearl, pink lotus
BP = dict(ivory=('#EDE6EE', .5, 0, 0, 0, .1, 0, .06, 3)); DUSK = [(0, '#F0CBD0'), (.36, '#EBC6D6'), (.5, '#CDB0D2'), (.7, '#876BA6'), (1, '#4A3470')]
lots = lambda: [lotus('#EFA9BE', 'p'), lotus('#FBE3E6', 'w')]; bfl = lambda: [garden_rose('#F6C9D2', 'y', 34, 1, 1), garden_rose('#FFF8F2', 'w', 34, 1, 2)]
def water(z=-7.2): add(mesh('lake', [(-130, -25, z), (130, -25, z), (130, 94, z), (-130, 94, z)], [(0, 1, 2, 3)], mat('lake', '#75609A', .03, coat=1, bump=.05, bscale=1.3), False))
ROUND = [.25 + j / 30 * 5.8 for j in range(31)]
def pads(pts, z=-7.17):
    L = lots(); pm = mat('pad', '#6F9080', .5, coat=.3, vary=.15)
    for i, (x, y, s) in enumerate(pts): add(mesh('pad', [(0, 0, 0)] + [(cos(a) * s * 1.25, sin(a) * s * 1.25, .03) for a in ROUND], [(0, j, j + 1) for j in range(1, 31)], pm), (x + .5 * s, y + .4, z), (0, 0, i * 1.7)); copy(L[i % 2], (x, y, z + .05), (0, 0, i), s * .8)
def dusk(power=1.5, fill=900): sun(power, (9, 12, -7), '#FFD2BE'); area((-9, -15, 6), (0, 0, 0), fill, '#FFE4DC', 5)
def shrine(Y=26):
    """a marble temple across the water: a tall ribbed tower over the sanctum, a pillared hall either side"""
    m = M['ivory']; z = -6.6; wm = mat('glow', '#FFCB90', 1, emit=1.3); block(-16, 16, Y - 2, Y + 8, -7.3, z, m, bev=.08); block(-12.5, 12.5, Y - 1, Y + 7, z, z + .6, m, bev=.06); z += .6
    tower = lambda x, y, s, z0: lathe('tower', [(1.9, 0), (2.0, .3), (1.98, 1.6), (1.82, 3.2), (1.5, 4.9), (1.02, 6.3), (.62, 7.0), (.9, 7.15), (.95, 7.4), (.6, 7.6), (.3, 7.75), (.34, 8.0), (.14, 8.2), (.04, 8.9), (0, 9)], m, 144, .09, 18, (x, y, z0), s)
    def hall(x0, x1, h, n):
        block(x0 - .3, x1 + .3, Y - .6, Y + 5, z + h, z + h + .5, m, bev=.05); block(x0 - .6, x1 + .6, Y - .9, Y + 5, z + h + .5, z + h + .75, m, bev=.05); add(mesh('gw', [(x0, Y + 3, z), (x1, Y + 3, z), (x1, Y + 3, z + h), (x0, Y + 3, z + h)], [(0, 1, 2, 3)], wm, False))
        for i in range(n): x = x0 + (x1 - x0) * i / (n - 1); lathe('pl', [(.34, 0), (.34, .3), (.2, .5), (.18, h - .8), (.3, h - .5), (.42, h)], m, 24, loc=(x, Y - .2, z))
    hall(-11, -4.4, 3.6, 6); hall(4.4, 11, 3.6, 6); hall(-3.4, 3.4, 4.2, 4); tower(0, Y + 2, .68, z + 4.9); [tower(s * 7.7, Y + 2, .42, z + 4.3) for s in (-1, 1)]; [tower(s * 2.6, Y + 1.5, .3, z + 4.9) for s in (-1, 1)]
def bhajan1():
    start(**BP); sky_(DUSK); water(); N_, R_ = 26, 16; V_, F_ = [], []; o = 0
    for n, l, w, lift, off, bend in ((11, 1, .25, .2, 0, .75), (11, .98, .25, .52, .5, .7), (10, .93, .24, .82, .2, .55), (9, .86, .22, 1.06, .6, .4), (7, .76, .19, 1.26, .1, .25), (5, .62, .15, 1.42, .4, .1)): # petals: pointed, hollow like spoons, opening in rows
        for q in range(n):
            th = (q + off) / n * 2 * pi; r = z = 0; o = len(V_)
            for a in range(N_ + 1):
                t = a / N_; g = lift + bend * (t - .25); r += cos(g) * l / N_; z += sin(g) * l / N_; W = w * (sin(pi * t ** .72) ** .8 if 0 < a < N_ else .006)
                for b in range(R_ + 1): s = b / R_ * 2 - 1; x = s * W; c = .55 * s * s * W; y = r - c * sin(g); V_.append((x * cos(th) - y * sin(th), x * sin(th) + y * cos(th), z + c * cos(g)))
            F_ += [(o + a * (R_ + 1) + b, o + a * (R_ + 1) + b + 1, o + (a + 1) * (R_ + 1) + b + 1, o + (a + 1) * (R_ + 1) + b) for a in range(N_) for b in range(R_)]
    pm = petalmat('lot', '#F4B9C8'); n, l = pm.node_tree.nodes, pm.node_tree.links; c = n.new('ShaderNodeTexCoord'); g = n.new('ShaderNodeVectorMath'); g.operation = 'LENGTH'; r = n.new('ShaderNodeValToRGB'); l.new(c.outputs['Object'], g.inputs[0]); l.new(g.outputs['Value'], r.inputs['Fac']); r.color_ramp.elements[0].color = rgb('#FFF3EC'); r.color_ramp.elements[0].position = .25; r.color_ramp.elements[1].color = rgb('#EE9DB6'); r.color_ramp.elements[1].position = 1; l.new(r.outputs[0], n['Principled BSDF'].inputs['Base Color'])
    add(mesh('big', V_, F_, pm), (0, 2, -6.75), (.26, 0, .16), 5.4); pads([(-3.6, -1.4, 1), (3.7, -2, .95), (-2.6, -4.6, .8), (5.4, 6, 1), (-6, 8, 1), (2.3, -5.2, .7)]); dusk(2.2, 900); done('bhajan1', '#DDD0EE', .6)
def bhajan2():
    m = start(**BP); sky_(DUSK); water(); shrine(); A = portal('temple', m, 425, 640); pads([(-2.5, 1, .9), (2.6, 3, .9), (-1.2, 6, .8), (3.2, -1.2, 1), (-3.4, -1.6, 1.05), (1, 10, .8), (-3, 12, .9), (.4, -2.6, .85)]); g = gold()
    for x in (215, 865): bell(P(x, 820, -2.2), .62); tube([P(x, 820, -2.2) + V((0, 0, .8)), P(x, -100, -2.2)], .02, g)
    strands([(x, n) for x, n in ((150, 5), (930, 5), (290, 2.2), (790, 2.2))], toparch(A), mogra(), bfl(), -2.2); dusk(); done('bhajan2', '#DDD0EE', .6)
def bhajan3():
    start(**BP); face(mat('lk', '#503A74', .5, bump=.5, bscale=.5)); L = lots(); pm = mat('pad', '#62887A', .7, vary=.15); [copy(L[0 if i % 3 else 1], P(x, y, .9), (pi / 2, i, 0), .5) for i, (x, y) in enumerate(numeral('4', 540, 960, 600, 84))]; q = []
    for i in range(700):
        x, y = rnd.uniform(-20, 1100), rnd.uniform(-20, 1940)
        if (y < 170 or y > 1790 or x < 70 or x > 1010) and not any(math.dist((x, y), p) < 95 for p in q):
            q.append((x, y)); s = rnd.uniform(.5, .8); add(mesh('pad', [(0, 0, 0)] + [(cos(t) * s, 0, sin(t) * s) for t in ROUND], [(0, j, j + 1) for j in range(1, 31)], pm), P(x, y, 1.0), (0, i, 0)); len(q) % 3 == 0 and copy(L[i % 2], P(x, y, .85), (pi / 2, i, 0), .62)
    soft(3300, '#FFE6DC', 900); done('bhajan3', '#DDD0EE', .6)
def bhajan4():
    m = start(**BP); sky_(DUSK); water(-7.6); shrine(); A = portal('temple', m, 425, 640); block(-14, 14, -8, 3, -7.6, -6.65, m, bev=.06); fl = bfl(); M['cloth'] = mat('cl3', '#EFE2DE', .8, sheen=.7, bump=.12, bscale=16); instruments(fl); L = lots(); [copy(L[i % 2], (x, y, -6.6), (0, 0, i), s) for i, (x, y, s) in enumerate(((-4, -1.5, .75), (4.1, -1.2, .8), (-3.4, -3, .6), (3.5, -3, .6)))]
    strands([(x, n) for x, n in ((150, 5.2), (195, 4), (930, 5.2), (885, 4))], toparch(A), mogra(), fl, -2.2); dusk(1.5, 1100); done('bhajan4', '#DDD0EE', .6)


# ---------- Haldi: the ivory palace at noon, all marigold and turmeric
hfl = lambda: [garden_rose('#F6B93B', 'y1', 46, .75, 5), garden_rose('#F294B4', 'y2', 34, 1, 6), garden_rose('#FBD46A', 'w', 46, .75, 1), garden_rose('#DC4C80', 'y3', 34, 1, 7), star()]
turmeric = lambda: mat('haldi', '#E9A81C', .95, bump=.8, bscale=14)
def haldi1():
    m = start(); f, lf, mo = hfl(), green(), mogra(); orchard(m, f); pk = mat('psilk', '#E9749C', .4, sheen=.7, bump=.04, bscale=50); drape(-140, 230, -60, 1980, -1.7, pk, 5, .22, .5, 1); drape(850, 1220, -60, 1980, -1.7, pk, 5, .22, .5, -1); drape(-140, 1220, -60, 300, -2.6, pk, 16, .16); s = mat('hsilk', '#EDB23C', .4, sheen=.7, bump=.04, bscale=50); drape(-140, 560, -60, 1980, -2.2, s, 8, .26, .62, 1); drape(520, 1220, -60, 1980, -2.2, s, 8, .26, .62, -1); [cloud([(x - 95, 1120), (x, 1150), (x + 95, 1120)], f, lf, mo, lambda t: 34, 1.8, -3) for x in (50, 1030)]; swag_flowers(f, lf, mo, 200, -3.1, 46, 3, 90); sun(); area((-9, -15, 8), (0, 0, 0), 900, '#FFF1DF', 5); done('haldi1')
def haldi2():
    m = start(); f, lf, mo = hfl(), green(), mogra(); orchard(m, f); z = -7.2; block(-9, 9, -3, 2.4, z - 1, z + .02, m); urli((0, -.6, z), f, .92)
    for s in (-1, 1): o = V((s * 3.5, -2.4, z)); lathe('bowl', [(0, 0), (.4, 0), (.45, .08), (.8, .42), (.95, .75), (.9, .78), (.7, .6), (0, .62)], brass(), 64, loc=o); lathe('hal', [(.86, .7), (.6, .92), (.25, 1.06), (0, 1.1)], turmeric(), 48, loc=o)
    A = portal('palace', m, 440, 640); drape_flowers(A, 72, f, lf, mo, 66, -3, 0, .64); strands([(x, n) for x, n in ((135, 6), (175, 4.6), (215, 3.2), (945, 6), (905, 4.6), (865, 3.2))], toparch(A), mo, f, -2.2); sun(); done('haldi2')
def haldi3():
    start(); face(mat('mrb', '#EFE9DD', .4, coat=.3, bump=.05, bscale=2)); f, lf, mo = hfl(), green(), mogra(); [copy(f[(0, 2)[i % 2]], P(x, y, .85), (pi / 2 + rnd.uniform(-.15, .15), i, 0), .92) for i, (x, y) in enumerate(numeral('5', 540, 960, 560, 62))]; C = P(540, 960, 1.05); tube(ringpts(C, 4.5, 160, 0), .04, gold(), True); cloud(circle(405, 120), [f[1], f[3], f[1], f[1], f[4]], lf, mo, lambda t: 24, 1.7, .7)
    for px, py, r in ((165, 1560, 1.3), (925, 360, 1.15)): c = P(px, py, .9); lathe('bw', [(0, .1), (r * .8, .1), (r, .55), (r * 1.05, .5), (r * .9, -.1)], brass(), 80, loc=c, rot=(pi / 2, 0, 0)); lathe('pw', [(r * .86, .2), (r * .5, .5), (0, .6)], turmeric(), 64, loc=c, rot=(pi / 2, 0, 0))
    cloud([(760, 1980), (980, 1850), (1120, 1600)], f, lf, mo, lambda t: 90, 1.5, .5); cloud([(-30, 360), (70, 110), (340, -30)], f, lf, mo, lambda t: 85, 1.5, .5); soft(3300); done('haldi3')
def haldi4():
    m = start(); f, lf, mo = hfl(), green(), mogra(); orchard(m, f); z = -7.2; ys = mat('hs2', '#F2C661', .6, sheen=.6, bump=.05, bscale=40); pk = mat('hs3', '#EC7FA4', .6, sheen=.6, bump=.05, bscale=40); iv = mat('lin', '#FBF3E4', .8, sheen=.4, bump=.08, bscale=30)
    block(-3.3, 3.3, -1.2, 2.2, z, z + .7, mat('wd', '#A9825A', .5, coat=.2, bump=.2), bev=.05); block(-3.2, 3.2, -1.1, 2.1, z + .7, z + 1.15, iv, bev=.16); [lathe('bol', [(0, -1), (.4, -1), (.5, -.85), (.5, .85), (.4, 1), (0, 1)], ys, 40, loc=(x, 1.3, z + 1.65), rot=(0, pi / 2, 0)) for x in (-1.9, 1.9)]; [block(x - .5, x + .5, 1.0, 1.35, z + 1.2, z + 2.2, c, bev=.15) for x, c in ((-.6, pk), (.6, iv))]
    for x in (-3.5, 3.5):
        for y in (-1.3, 2.3): lathe('pl', [(.16, 0), (.1, .2), (.09, 7.4), (.16, 7.6)], gold(), 20, loc=(x, y, z))
    n = 40; [add(mesh('can', [(x0 + (x1 - x0) * i / n, y, z + 7.6 - .9 * sin(pi * i / n)) for y in (-1.3, 2.3) for i in range(n + 1)], [(i, i + 1, i + n + 2, i + n + 1) for i in range(n)], pk)) for x0, x1 in ((-3.5, 0), (0, 3.5))]
    for x0, x1 in ((-3.5, 0), (0, 3.5)): string(V((x0, -1.4, z + 7.6)), V((x1, -1.4, z + 7.6)), 1.05, [f[0], f[1], f[3]], .3, .62)
    for x in (-3.5, 0, 3.5): [hang(V((x + d, -1.45, z + 7.6)), n_, mo, f[0], .55) for d, n_ in ((-.16, 3.4), (.16, 2.6))]
    [urli((s * 3.9, -3, z), f, .34, 120) for s in (-1, 1)]; sun(); done('haldi4')


def orchard(m, f):
    """Haldi's garden: a low white arcade with orange trees in fruit behind it"""
    sky_(SUNUP); floorz(-7.2, mat('marble', '#E6DED1', .35, coat=.2, bump=.04, bscale=2)); Y = 15; X = [540 + i * 270 for i in range(-7, 8)]; out = [(-2400, 1075), (3480, 1075), (3480, 2300), (-2400, 2300)]; hol = [arch('palace', x - 95, x + 95, 1310, 2290) for x in X]; filled(out, hol, Y, .3, .05, m); [tube([P(a, b, Y - .34) for a, b in h], .06, gold()) for h in hol]; filled(out, [], Y + 3, .1, 0, mat('bk', '#E9DCC6', .8)); [tube([P(-2400, py, Y - .35), P(3480, py, Y - .35)], r, m) for py, r in ((1075, .2), (1120, .07))]
    L = add(mesh('lv', *petal(.62, .17, .4, .3), mat('ol', '#5F8550', .5, coat=.15, vary=.3)), (0, 99, 0)); og = add(sphere(.2, mat('orange', '#F2952A', .5, bump=.2, bscale=20), 16), (0, 99, 0))
    for i, x in enumerate((-13.5, -8.2, -2.9, 2.9, 8.2, 13.5)):
        c = V((x, Y + 5.5, 1.2 + .5 * (i % 2))); copy(sphere(2.1, M['ol'], 20), c); lathe('tr', [(.2, -9), (.16, -2)], mat('wd2', '#8A6A4A', .9), 12, loc=c)
        for j in range(900): a, b = rnd.uniform(0, 2 * pi), rnd.uniform(-1.3, 1.5); v = V((cos(a) * cos(b), sin(a) * cos(b), sin(b))); v.y < .4 and copy(L, c + v * rnd.uniform(2.0, 2.45), (rnd.uniform(0, 6), rnd.uniform(0, 6), j), rnd.uniform(.8, 1.2))
        for j in range(26): a, b = rnd.uniform(pi, 2 * pi), rnd.uniform(-1, 1.2); copy(og, c + V((cos(a) * cos(b), sin(a) * cos(b), sin(b))) * 2.45)
    for s in (-1, 1):
        for y in (5, 9.5): lathe('tub', [(0, 0), (.75, 0), (.95, 1.2), (1.02, 1.25), (1.0, 1.35)], m, 48, loc=(s * 5.6, y, -7.2)); bunch((s * 5.6, y, -5.9), 1.05, f, green(), 110, .6)


ALL = [f'{e}{i}' for e in ('vyah', 'bhajan', 'haldi') for i in (1, 2, 3, 4)]
if __name__ == '__main__': run(globals())
