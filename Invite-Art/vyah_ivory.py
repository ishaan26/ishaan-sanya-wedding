# Vyah Hath: a haveli courtyard in the morning. Orange plaster, beige, a touch of red, brass
from five import *
vfl = B1.vfl


def title():
    m = begin(); s = look(**B1.VP); on('sky'); sky_(SUNUP); floors(mat('tile', '#E3C9A6', .6, bump=.15, bscale=3)); on('t1'); B1.court_wall(B1.CLAY(), 13, 870); f, lf, mo = vfl(), green(), mogra()
    on('gate'); A = portal('haveli', s, 440, 560); on('roses'); drape_flowers(A, 70, f, lf, mo, 85, -3, 0, .62); cloud([(30, 1250), (40, 900), (70, 560)], f, lf, mo, lambda t: 30 + 35 * t, 1.5, -3)
    on('pots'); [K.pot(x, y, F_, q) for x, y, q in ((-3.5, -1, 1.25), (-2.2, -1.9, .85), (3.5, -1, 1.1))]; bunch((-3.5, -1, -4.9), .95, f, lf, 90, .55); bunch((3.5, -1, -5.2), .85, f, lf, 80, .5)
    lathe('parat', [(0, .1), (1.2, .1), (1.5, .3), (1.55, .34), (1.5, .36), (1.2, .18)], brass(), 64, loc=(1.1, -2, F_)); L = B1.laddoo(.3); [copy(L, (1.1 + cos(i * 1.05) * .68 * (i < 6), -2 + sin(i * 1.05) * .68 * (i < 6), -6.8)) for i in range(7)]; [copy(L, (1.1 + cos(i * 2.1) * .33, -2 + sin(i * 2.1) * .33, -6.38)) for i in range(3)]
    on('toran'); strands([(905, 2.6), (940, 3.6)], toparch(A), mo, f, -2.5); on('x'); sun(); ready('#EAF0F4', .5, .05)
    q, _ = scene(m, 'a'); q('floor', 'floor far', 0, .75, floor=F_, near=12, dry=1); q('pots', 'pots', 25.2, behind='gate'); q('gate', 'gate', 24.4, behind='floor far', without='pots toran'); q('toran', 'toran', 23.9, .9, without='gate', swing=1); q('roses', 'roses', 23.4, .85, behind='gate'); pack_(m, 'a')


def plate():
    """the laddoos roll onto the thali and make a 3"""
    m = begin(); look(**B1.VP); on('wall'); face(mat('table', '#EAD8C5', .7, bump=.15, bscale=3)); C = P(540, 960, .7); lathe('pt', [(0, 0), (3.7, 0), (4.1, .25), (4.35, .55), (4.42, .52), (4.3, .1), (4.1, -.1)], brass(), 140, loc=C + V((0, .2, 0)), rot=(pi / 2, 0, 0)); [tube(ringpts(C, r, 120, .16), .03, gold(), True) for r in (3.6, 3.45)]
    f, lf, mo = vfl(), green(), mogra(); corners(f, lf, mo, LOW, HIGH); flat(); wall_shot(m)
    s = .9; m['bits'] = dict(rows=[[round(540 + (x - 525) * s, 1), round(960 + (y - 615) * s, 1), z * s, c, t] for x, y, z, c, t in three()], d=26.75); pack_(m, 'b')


def venue():
    """the front door at home; the invite opens its two leaves and goes in"""
    m = begin(); s = look(**B1.VP); f = vfl(); lf, mo = home(s, B1.CLAY(), '#7C3022', f); cloud([(-170, -300), (-60, 60), (40, 170), (20, 480), (-10, 800)], f, lf, mo, lambda t: 80 * (1 - t * .75), 1.5, 0); home_floor('#DCCBB6')
    on('pots'); [(K.pot(e * 3.95, -2, F_, 1.1), bunch((e * 3.95, -2, -5.1), .95, f, lf, 100, .55)) for e in (-1, 1)]; on('x'); sun(); ready('#EAF0F4', .5, .05); q = shots_(m, 'c'); q('floor', 'floor', 0, .75, floor=F_, near=12, dry=1); q('leaf', 'leaf', 27.5, .95, behind='floor'); q('wall', 'wall', 26.9, .8, behind='floor'); q('pots', 'pots', 24.4); pack_(m, 'c')


def cloth_(y): # beads of gold thread along a hem
    b = add(sphere(.06, gold(), 10), (0, 99, 0)); return lambda pts: [copy(b, p) for p in pts]
