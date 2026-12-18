# Larger things shared by the scenes: harmonium and tabla, the wedding mandap
from kit import *
import kit
V = Vector


def block(x0, x1, y0, y1, z0, z1, m, o=(0, 0, 0), r=0, bev=.03):
    R = Euler((0, 0, r)).to_matrix(); b = add(mesh('bx', [R @ V((x, y, z)) + V(o) for z in (z0, z1) for x, y in ((x0, y0), (x1, y0), (x1, y1), (x0, y1))], [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], m, False))
    if bev: q = b.modifiers.new('b', 'BEVEL'); q.width = bev; q.segments = 3
    return b


def instruments(fl):
    """harmonium, tabla pair and manjira on a low cloth-covered takht: what a bhajan evening is made of"""
    Z = -6.62; wood = mat('rose', '#7A2E16', .3, coat=.7, bump=.12, bscale=3); dkw = mat('dkw', '#4A170C', .3, coat=.7, bump=.1, bscale=3); iv = mat('ivory', '#FFF3DC', .25, coat=.4); bk = mat('blackkey', '#15100E', .25, coat=.5); red = mat('cloth', '#B3243A', .8, sheen=.7, bump=.15, bscale=16); bd = add(sphere(.05, gold(), 10), (0, 99, 0))
    block(-3.3, 3.3, -1.9, 1.0, Z, Z + .42, red, bev=.08); [tube([V((-3.32, -1.93, Z + h)), V((3.32, -1.93, Z + h))], .035, gold()) for h in (.07, .36)]; sg = sprig(gold()); [copy(sg, V((-3 + i * .6, -1.93, Z + .2)), s=.3) for i in range(11)]
    z = Z + .42; o = (-1.05, -.45, 0); r = .1; R = Euler((0, 0, r)).to_matrix(); p = lambda a, b, c: R @ V((a, b, c)) + V(o)
    block(-1.75, 1.75, -.85, .55, z, z + .95, wood, o, r); block(-1.62, 1.62, .1, .5, z + .95, z + 1.2, dkw, o, r); [tube([p(*q) for q in ((-1.6, -.87, z + a), (1.6, -.87, z + a), (1.6, -.87, z + b), (-1.6, -.87, z + b))], .03, gold(), True) for a, b in ((.1, .82),)]; fw = flowerlet(gold(), 8, .42); [copy(fw, p(x, -.88, z + .46), (0, 0, r), .72) for x in (-1.05, 0, 1.05)]
    for i in range(21): x = -1.5 + i * .15; block(x - .068, x + .068, -.8, .02, z + .95, z + 1.04, iv, o, r, .012); i % 7 not in (2, 6) and block(x + .035, x + .115, -.45, .04, z + 1.03, z + 1.13, bk, o, r, .012)
    for i in range(6): lathe('stop', [(.05, 0), (.05, .16), (.1, .18), (.1, .26), (0, .3)], gold(), 20, loc=p(-1.35 + i * .54, .1, z + 1.08), rot=(pi / 2, 0, r))
    for i in range(7): a = .12 + i * .11; block(-1.6, 1.6, .5, 1.75 - i * .02, 0, .05, dkw if i % 2 else red, None or (o[0] - .05, o[1], z + 1.0), r, .01).rotation_euler = (0, 0, 0) # bellows folds
    lid = relief([[(-1.6, 0), (1.6, 0), (1.6, 1.15), (1.35, 1.5), (.7, 1.62), (0, 1.9), (-.7, 1.62), (-1.35, 1.5), (-1.6, 1.15)]], wood, .07, .03); copy(lid, p(0, .72, z + 1.02), (-.12, 0, r)); tube([p(x * .9, .6, z + 1.02 + .08 + y * .9) for x, y in ((-1.6, 0), (1.6, 0), (1.6, 1.15), (1.35, 1.5), (.7, 1.62), (0, 1.9), (-.7, 1.62), (-1.35, 1.5), (-1.6, 1.15))], .035, gold(), True); copy(fw, p(0, .58, z + 1.95), (-.1, 0, r), 1.5); [copy(sg, p(x, .58, z + 1.85), (-.1, 0, r), .85) for x in (-.95, .95)]
    for x, s, m, h in ((1.35, .62, wood, 1.22), (2.5, .78, brass(), 1.02)): # dayan and bayan
        c = V((x, -.65 if s < .7 else -.45, z + .12)); lathe('ring', [(s * .62, 0), (s * .78, .08), (s * .62, .17)], red, 40, loc=c - V((0, 0, .1))); lathe('drum', [(s * .55, 0), (s * .98, h * .35), (s * 1.02, h * .6), (s * .84, h)], m, 64, loc=c); sk = mat('skin', '#F6E7C8', .55); lathe('skin', [(s * .9, h - .1), (s * .9, h + .02), (s * .8, h + .06), (0, h + .06)], sk, 64, loc=c); lathe('syahi', [(s * .4, h + .07), (s * .34, h + .085), (0, h + .09)], bk, 48, loc=c); tube([c + V((cos(a / 48 * 2 * pi) * s * .9, sin(a / 48 * 2 * pi) * s * .9, h - .05)) for a in range(48)], .055, red, True)
        for i in range(22): a = i / 22 * 2 * pi; b = (i + .5) / 22 * 2 * pi; tube([c + V((cos(a) * s * .9, sin(a) * s * .9, h - .04)), c + V((cos(b) * s * 1.06, sin(b) * s * 1.06, h * .55)), c + V((cos(b) * s * .95, sin(b) * s * .95, h * .25)), c + V((cos(b) * s * .62, sin(b) * s * .62, .06))], .016, iv)
        if s < .7: [copy(sphere(.1, dkw, 14, (.8, .8, 1.7)), c + V((cos(i / 8 * 2 * pi) * s * 1.1, sin(i / 8 * 2 * pi) * s * 1.1, h * .5))) for i in range(8)]
    for x, t in ((.1, -.5), (.62, .45)): q = V((x, -1.62, z + .24)); lathe('manj', [(.0, .16), (.09, .15), (.13, .06), (.3, .02), (.31, 0)], gold(), 48, loc=q, rot=(1.05, t, 0)) # manjira
    tube([V((.1 + t * .52, -1.75, z + .36 + .22 * sin(t * pi))) for t in [i / 16 for i in range(17)]], .025, red); string(p(-1.6, -.75, z + 1.0), p(1.6, -.75, z + 1.0), .42, fl, .24, .36)


