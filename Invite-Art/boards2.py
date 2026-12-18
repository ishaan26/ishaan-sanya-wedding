# python boards2.py <out> <names or all> [samples] : storyboard pictures for Sant, Musical Night and the Wedding
from boards_kit import *
import shutil

# ---------- Sant: a quiet white hall, banana leaves and jasmine, brass
SP_ = dict(ivory=('#F0EDE2', .6, 0, 0, 0, 0, 0, .1, 4)); sfl = lambda: [garden_rose('#FFFCF4', 'w', 34, 1, 1), garden_rose('#F3F2DC', 'c', 40, .85, 2), garden_rose('#FFFDF8', 'w2', 46, .75, 3), garden_rose('#E9EBC9', 'g', 40, .8, 4), star()]
def sant1():
    start(**SP_); face(mat('dk', '#4C6B40', .8)); L = banana(leafmat(), 8.4, 1.25); f, lf, mo = sfl(), green(), mogra()
    for j in range(10): # leaves laid like a curtain from both sides, meeting in the middle, the top ones over the lower
        for s in (-1, 1): a = math.atan2(-s * .78, -.62); copy(L, P(540 + s * 640, -330 + j * 225 + (s > 0) * 110, -1.3 + j * .2 + (s > 0) * .09), (pi / 2 + .05, a, 0), rnd.uniform(.97, 1.04))
    C = P(540, 960, -2.2); disc(C, 2, gold()); tube(ringpts(C, 1.8, 90, -.14), .05, gold(), True); cloud(circle(205), f, lf, mo, lambda t: 40, 1.8, -2.6); copy(f[2], C + V((0, -.2, 0)), (pi / 2, 0, 0), 2); soft(4200); done('sant1')
def sant2():
    m = start(**SP_); f, lf, mo = sfl(), green(), mogra(); floorz(-7.2, mat('tile', '#E4E0D2', .3, coat=.3)); big = [(-2400, -900), (3480, -900), (3480, 2500), (-2400, 2500)]; filled(big, [arch('haveli', 540 + i * 620 - 190, 540 + i * 620 + 190, 1150, 2400) for i in (-2, -1, 0, 1, 2)], 9, .3, .05, mat('wl', '#E3E6D6', .7, bump=.1)); sky_(SUNUP); block(-60, 60, 22, 24, -7.2, -5, mat('hedge', '#7F9073', .9, bump=.9, bscale=9))
    [tube([P(a, b, 8.6) for a, b in arch('haveli', 540 + i * 620 - 205, 540 + i * 620 + 205, 1150, 2400)], .08, gold()) for i in (-1, 0, 1)]; lathe('ped', [(1.5, 0), (1.5, .2), (1.25, .35), (1.15, 1.1), (1.35, 1.3), (1.4, 1.45), (0, 1.45)], m, 64, loc=(0, 1, -7.2)); kalash(V((0, 1, -5.75)), .92, leafy(leafmat(), 1, .26), f[0])
    for i in range(90): a = i / 90 * 2 * pi; [copy(f[rnd.choice((0, 1, 2, 3))], (cos(a) * r, 1 + sin(a) * r, -7.1), (rnd.uniform(-.2, .6), 0, i), .6) for r in (2.1, 2.5)]
    portal('mandap', m, 440, 300); [plant(s * 4.0, -1.5, -7.2, 1.12, s) for s in (-1, 1)]
    for j in range(13):
        x = 120 + j * 70
        if not 250 < x < 830: hang(P(x, 290 + 10 * (j % 2), -2.4), 2.2 + abs(j - 6) * .32, mo, f[0], .5)
    area((0, -1, 7), (0, 9, -1), 420, '#FFF6E8', 6); sun(3, (9, 12, -11)); done('sant2')
def sant3():
    start(**SP_); face(mat('sg', '#9FB08C', .75, bump=.1, bscale=4)); f, lf, mo = sfl(), green(), mogra(); [copy(f[i % 3], P(x, y, .85), (pi / 2 + rnd.uniform(-.15, .15), i, 0), .86) for i, (x, y) in enumerate(numeral('8', 540, 960, 560, 56))]
    L = banana(leafmat(), 1.5, .42); [copy(L, P(540 + sin(a) * 385, 960 - cos(a) * 385, .95), (pi / 2, a, 0), 1) for a in [i / 30 * 2 * pi for i in range(30)]]; cloud(circle(385, 120), f, lf, mo, lambda t: 22, 1.7, .6); soft(3600); done('sant3')
