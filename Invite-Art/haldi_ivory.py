# Haldi: a white garden at noon. Marigold yellow with pink, orange trees in fruit
from five import *
hfl, turmeric = B1.hfl, B1.turmeric
YEL = lambda: mat('hsilk', '#EDB23C', .4, sheen=.7, bump=.04, bscale=50); PNK = lambda: mat('psilk', '#E9749C', .4, sheen=.7, bump=.04, bscale=50)


def garden_(s, f, low=0):
    """a low white arcade with the trees behind it; low: the whole of it sits further down, to leave the sky clear"""
    n = len(bpy.context.scene.collection.objects); B1.orchard(s, f)
    for o in list(bpy.context.scene.collection.objects)[n:]:
        o['L'] = 'sky' if o.name.startswith('sky') else 'old' if o.name.startswith('floor') else 'tubs' if o.location.y < 12 and abs(o.location.x) > 4 else 't1'
        if low and o['L'] == 't1': o.location.z -= low
    [bpy.data.objects.remove(o) for o in list(bpy.context.scene.collection.objects) if o.get('L') == 'old']; floors(mat('marble', '#E6DED1', .35, coat=.2, bump=.04, bscale=2))


def title():
    m = begin(); s = look(); f, lf, mo = hfl(), green(), mogra(); garden_(s, f); on('pots'); urli((0, -.6, F_), f, .92)
    for e in (-1, 1): o = V((e * 3.5, -2.4, F_)); lathe('bowl', [(0, 0), (.4, 0), (.45, .08), (.8, .42), (.95, .75), (.9, .78), (.7, .6), (0, .62)], brass(), 64, loc=o); lathe('hal', [(.86, .7), (.6, .92), (.25, 1.06), (0, 1.1)], turmeric(), 48, loc=o)
    on('gate'); A = portal('palace', s, 440, 640); on('roses'); drape_flowers(A, 72, f, lf, mo, 66, -3, 0, .64); on('toran'); strands([(x, n) for x, n in ((135, 6), (175, 4.6), (215, 3.2), (945, 6), (905, 4.6), (865, 3.2))], toparch(A), mo, f, -2.2); on('x'); sun(); ready()
    q, _ = scene(m, 'a'); q('floor', 'floor far', 0, .75, floor=F_, near=12, dry=1); q('lot2', 'tubs', 32); q('pots', 'pots', 26); q('gate', 'gate', 24.4, behind='floor far', without='pots toran'); q('toran', 'toran', 23.9, .9, without='gate', swing=1); q('roses', 'roses', 23.4, .85, behind='gate'); pack_(m, 'a')


def five_():
    """marigolds settle one by one into a 5"""
    m = begin(); look(); on('wall'); face(mat('mrb', '#EFE9DD', .4, coat=.3, bump=.05, bscale=2)); f, lf, mo = hfl(), green(), mogra(); C = P(540, 960, 1.05); tube(ringpts(C, 4.5, 160, 0), .04, gold(), True); cloud(circle(405, 120), [f[1], f[3], f[1], f[1], f[4]], lf, mo, lambda t: 24, 1.7, .7)
    for px, py, r in ((130, 1560, 1.25), (950, 360, 1.1)): c = P(px, py, .9); lathe('bw', [(0, .1), (r * .8, .1), (r, .55), (r * 1.05, .5), (r * .9, -.1)], brass(), 80, loc=c, rot=(pi / 2, 0, 0)); lathe('pw', [(r * .86, .2), (r * .5, .5), (0, .6)], turmeric(), 64, loc=c, rot=(pi / 2, 0, 0))
    corners(f, lf, mo, [(1270, 1500), (1170, 1680), (1060, 1900), (860, 2050), (620, 2200), (560, 2560)], [(-190, 560), (-100, 330), (10, 130), (200, -40), (460, -160), (640, -330), (680, -640)], 95); flat(); wall_shot(m); m['bits'] = dict(rows=rows('5', 540, 960, 540, 60, 116, (5, 5, 8)), d=26.75); pack_(m, 'b')


def venue():
    """a shaded seat under strings of marigolds, waiting in the garden"""
    m = begin(); s = look(); f, lf, mo = hfl(), green(), mogra(); garden_(s, f, 2.0); on('mandap'); z = F_; ys = mat('hs2', '#F2C661', .6, sheen=.6, bump=.05, bscale=40); pk = mat('hs3', '#EC7FA4', .6, sheen=.6, bump=.05, bscale=40); iv = mat('lin', '#FBF3E4', .8, sheen=.4, bump=.08, bscale=30); H = 7.0
    block(-3.3, 3.3, -1.2, 2.2, z, z + .7, mat('wd', '#A9825A', .5, coat=.2, bump=.2), bev=.05); block(-3.2, 3.2, -1.1, 2.1, z + .7, z + 1.15, iv, bev=.16); [lathe('bol', [(0, -1), (.4, -1), (.5, -.85), (.5, .85), (.4, 1), (0, 1)], ys, 40, loc=(x, 1.3, z + 1.65), rot=(0, pi / 2, 0)) for x in (-1.9, 1.9)]; [block(x - .5, x + .5, 1.0, 1.35, z + 1.2, z + 2.2, c, bev=.15) for x, c in ((-.6, pk), (.6, iv))]
    [lathe('pl', [(.16, 0), (.1, .2), (.09, H - .2), (.16, H)], gold(), 20, loc=(x, y, z)) for x in (-3.5, 3.5) for y in (-1.3, 2.3)]; n = 40
    for x0, x1 in ((-3.5, 0), (0, 3.5)): add(mesh('can', [(x0 + (x1 - x0) * i / n, y, z + H - .8 * sin(pi * i / n)) for y in (-1.3, 2.3) for i in range(n + 1)], [(i, i + 1, i + n + 2, i + n + 1) for i in range(n)], pk)); string(V((x0, -1.4, z + H)), V((x1, -1.4, z + H)), 1.0, [f[0], f[1], f[3]], .3, .62)
    for x in (-3.5, 0, 3.5): [hang(V((x + d, -1.45, z + H)), n_, mo, f[0], .55) for d, n_ in ((-.16, 3.0), (.16, 2.3))]
    on('bank'); [urli((e * 3.9, -3, z), f, .36, 120) for e in (-1, 1)]; on('floor'); pe = add(mesh('pe', *petal(.3, .15, .5, .3), mat('pty', '#F0B02E', .6, sss=.3)), (0, 99, 0)); [copy(pe, (rnd.gauss(0, 2.4), rnd.uniform(-6.5, -1.6), F_ + .05), (rnd.uniform(-.3, .3), 0, i), rnd.uniform(.7, 1.2)) for i in range(110)]
    on('x'); sun(); ready(); q, _ = scene(m, 'c'); q('floor', 'floor far', 0, .75, floor=F_, near=12, dry=1); q('lot2', 'tubs', 32); q('mandap', 'mandap', 27.2, .95); q('bank', 'bank', 24.2, .9); pack_(m, 'c')