def mandap(rs, mo, Z=-7.05, y=.6):
    """a small flower mandap with two thrones, waiting for the couple"""
    iv = mat('ivory2', '#FFF1DC', .5, bump=.2, coat=.2); vel = mat('thr', '#A3122A', .7, sheen=1); red = mat('mcloth', '#8E0F1E', .8, sheen=.8)
    block(-3.1, 3.1, y - 1.5, y + 2.6, Z, Z + .35, iv, bev=.06); [tube([V((-3.12, y - 1.53, Z + h)), V((3.12, y - 1.53, Z + h))], .035, gold()) for h in (.06, .3)]; z = Z + .35; fw = flowerlet(gold(), 8, .42)
    for x in (-2.75, 2.75):
        for q in (y - 1.2, y + 2.2):
            lathe('pil', [(.3, 0), (.32, .12), (.2, .25), (.17, .5), (.22, .7), (.16, .9), (.15, 4.2), (.2, 4.35), (.3, 4.55), (.34, 4.7)], gold(), 36, .06, 10, (x, q, z))
            [copy(rs[(i + j) % 3], V((x + cos(i * 1.05 + j * .5) * .25, q + sin(i * 1.05 + j * .5) * .25, z + .25 + j * .24)), (pi / 2, 0, i * 1.05 + j * .5 + pi / 2), .36) for j in range(3) for i in range(6)]
            a = [V((x + cos(t * .55) * .21, q + sin(t * .55) * .21, z + 1.0 + t * .07)) for t in range(46)]; [copy(rs[(i // 2) % 2], c, (pi / 2, 0, i * 1.1 + pi / 2), .25) for i, c in enumerate(a[::2])]
    t = z + 4.75; lathe('roof', [(3.2, 0), (3.3, .1), (3.1, .22), (2.5, .5), (1.6, .95), (.8, 1.5), (.3, 1.95), (.12, 2.2), (.2, 2.35), (.06, 2.55), (.02, 3), (0, 3.05)], iv, 8 * 12, .03, 16, (0, y + .5, t), (1.02, .75, 1)); tube([V((cos(i / 64 * 2 * pi) * 3.36, y + .5 + sin(i / 64 * 2 * pi) * 2.47, t + .08)) for i in range(64)], .07, gold(), True)
    R = [(3.3, .1), (3.1, .22), (2.5, .5), (1.6, .95), (.8, 1.5), (.3, 1.95), (.12, 2.2)] # gold ribs up the roof, a bead where each one starts
    for i in range(16): q = i * pi / 8 + pi / 16; tube([V((cos(q) * a * 1.035, y + .5 + sin(q) * a * .765, t + b + .02)) for a, b in R], .035, gold())
    for a, b in ((1.6, .95), (.8, 1.5)): tube([V((cos(i / 48 * 2 * pi) * a * 1.04, y + .5 + sin(i / 48 * 2 * pi) * a * .77, t + b + .03)) for i in range(48)], .04, gold(), True)
    f = y - 1.95
    for i in range(27): x = -3.25 + i * .25; copy(rs[i % 3], V((x, y + .5 - sqrt2(x), t + .02)), (pi / 2, i, 0), .52)
    for i in range(4): x0, x1 = -2.75 + i * 1.375, -2.75 + (i + 1) * 1.375; string(V((x0, f, t - .1)), V((x1, f, t - .1)), .42, [rs[0], rs[1]], .2, .34); string(V((x0, f + .05, t - .1)), V((x1, f + .05, t - .1)), .75, [mo], .13, 1)
    for i in range(5): hang(V((-2.75 + i * 1.375, f - .05, t - .1)), 1.1 if i % 2 else 1.5, mo, rs[i % 3], .42)
    for s in (-1, 1): # thrones
        c = V((s * 1.05, y + .5, z)); block(-.72, .72, -.6, .6, .38, .78, vel, c, 0, .12); block(-.78, .78, -.64, .64, .22, .4, gold(), c, 0, .04)
        B = [(-.72, 0), (-.78, 1.3), (-.6, 1.75), (-.3, 1.9), (0, 2.25), (.3, 1.9), (.6, 1.75), (.78, 1.3), (.72, 0)]; copy(relief([B], vel, .08, .06), c + V((0, .62, .6))); tube([c + V((a, .5, .6 + b)) for a, b in B], .07, gold(), True); copy(fw, c + V((0, .46, 2.0)), s=1.1); copy(rs[0], c + V((0, .4, 2.95)), (pi / 2, 0, 0), .55)
        for q in (-1, 1): lathe('leg', [(.1, 0), (.06, .1), (.1, .3)], gold(), 16, loc=c + V((q * .66, -.55, 0))); tube([c + V((q * .78, -.6 + i * .12, .78 + .42 * sin(i / 10 * pi * .62) + .02 * i)) for i in range(11)], .075, gold()); copy(sphere(.12, gold(), 14), c + V((q * .78, -.62, .78)))


def sqrt2(x): return 2.47 * max(0, 1 - (x / 3.36) ** 2) ** .5