def sant4():
    start(**SP_); home_('sant4', mat('ws', '#E6E7DA', .75, bump=.2, bscale=4), '#5F7C5A', sfl(), lambda f, lf, mo: [(plant(s * 4.05, -1.6, -7.2, 1.0, s), bunch((s * 3.1, -2.6, -7), .7, f, lf, 60, .5)) for s in (-1, 1)])


# ---------- Musical Night: a mirrored hall. Gold on gold: champagne walls, bronze shade, crystal
MP = dict(ivory=('#D8B273', .42, .55, 0, 0, 0, 0, .05, 4), gold=('#E3BE86', .26, 1)); champ = lambda: mat('champ', '#E9CFA6', .16, 1); vel = lambda: mat('emv', '#7A5222', .75, 0, 0, 0, 0, 1)
EV = ['#FFE7C2', '#FFFFFF', '#FFD9A0', '#FFEBD0', '#FFF1DA', '#FFE0B8']; mfl = lambda: [garden_rose('#FFF8EC', 'w', 34, 1, 1), garden_rose('#F3E3C6', 'c', 40, .85, 2), garden_rose('#EBCFB0', 'b', 34, 1, 3), garden_rose('#FFFDF6', 'w2', 46, .75, 3), star()]
def mirrors(x0, x1, y0, y1, y, sz, skip=None):
    """faceted mirror tiles, each tipped a little so every one catches a different light"""
    h = sz / 100 * k(y) * .48; t = add(mesh('tl', [(-h, 0, 0), (0, 0, -h), (h, 0, 0), (0, 0, h), (-h * .55, -h * .22, 0), (0, -h * .22, -h * .55), (h * .55, -h * .22, 0), (0, -h * .22, h * .55)], [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 6, 7)], champ(), False), (0, 99, 0))
    for r in range(int((y1 - y0) / sz * 2) + 1):
        for c in range(int((x1 - x0) / sz) + 1):
            x, py = x0 + c * sz + (r % 2) * sz / 2, y0 + r * sz / 2
            if not (skip and skip(x, py)): copy(t, P(x, py, y), (rnd.uniform(-.09, .09), 0, rnd.uniform(-.09, .09)))
def music1():
    start(**MP); face(M['ivory']); mirrors(-40, 1120, -40, 1960, .9, 104, lambda x, y: math.hypot(x - 540, y - 960) < 265); C = P(540, 960, .5); disc(C, 2.55, gold()); disc(C, 2.3, vel(), -.1); copy(flowerlet(gold(), 12, .5), C + V((0, -.26, 0)), s=2.6); [tube(ringpts(C, r, 100, -.24), w, gold(), True) for r, w in ((2.3, .06), (1.6, .03))]; b = add(sphere(.07, mat('pearl', '#FFF4E0', .18, coat=.6)), (0, 99, 0)); [copy(b, p) for p in ringpts(C, 1.95, 48, -.26)]; soft(2600, '#FFE6C4', 700); done('music1', '#6B5638', .5, .1, EV, 4)
def ballroom(Y=24):
    m = M['ivory']; t = 2.2; Q = [[], []]; big = [(-3000, -2200), (4000, -2200), (4000, 2600), (-3000, 2600)]
    for i in range(-14, 14):
        for j in range(-6, 22): Q[(i + j) % 2].append((i * t, j * t))
    for q, mm in zip(Q, (mat('fl', '#F3E8D2', .16), mat('fd', '#A97B3C', .16))): add(mesh('ck', [(x + a, y + b, -7.2) for x, y in q for a, b in ((0, 0), (t, 0), (t, t), (0, t))], [(i * 4, i * 4 + 1, i * 4 + 2, i * 4 + 3) for i in range(len(q))], mm, False))
    filled(big, [], Y + 1, .1, 0, mat('bk', '#4A2F12', .9)); X = [540 + i * 420 for i in range(-3, 4)]; filled(big, [arch('sheesh', x - 150, x + 150, 1090, 2500) for x in X], Y, .3, .05, mat('hallw', '#54371A', .75, bump=.1, bscale=3)); [tube([P(a, b, Y - .35) for a, b in arch('sheesh', x - 162, x + 162, 1090, 2500)], .09, gold()) for x in X]; [mirrors(x - 110, x + 110, 1010, 1330, Y + .7, 62) for x in X]
    for s in (-1, 1):
        for y in (2, 8, 14, 20): lathe('cm', [(.85, 0), (.85, .4), (.6, .7), (.5, 1), (.46, 10.5), (.6, 11), (.95, 11.6), (1, 12)], m, 60, .08, 16, loc=(s * 6.1, y, -7.2)); [tube([V((s * 6.1 + cos(a / 40 * 2 * pi) * r, y + sin(a / 40 * 2 * pi) * r, -7.2 + z)) for a in range(40)], .05, gold(), True) for r, z in ((.62, .75), (.55, 10.6), (.5, 5))]