def close():
    """a beige silk panel on two cords, swaying a little, with the last words on it"""
    m = begin(); s = look(**B1.VP); f, lf, mo = vfl(), green(), mogra(); on('bg'); face(B1.CLAY(), 1.6); fw = flowerlet(s, 8, .4); [copy(fw, P(60 + c * 160 + (r % 2) * 80, 40 + r * 116, 1.45), s=.8) for r in range(-6, 24) for c in range(-2, 9)]
    on('disc'); X0, X1, Y0, Y1 = 130, 950, 470, 1400; n = 6; w = (X1 - X0) / n; hem = [(X1 - i * w / 14, Y1 + 62 * abs(sin(i / 14 * pi))) for i in range(14 * n + 1)]; filled([(X0, Y0), (X1, Y0)] + hem, [], .35, .03, .03, mat('panel', '#F6E9D3', .75, sheen=.6, bump=.06, bscale=40))
    tube([P(a, b, .28) for a, b in hem], .05, gold()); tube([P(a, b, .28) for a, b in ((X0 + 26, Y0 + 50), (X1 - 26, Y0 + 50), (X1 - 26, Y1 - 10), (X0 + 26, Y1 - 10))], .028, gold(), True); tube([P(X0 - 50, Y0, .1), P(X1 + 50, Y0, .1)], .13, gold()); [copy(sphere(.2, gold(), 18), P(x, Y0, .1)) for x in (X0 - 60, X1 + 60)]
    for e in (-1, 1): tube([P(540 + e * 330, Y0, .1), P(540 + e * 330, -900, .1)], .04, gold())
    for i in range(n): x = X0 + (i + .5) * w; hang(P(x, Y1 + 58, .25), .7, mo, f[i % 3], .42)
    cloud([(X0 - 40, Y0 + 60), (X0 + 60, Y0 - 10), (400, Y0 - 30), (560, Y0 - 12)], f, lf, mo, lambda t: 14 + 56 * sin(pi * min(1, t * .9 + .1)), 1.6, -.3); cloud([(760, Y0 - 14), (900, Y0 - 12), (X1 + 40, Y0 + 50)], f, lf, mo, lambda t: 14 + 34 * sin(pi * t), 1.6, -.3)
    on('toran'); [hang(P(x, -700, -1.6), z, mo, f[i % 3], .55) for i, (x, z) in enumerate(((-100, 15), (-20, 13.6), (55, 11.6), (1025, 11.2), (1100, 13.4), (1180, 15)))]; flat('#FFF1E0', .45, .05, 3600); q = shots_(m, 'd'); q('bg', 'bg', 27.8, .7, solid=True); q('disc', 'disc', 26.6, .9); q('toran', 'toran', 24.8, .8, swing=1); pack_(m, 'd')


def door():
    """orange silk, sewn with gold flowers; the wreath and the flower border are separate so the silk can lift behind them"""
    m = begin(); look(**B1.VP); on('door'); drape(-420, 1500, -700, 2700, 0, mat('silk', '#D98445', .42, sheen=.6, bump=.05, bscale=60), 15, .2); g = gold(); fw = flowerlet(g, 8, .3)
    [copy(fw, P(540 + (c - 5.5) * 141 + (r % 2) * 70, 60 + r * 118, -.42), s=.62) for r in range(-6, 22) for c in range(13)]; [tube([P(x, y, -.4) for x in (-400, 1480)], .04, g) for y in (2375, 2405, 2450)]
    f, lf, mo = vfl(), green(), mogra(); on('seal'); C = P(540, 960, -.6); disc(C, 1.95, g); disc(C, 1.62, mat('ivory'), -.1); tube(ringpts(C, 1.62, 90, -.24), .05, g, True); sg = sprig(g); copy(flowerlet(g, 8, .5), C + V((0, -.24, 0)), s=1.1); [copy(sg, C + V((cos(a) * 1.02, -.24, sin(a) * 1.02)), (0, pi / 2 - a, 0), .78) for a in [i / 8 * 2 * pi for i in range(8)]]; cloud(circle(205), f, lf, mo, lambda t: 32, 1.8, -.7)
    on('swag'); swag_flowers(f, lf, mo, 60, -.8, 48, 3, 90); cloud([(-220, 40), (1300, 40)], f, lf, mo, lambda t: 40, 1.2, -.6); flat(p=4200); hide('seal'); hide('swag'); shoot(OUT, m, 'door', 'door', 26.4, .85, solid=True); hide('seal', False); seal_shot(m); hide('seal'); hide('swag', False); shoot(OUT, m, 'swag', 'swag', 26.4, .85); pack_(m, 'door')
def air():
    R = lambda i, s: up(lambda: vfl()[i], s); L = lambda: B1.laddoo(.8); cells([pet('#E8823A'), pet('#F6CFA2', 1.6, .5), pet('#FFF4E8', 1.7, .44), pet('#BF3528', 1.6, .46), R(4, 2.5), R(0, 1.75), up(L, 1.12), up(L, 1.12, 1), R(3, 1.75), pet('#7E9270', 1.8, .4, .4, .15, 0), R(1, 1.75), R(2, 1.75)])


if __name__ == '__main__': go(a=title, b=plate, c=venue, d=close, door=door, petals=air)