def tied(side, x0, x1, m, gather, folds, y): return drape(x0, x1, -700, 2700, y, m, folds, .24, gather, side)
def close():
    """the yellow and pink curtains come back to frame the last words"""
    m = begin(); s = look(); f, lf, mo = hfl(), green(), mogra(); on('bg'); face(mat('wall2', '#F4EAD6', .8, bump=.08, bscale=4), 2.2); gm = flowerlet(mat('gm', '#EBDCC0', .7), 8, .4); [copy(gm, P(60 + c * 160 + (r % 2) * 80, 40 + r * 116, 2.05), s=.85) for r in range(-6, 24) for c in range(-2, 9) if not (abs(-480 + c * 160 + (r % 2) * 80) < 370 and 330 < 40 + r * 116 < 1330)]
    on('disc'); [tied(e, *(X if e > 0 else (1080 - X[1], 1080 - X[0])), c, .62, n, y) for e in (-1, 1) for X, c, n, y in (((-330, 470), PNK(), 8, 1.0), ((-330, 390), YEL(), 8, .2))]
    for e in (-1, 1): x = 540 + e * 470; cloud([(x - 90, 1190), (x, 1225), (x + 90, 1190)], f, lf, mo, lambda t: 40, 1.8, -.9)
    drape(-330, 1410, -900, 190, -.3, PNK(), 18, .16); swag_flowers(f, lf, mo, 90, -1.1, 50, 3, 95); on('toran'); [hang(P(x, -700, -2), z, mo, f[(0, 3, 1)[i % 3]], .55) for i, (x, z) in enumerate(((285, 11.6), (345, 10.4), (735, 10.4), (795, 11.6)))]
    flat('#FFF3DE', .5, .05, 3500); q = shots_(m, 'd'); q('bg', 'bg', 28.4, .7, solid=True); q('toran', 'toran', 27.5, .8, swing=1); q('disc', 'disc', 25.8, .85); pack_(m, 'd')


def door():
    """half of each curtain; the site draws both sides. The wreath, the border of flowers and the pink silk behind are separate"""
    m = begin(); look(); on('velvet'); drape(-420, 640, -700, 2700, 0, YEL(), 8, .5); on('under'); drape(-420, 640, -700, 2700, 0, PNK(), 9, .5); g = gold(); on('velvet'); fw = flowerlet(g, 8, .3); [copy(fw, P(60 + c * 150 - (r % 2) * 75, -600 + r * 130, -.75), s=.7) for r in range(26) for c in range(-3, 4)]; [tube([P(x, -700 + i * 170, -.62) for i in range(21)], .045, g) for x in (604, 626)]
    f, lf, mo = hfl(), green(), mogra(); on('seal'); C = P(540, 960, -.6); disc(C, 1.95, g); disc(C, 1.62, mat('ivory'), -.1); tube(ringpts(C, 1.62, 90, -.24), .05, g, True); copy(f[0], C + V((0, -.3, 0)), (pi / 2, 0, 0), 2.3); bd = add(sphere(.06, g, 12), (0, 99, 0)); [copy(bd, p) for p in ringpts(C, 1.42, 40, -.22)]; cloud(circle(205), f, lf, mo, lambda t: 32, 1.8, -.7)
    on('swag'); swag_flowers(f, lf, mo, 60, -.8, 50, 3, 95); cloud([(-220, 30), (1300, 30)], f, lf, mo, lambda t: 40, 1.2, -.6); flat('#FFF1DC', .5, .05, 4000); A = ('velvet', 'under', 'seal', 'swag')
    for n in A:
        [hide(t, t != n) for t in A]; shoot(OUT, m, n, n, 26.4, .95 if n == 'seal' else .8)
    pack_(m, 'door')
def air():
    R = lambda i, s: up(lambda: hfl()[i], s); cells([pet('#F2B033'), pet('#F7C9D6', 1.6, .5), pet('#FBD98A', 1.7, .44), pet('#E0608E', 1.6, .46), R(4, 2.5), R(0, 1.75), R(1, 1.75), R(3, 1.75), R(2, 1.75), pet('#7E9270', 1.8, .4, .4, .15, 0), R(0, 1.6), R(1, 1.6)])


if __name__ == '__main__': go(a=title, b=five_, c=venue, d=close, door=door, petals=air)