def night_light(p=1500): area((-9, -15, 9), (0, 0, 0), p, '#FFE0B4', 5); area((0, 6, 12), (0, 14, -7), 1600, '#FFE2B8', 8)
def music2():
    m = start(**MP); ballroom(); portal('sheesh', m, 430, 620); c = mat('gsilk', '#CFA050', .42, .25, sheen=.8); drape(-200, 330, -60, 1980, -1.6, c, 6, .28, .6, 1); drape(750, 1280, -60, 1980, -1.6, c, 6, .28, .6, -1); [chandelier(*q) for q in ((540, 420, 5, 1.2, 600),)]; f, lf = mfl(), green(); [bunch((s * 3.3, -1.5, -6.9), 1.15, f, lf, 130, .62) for s in (-1, 1)]; night_light(); done('music2', '#5E4A30', .55, .15, EV, 3)
def music3():
    start(**MP); face(vel(), 1.4); C = P(540, 960, .8); wd = mat('wal', '#E6CFA2', .5, bump=.1, bscale=4); filled([(40, 430), (1040, 430), (1040, 1490), (40, 1490)], [], 1.1, .25, .1, wd); g = gold(); tube([P(a, b, .78) for a, b in ((75, 465), (1005, 465), (1005, 1455), (75, 1455))], .04, g, True); O = C + V((-.4, 0, 0)); disc(O, 4.1, mat('vin', '#14110F', .42)); D = O + V((0, -.13, 0)); gr = mat('gr', '#2E2824', .4); [tube(ringpts(D, 1.75 + i * .105, 140, 0), .016, gr, True) for i in range(22)]; disc(D, 1.5, g, .02, .05); tube(ringpts(D, 1.36, 90, -.06), .02, M['ivory'], True)
    kit.words('8', 1036, 210, mat('num', '#3E260C', .6), M['num'], .6, .03, 500, kit.FONT['u']); j = P(960, 560, .4); lathe('piv', [(.5, 0), (.5, .2), (.3, .3), (.28, .5), (0, .55)], g, 48, loc=j + V((0, .3, 0)), rot=(pi / 2, 0, 0)); tube([j, P(965, 900, .2), P(900, 1180, .25), P(800, 1250, .35)], .07, g); block(-.16, .16, -.1, .14, -.35, .35, g, tuple(P(785, 1262, .35)), 0, .03)
    f, lf, mo = mfl(), green(), mogra(); cloud([(-30, 1680), (200, 1870), (520, 1970)], f, lf, mo, lambda t: 90, 1.5, .4); cloud([(700, -40), (940, 60), (1110, 240)], f, lf, mo, lambda t: 80, 1.5, .4); soft(3300, '#FFE6C4', 700); done('music3', '#6B5638', .5, .1, EV, 3)
def music4():
    start(**MP); ballroom(26); [chandelier(*q) for q in ((540, 300, 3, 1.5, 700), (220, 520, 14, 1.15, 350), (860, 520, 14, 1.15, 350))]; f, lf = mfl(), green()
    for s in (-1, 1):
        for y in (-1, 5, 11): lathe('std', [(.5, 0), (.5, .1), (.12, .3), (.1, 2.6), (.4, 2.9)], gold(), 32, loc=(s * 4.1, y, -7.2)); bunch((s * 4.1, y, -4.0), 1.0, f, lf, 100, .58)
    night_light(); done('music4', '#5E4A30', .55, .15, EV, 3)


