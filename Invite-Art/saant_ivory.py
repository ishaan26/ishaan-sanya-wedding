# Saint: a quiet hall in faded yellow and white. Banana leaves, jasmine, one brass kalash
from five import *
leafmat, banana = K.leafmat, K.banana
SP_ = dict(ivory=('#F2EDDD', .6, 0, 0, 0, 0, 0, .1, 4)); sfl = lambda: [garden_rose('#FFFBEE', 'w', 34, 1, 1), garden_rose('#F1E0A9', 'c', 40, .85, 2), garden_rose('#F8F0D4', 'w2', 46, .75, 3), garden_rose('#E8D08E', 'g', 40, .8, 4), star()] # white, butter, pale cream, faded gold


def title():
    m = begin(); s = look(**SP_); f, lf, mo = sfl(), green(), mogra(); on('sky'); sky_(SUNUP); floors(mat('tile', '#E9E1C8', .3, coat=.3), cut=8.6); on('t1'); big = [(-2400, -2400), (3480, -2400), (3480, 2500), (-2400, 2500)]; filled(big, [arch('haveli', 540 + i * 620 - 190, 540 + i * 620 + 190, 1150, 2400) for i in (-2, -1, 0, 1, 2)], 9, .3, .05, mat('wl', '#EDE3BC', .7, bump=.1)); block(-60, 60, 22, 24, F_, -5, mat('hedge', '#7F9073', .9, bump=.9, bscale=9))
    [tube([P(a, b, 8.6) for a, b in arch('haveli', 540 + i * 620 - 205, 540 + i * 620 + 205, 1150, 2400)], .08, gold()) for i in (-1, 0, 1)]; on('music'); lathe('ped', [(1.5, 0), (1.5, .2), (1.25, .35), (1.15, 1.1), (1.35, 1.3), (1.4, 1.45), (0, 1.45)], s, 64, loc=(0, 1, F_)); kalash(V((0, 1, -5.75)), .92, leafy(leafmat(), 1, .26), f[0])
    for i in range(90): a = i / 90 * 2 * pi; [copy(f[rnd.choice((0, 1, 2, 3))], (cos(a) * r, 1 + sin(a) * r, -7.1), (rnd.uniform(-.2, .6), 0, i), .6) for r in (2.1, 2.5)]
    on('gate'); portal('mandap', s, 440, 300); on('pots'); [K.plant(e * 4.0, -1.5, F_, 1.12, e) for e in (-1, 1)]; on('toran')
    for j in range(13):
        x = 120 + j * 70
        if not 250 < x < 830: hang(P(x, 290 + 10 * (j % 2), -2.4), 2.2 + abs(j - 6) * .32, mo, f[1 + 2 * (j % 2)], .5)
    on('x'); area((0, -1, 7), (0, 9, -1), 420, '#FFF6E8', 6); sun(3, (9, 12, -11)); ready(); q, _ = scene(m, 'a', t1=False); q('t1', 't1 far floor', 35.4, .8); q('floor', 'floor far', 0, .75, floor=F_, near=12, dry=1); q('music', 'music', 27.2, 1); q('pots', 'pots', 25, .85, behind='gate'); q('gate', 'gate', 24.4, behind='floor far', without='pots toran'); q('toran', 'toran', 23.9, .9, without='gate', swing=1); pack_(m, 'a')


def eight():
    """yellow and white flowers fly in and form the 8 inside a ring of leaves"""
    m = begin(); look(**SP_); on('wall'); face(mat('sg', '#E0D5A8', .75, bump=.1, bscale=4)); f, lf, mo = sfl(), green(), mogra(); L = banana(leafmat(), 1.5, .42); [copy(L, P(540 + sin(a) * 385, 900 - cos(a) * 385, .95), (pi / 2, a, 0), 1) for a in [i / 30 * 2 * pi for i in range(30)]]; cloud(circle(385, 120, 540, 900), f, lf, mo, lambda t: 22, 1.7, .6)
    on('corner'); big = banana(leafmat(), 6.2, 1.0)
    for x, y, a in ((1300, -330, -2.2), (1330, 20, -1.9), (980, -560, -2.75), (1330, 330, -1.65), (-230, 2230, .95), (-290, 1960, 1.2), (60, 2500, .4), (-350, 1730, 1.4)): copy(big, P(x, y, -.4), (pi / 2 + .05, a, 0), rnd.uniform(.9, 1.05))
    flat(p=3600); wall_shot(m, hole=1); m['bits'] = dict(rows=rows('8', 540, 900, 540, 54, 108, (10, 6, 10, 5)), d=27); pack_(m, 'b', (540, 900))