# ---------- The Wedding: the ivory palace in soft beige evening light, windows lit. Ivory, beige and wine roses, gold
BLUE = [(0, '#F8E7D2'), (.36, '#F9EAD8'), (.52, '#F5E6D4'), (.74, '#EBDAC6'), (1, '#DDC8B0')]; wfl = lambda: [garden_rose('#FFF6EA', 'w', 34, 1, 2), garden_rose('#EFD9BC', 'be', 40, .85, 4), garden_rose('#8E1B33', 'r', 34, 1, 1), garden_rose('#F3D6C8', 'b', 40, .8, 3), star()]
def lit_win(): b = M['win'].node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value = rgb('#FFC27A'); b.inputs['Emission Strength'].default_value = 2.2
def blue(): sun(2.4, (9, 12, -9), '#FFE6CC'); area((-9, -15, 6), (0, 0, 0), 900, '#FFE6D0', 5)
def wedding1():
    layers.R0 = (0, 0, 1080, 1920)
    def lock(C): f, lf, mo = wfl(), green(), mogra(); disc(C + V((0, -.2, 0)), 2.1, gold()); cloud(circle(225), f, lf, mo, lambda t: 50, 1.8, -.8); disc(C + V((0, -.4, 0)), 1.6, M['ivory']); swag_flowers(f, lf, mo, 50, -.8, 48, 2, 190)
    doors('palace', stone, lambda: mat('dv', '#D8CBB8', .6, bump=.2), lambda g: flowerlet(g, 8, .42), lock, '#EAF0F4', lights=((3600, '#FFF1DE'), (900, '#FFE9E0')), cards=WHITE, wstr=.45); shutil.copy(f'{OUT}/door.png', f'{OUT}/wedding1.png')
def wedding2():
    m = start(water=('#A34A50', .85, 0, 0, 0, 0, .6, .15, 16)); lit_win(); f, lf, mo = wfl(), green(), mogra(); garden(m, f, lf, mo, 34, BLUE, (1.5, 1.0)); A = portal('palace', m, 440, 640); drape_flowers(A, 72, f, lf, mo, 78, -3, 0, .62); cloud([(20, 1320), (22, 960), (52, 640)], f, lf, mo, lambda t: 18 + 50 * t, 1.6, -3); drape_flowers(A, 72, f, lf, mo, 46, -3, .74, 1); chandelier(540, 290, -1.4, .62, 150); blue(); done('wedding2', '#F4EADC', .5, .08)
def wedding3():
    start(); face(M['ivory']); gm = flowerlet(M['ivory'], 8, .4); f, lf, mo = wfl(), green(), mogra()
    for r in range(18):
        for c in range(-1, 8):
            x, y = 60 + c * 160 + (r % 2) * 80, 40 + r * 116
            if not (abs(x - 540) < 460 and 1380 < y < 1800) and not (abs(x - 540) < 200 and 500 < y < 1010): copy(gm, P(x, y, 1.08), s=.8)
    for cx, fs, y in ((425, [f[2], f[2], f[2]], .1), (655, [f[0], f[1], f[0]], -.5)):
        n = 400; L = [(cx + 372 * sin(a) * (1 - .16 * cos(a)), 690 - 590 * cos(a)) for a in [i / n * 2 * pi for i in range(n + 1)]]; cloud(L, fs + [fs[0], f[4]], lf, mo, lambda t: 31, 1.9, y); e = P(cx, 1285, y - .2); copy(fs[0], e, (pi / 2, 0, 0), 1.7); [hang(e + V((x, .1, -.4)), 1.1 - abs(x) * .6, mo, fs[1], .5) for x in (-.45, -.15, .15, .45)]
    soft(3600); done('wedding3')
def wedding4():
    m = start(water=('#A34A50', .85, 0, 0, 0, 0, .6, .15, 16)); lit_win(); f, lf, mo = wfl(), green(), mogra(); garden(m, f, lf, mo, 40, BLUE, (1.5, 1.1)); clear_near(); mandap([f[0], f[1], f[2]], mo, -7.2, 1.2); pe = add(mesh('pe', *petal(.3, .15, .5, .3), M['ptr']), (0, 99, 0)); [copy(pe, (rnd.gauss(0, 2.6), rnd.uniform(-5, -.8), -7.15), (rnd.uniform(-.3, .3), 0, i), rnd.uniform(.7, 1.2)) for i in range(130)]; [bunch((s * 3.9, -1.2, -6.9), 1, f, lf, 120, .6) for s in (-1, 1)]; light(V((0, -.6, -3.2)), 260, '#FFD9A0', .5); blue(); done('wedding4', '#F4EADC', .5, .08)


ALL = [f'{e}{i}' for e in ('sant', 'music', 'wedding') for i in (1, 2, 3, 4)]
if __name__ == '__main__': run(globals())