def venue():
    """the same home, now in faded yellow, green and white"""
    m = begin(); s = look(**SP_); f = sfl(); home(s, mat('ws', '#EEE5C2', .75, bump=.2, bscale=4), '#5F7C5A', f); home_floor('#E4DCC0'); on('pots'); [(K.plant(e * 4.15, -1.6, F_, .8, e), bunch((e * 3.2, -2.8, -7), .7, f, green(), 60, .5)) for e in (-1, 1)]; on('x'); sun(); ready('#EAF0F4', .5, .05)
    q = shots_(m, 'c'); q('sky', 'wall leaf floor', 27.2, .8, solid=True); q('pots', 'pots', 24.6); pack_(m, 'c')


def close():
    """rings of leaves and white flowers open round the last words"""
    def ground(): look(**SP_); face(mat('sg2', '#E2D6A6', .75, bump=.1, bscale=4))
    layers.R0 = FULL; ending(ground, lambda: mat('dsc', '#F7F4E8', .5, coat=.15, bump=.06), [('.', 960, 40, lambda: mat('dot', '#2C4527'), 0, 'j')], '#EAF0F4', ((3400, '#FFF8EC'), (900, '#F4FFF0')), WHITE, .5)


def door():
    import openings as Op
    m = begin(); Op.OUT = OUT; on('leaf'); L = 21; W = 3.0; rib = mat('rib', '#B9CF98', .5); vein = mat('lv', '#8CB070', .5); o = P(540, 2250, 0); Op.giant('leaf', 2250, L, W, Op.ramp('bl', [(0, '#8DB070'), (.35, '#6E9455'), (1, '#54793F')], .42), vein, 2, .13, .03, .05, .62, rib=rib); ww = lambda t: W * sin(pi * min(1, t ** .62 * .97 + .03)) ** .8
    for i in range(1, 62):
        for e in (-1, 1): t = i / 64; pts = [o + V((e * ww(t) * q * .97, -(.13 * (q * q * ww(t) * .9) + .03 * L * t * t) - .035, min(t + .075 * q ** 1.4, .995) * L)) for q in (0, .25, .5, .75, 1) if ww(min(.99, t + .075 * q ** 1.4)) > ww(t) * q * .97 - .05]; len(pts) > 1 and tube(pts, .013, vein)
    look(**SP_); f, lf, mo = sfl(), green(), mogra(); on('seal'); C = P(540, 960, -.6); disc(C, 1.95, gold()); tube(ringpts(C, 1.75, 90, -.14), .05, gold(), True); copy(f[2], C + V((0, -.2, 0)), (pi / 2, 0, 0), 2.1); cloud(circle(200), f, lf, mo, lambda t: 36, 1.8, -.7); flat('#F2F8EA', .5, .05, 4200); hide('seal'); shoot(OUT, m, 'leaf', 'leaf', 26.4, .55); hide('seal', False); hide('leaf'); seal_shot(m); pack_(m, 'door')
def air():
    R = lambda i, s: up(lambda: sfl()[i], s); cells([pet('#FFFCF4'), pet('#F3E4B2', 1.6, .5), pet('#8FAE74', 1.7, .4), pet('#EBD79C', 1.6, .46), R(4, 2.5), R(0, 1.75), R(1, 1.75), pet('#5F8A48', 1.95, .4, .4, .12, 0), R(2, 1.75), pet('#7C9F63', 1.95, .42, .4, .12, 0), R(3, 1.75), pet('#F8EFCF', 1.7, .42)])


if __name__ == '__main__': go(a=title, b=eight, c=venue, d=close, door=door, petals=air)
