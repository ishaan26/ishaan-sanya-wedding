# python saant_site.py <out> [parts or all] [samples] : Sant, a white morning mandap, the havan, flowers that become a rangoli
from series import *
DEEP = lambda: ink('#8F1D0F'); RUST = lambda: ink('#A8321C', 'ink2')
FZ = -7.1


def morning(): on('sky'); sky([(0, '#FFF1CC'), (.45, '#FFF7E0'), (.7, '#D6EBCB'), (1, '#8FC3A8')], 40, 1.1)
def marble(): plane(FZ, mat('marble', '#FBF1DD', .25, coat=.5, bump=.04, bscale=2), -14, 40)
def kit_(): return marigold('#F59A12', 'a'), marigold('#FFFDF2', 'w'), marigold('#D93A1C', 'r'), mogra(), leafy(mat('mango', '#2F7030', .42, vary=.28, coat=.25), .95, .17)
def gates():
    wh = mat('plaster', '#FFF6E3', .8, bump=.3, bscale=5); gr = mat('sage', '#8FB07A', .75, bump=.3, bscale=5); on('gateb'); gate('mandap', 128, 952, 380, 4, gr, None, 3, mm=wh); on('gate'); gate('mandap', 60, 1020, 330, 0, wh, sprig(mat('sageraise', '#7FA06A', .7)), 3, pitch=150, mm=gr)
def toran(a, w, r, mo, lf):
    on('toran')
    for x0, x1 in ((-430, -40), (-40, 350), (350, 730), (730, 1120), (1120, 1500)):
        p0, p1 = P(x0, 46, -1.4), P(x1, 46, -1.4)
        for i in range(15): t = i / 14; q = p0.lerp(p1, t) - V((0, 0, .55 * 4 * t * (1 - t))); copy(lf, q, (pi + rnd.uniform(-.3, -.05), 0, rnd.uniform(-.35, .35)), 1.5); copy(lf, q + V((.1, .12, .05)), (pi - .25, 0, rnd.uniform(-.5, .5)), 1.25)
        string(p0, p1, .55, [r, w, a], .36, .62)
    for px in (-40, 350, 730, 1120): hang(P(px, -690, -1.4), 7.3, mo, a, .5); copy(r, P(px, 46, -1.7), (pi / 2, 0, 0), 1.0)
def day(): area((-13, -15, 16), (0, 2, -2), 2300, '#FFF0CE', 6); area((11, -14, 6), (0, 2, -3), 700, '#DFF2E6', 9); area((0, 24, 16), (0, 2, -7), 2200, '#FFEBB5', 6)
def post(x, y):
    bl = mat('banana', '#4E9A37', .4, vary=.2, coat=.25, sss=.1); ver = mat('roli', '#C5301D', .5, coat=.3); lathe('stem', [(.42, 0), (.4, 2), (.36, 6), (.3, 11)], mat('stem', '#A8C46A', .5, bump=.4, bscale=2, coat=.2), 32, loc=(x, y, FZ))
    for i in range(7): v, f = petal(4.6, .78, .5, -.32, n=16, r=8, ruffle=.15, tip=.8); a = i / 7 * 2 * pi + x; add(mesh('bl', v, f, bl), (x, y, 3.1 + (i % 3) * .3), (.95 + (i % 2) * .25, 0, a))
    for j in range(9): tube([V((x + cos(i / 24 * 2 * pi) * .47, y + sin(i / 24 * 2 * pi) * .47, -6.2 + j * 1.05 + i / 24 * 1.05)) for i in range(25)], .05, ver)


def title():
    m = begin(); morning(); add(sphere(2.2, mat('sun', '#FFF0B8', 1, emit=2.2), 48), P(540, 500, 38), s=1.5); on('floor'); marble(); a, w, r, mo, lf = kit_()
    for tag, y, c, n, s, b in (('sky', 34, '#B9D8AE', 900, 2.0, 1272), ('t1', 29, '#8DBB86', 900, 1.7, 1300), ('t2', 24, '#5F9A62', 700, 1.35, 1335)):
        on(tag); o = leafy(mat('tr' + c, c, .8, emit=.22, vary=.25), 1, .3); tr = [(-160 + i * 160 + rnd.uniform(-40, 40), rnd.uniform(1040, 1180), rnd.uniform(90, 160)) for i in range(9)]
        for i in range(n): tx, ty, q0 = tr[i % 9]; t, q = rnd.uniform(0, 6.28), q0 * rnd.random() ** .5; copy(o, P(tx + cos(t) * q, ty + sin(t) * q * .75, y + rnd.uniform(-1.5, 1.5)), (rnd.uniform(0, 3), rnd.uniform(0, 3), rnd.uniform(0, 6)), s * rnd.uniform(.7, 1.2))
        for i in range(n // 2): copy(o, P(rnd.uniform(-200, 1280), b - rnd.random() ** 2 * 90, y + rnd.uniform(-1, 1)), (rnd.uniform(0, 3), rnd.uniform(0, 3), rnd.uniform(0, 6)), s * rnd.uniform(.7, 1.1))
    for tag, x, y, py in (('lot2', 4.9, 9, 380), ('canopy', 4.15, 3, 330)): on(tag); [post(s * x, y) for s in (-1, 1)]; string(P(165, py, y), P(540, py - 10, y), .9, [a, w], .36, .8); string(P(540, py - 10, y), P(915, py, y), .9, [a, w], .36, .8)
    on('music'); br = mat('brick', '#B4512F', .85, bump=.6, bscale=7); wp = mat('paste', '#FFF8E8', .8); o = V((0, 1.2, FZ)); tri = relief([[(-.12, -.1), (.12, -.1), (0, .13)]], wp)
    for i, (W, h) in enumerate(((2.5, .42), (2.05, .84), (1.6, 1.26))):
        z0 = h - .42; v = [(p * W, q * W, z) for z in (z0, h) for p, q in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; add(mesh('kund', v, [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 6, 7)], br, False), o); tube([o + V((p * W, q * W, h)) for p, q in ((-1, -1), (1, -1), (1, 1), (-1, 1))], .06, wp, True); nn = 13 - i * 2; [copy(tri, o + V(((j - (nn - 1) / 2) * W * 1.8 / nn, -W - .04, h - .2)), s=1.1) for j in range(nn)]
    for i in range(8): t = i * .8; tube([o + V((cos(t) * 1.1, sin(t) * 1.1, 1.3)), o + V((-cos(t) * .35, -sin(t) * .35, 1.75))], .11, mat('log', '#4A2A18', .9, bump=.6))
    for i in range(9): t = i * 2.4; q = .17 * i ** .72; h = 2.5 - q * 1.25 + rnd.uniform(-.2, .25); flame(o + V((cos(t) * q * 1.3, sin(t) * q * .6 - .1, 1.25)), h, 9)
    on('floor')
    for i in range(80): t = rnd.uniform(0, 2 * pi); q = rnd.uniform(3, 4.5); copy((a, w, r)[i % 3], o + V((cos(t) * q, sin(t) * q * .8, .1)), (rnd.uniform(-.4, .4), 0, rnd.uniform(0, 6)), rnd.uniform(.4, .62))
    toran(a, w, r, mo, lf)
    on('words'); say('You are invited to', 580, 46, DEEP(), y=-.7, f='j'); say('Saint', 815, 290, DEEP(), y=-.7)
    on('x'); day(); setup(SM, '#FFF8E8', .6); q = shots(m, 'a'); q('sky', 'sky floor', 36, .6, solid=True, hole=1); q('t1', 't1', 35.6, .6, cut=1); q('t2', 't2', 35.2, .6, cut=1); q('floor', 'floor', 0, .75, floor=FZ, dry=1, near=12, cut=1); q('lot2', 'lot2', 34.4, .7, cut=1); q('canopy', 'canopy', 29.4, .75)
    q('music', 'music', 28.6, .9); q('toran', 'toran', 25, swing=1); q('words', 'words', 25.7, 1.1); m['mid'] = [540, 960]; flames(m, 'a'); end(m, 'a')


def rangoli():
    """flowers offered to the fire settle into a rangoli on marble, the date in the middle"""
    m = begin(); on('wall'); filled(RECT, [], 1.2, .1, 0, mat('marble', '#FBF1DF', .3, coat=.4, bump=.05, bscale=2)); br = mat('inlay', '#C9A24E', .3, 1); C = (540, 800); ctr = P(*C, .85); on('disc'); [tube([P(*C, 1.06) + V((cos(t / 160 * 2 * pi) * R, 0, sin(t / 160 * 2 * pi) * R)) for t in range(160)], .035, br, True) for R in (4.75, 2.62)]
    bits = []; px = lambda R, t: [round(540 + cos(t) * R * 100 / kit.k(.85), 1), round(800 - sin(t) * R * 100 / kit.k(.85), 1)]
    def ring(c, R, n, s, off=0): [bits.append([*px(R, (i + off) / n * 2 * pi), s, c, round(rnd.uniform(0, 6), 2)]) for i in range(n)]
    def rays(c, R, n, s, off=0): [bits.append([*px(R, t), s, c, round(t - pi / 2, 2)]) for t in [(i + off) / n * 2 * pi for i in range(n)]]
    rays(9, 4.82, 48, 100); rays(11, 4.95, 12, 150, .5); ring(10, 2.85, 34, 56); ring(6, 3.2, 40, 56); ring(5, 3.55, 44, 58)
    for i in range(12):
        t = i / 12 * 2 * pi; x, y = px(4.02, t)
        for j in range(9): b = j / 9 * 2 * pi; bits.append([round(x + cos(b) * 42, 1), round(y - sin(b) * 42, 1), 42, 6 if i % 2 else 5, round(b, 2)])
        bits.append([x, y, 112, 4 if i % 2 else 10, i])
    m['bits'] = dict(rows=bits, d=27)
    on('date'); say('8', 830, 360, DEEP(), gold(), .94); say('February', 940, 112, DEEP(), None, .94); say('Monday', 996, 40, DEEP(), None, .94, 'j'); on('time'); say('10:30 AM onwards', 1500, 108, DEEP(), None, .94); say('At home', 1618, 88, DEEP(), None, .94); say('House no. 1155, Sector 7, Panchkula', 1688, 42, DEEP(), None, .94, 'j')
    on('ask'); c = P(540, 688, .6); bk = mat('brick', '#B4512F', .85, bump=.5, bscale=7); wp = mat('paste', '#FFF8E8', .8)
    for i, W in enumerate((1.15, .86, .58)): filled([(540 + a * W * 100, 688 + b * W * 100) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], [], .7 - i * .2, .1, .02, bk if i < 2 else mat('ash', '#2A1712', .9, bump=.5)); tube([P(540 + a * W * 100, 688 + b * W * 100, .58 - i * .2) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], .04, wp, True)
    for x, y, h in ((0, .42, 1.5), (-.32, .4, 1.0), (.32, .4, 1.05), (-.14, .46, .8), (.15, .46, .75)): flame(c + V((x, -.6, -y)), h, 5)
    say('Offer', 916, 92, RUST(), None, .6); say('a flower', 1000, 88, DEEP(), None, .6)
    on('corner'); F = dict(o=marigold('#EE6A10', 'o'), w=marigold('#FFFBEF', 'w'), y=marigold('#F7B21A', 'y'), r=rose('#B3122B', 'r'), p=lotus('#E8709E', 'p')); lb = leafy(mat('ban', '#5FA33E', .42, vary=.2, coat=.25), 1.5, .3)
    for s in (-1, 1):
        for cy in (10, 1915):
            c0 = P(540 + s * 560, cy, .5); [copy(lb, c0, (pi / 2 - .3, i / 13 * 2 * pi, 0), 1.35) for i in range(13)]
            for R, n, o, q in ((1.35, 22, 'o', .55), (.95, 16, 'w', .52), (.55, 9, 'r', .55)): [copy(F[o], p, (pi / 2, i, 0), q) for i, p in enumerate(ringpts(c0, R, n, -.15))]
            copy(F['p'], c0 + V((0, -.2, 0)), (pi / 2, 0, 0), .5)
    on('toran'); string(P(120, 30, .3), P(960, 30, .3), .9, [F['o'], F['w'], F['y']], .36, .62); [hang(P(x, -690, .3), 7.6 + abs(x - 540) / 300, mogra(), F['o'], .5) for x in (190, 330, 750, 890)]
    on('x'); area((-14, -10, 13), (0, 0, 0), 4300, '#FFEBC8', 2); area((11, -14, 0), (0, 0, 0), 1300, '#FFF6EA', 8); setup(SM, '#FFF8E8', .62); q = shots(m, 'b'); hide('ask'); q('wall0', 'wall', 27.6, .6, solid=True, hole=1); q('disc0', 'disc', 27.4, .8, hole=1)
    q('date', 'date', 26.6, 1.1); q('time', 'time', 27.2, 1.1); hide('ask', False); q('ask', 'ask', 26.5, 1); q('corner', 'corner', 26); q('toran', 'toran', 25.8, swing=1); m['mid'] = [540, 800]; flames(m, 'b'); end(m, 'b')


def venue():
    m = begin(); morning(); on('floor'); marble(); a, w, r, mo, lf = kit_(); o = V((0, -2.6, FZ + .08)); F = [a, w, r]
    for R, n, i, s in ((2.0, 42, 0, .5), (1.6, 34, 2, .46), (1.2, 24, 1, .46), (.8, 16, 0, .46), (.4, 8, 2, .46)): [copy(F[i], o + V((cos(j / n * 2 * pi) * R, sin(j / n * 2 * pi) * R, 0)), (0, 0, j), s) for j in range(n)]
    [copy(lf, o + V((cos(j / 30 * 2 * pi) * 2.1, sin(j / 30 * 2 * pi) * 2.1, 0)), (.25, 0, j / 30 * 2 * pi - pi / 2), .9) for j in range(30)]
    on('t1'); trees(27, '#A9CF9E', 260, 1.5, ((60, 1285, 125), (300, 1285, 95), (780, 1285, 100), (1020, 1285, 130), (-100, 1290, 110), (1180, 1295, 110)), 1300); on('t2'); trees(12, '#5F9A62', 280, .9, ((170, 1290, 100), (920, 1290, 100)), 1440)
    on('lot1'); home(5, 1557, mat('hw', '#FFF4DE', .8, bump=.2, bscale=5), mat('ht', '#7FA06A', .65, bump=.2), mat('hd', '#8F2A18', .5, bump=.2), [a, w], mo)
    on('canopy'); [post(s * 4.6, 3) for s in (-1, 1)]; toran(a, w, r, mo, lf)
    on('words'); say('at', 520, 46, DEEP(), f='j'); say('Home', 690, 216, RUST()); say('House no. 1155, Sector 7, Panchkula', 772, 44, DEEP(), f='j')
    on('x'); day(); setup(SM, '#FFF8E8', .6); q = shots(m, 'c'); q('sky', 'sky floor', 36, .6, solid=True, hole=1); q('t1', 't1', 35.4, .7, cut=1); q('floor', 'floor', 0, .75, floor=FZ, dry=1, near=12, cut=1); q('t2', 't2', 35, cut=1); q('lot1', 'lot1', 31.4, 1.1, cut=1); q('canopy', 'canopy', 29.4)
    q('toran', 'toran', 25, swing=1); q('words', 'words', 25.6, 1.1); m['mid'] = [540, 900]; end(m, 'c')


def lock(C):
    plate(C); lf = leafy(mat('mango', '#2F7030', .42, vary=.2, coat=.25), 1, .24)
    for R, n, s, o in ((.75, 14, 1.15, 0), (.5, 14, 1.0, .5)): [copy(lf, C + V((cos(t) * R, -.34 - o * .15, sin(t) * R)), (pi / 2 - .22, pi / 2 - t, 0), s) for t in [(i + o) / n * 2 * pi for i in range(n)]]
    [copy(marigold('#FFFDF2', 'w') if i == 0 and 0 else M.setdefault('_lw', marigold('#FFFDF2', 'w')), p, (pi / 2, i, 0), .5) for i, p in enumerate(ringpts(C, .78, 12, -.75))]; copy(marigold('#D93A1C', 'r'), C + V((0, -.8, 0)), (pi / 2, 0, 0), 1.35)
def ground():
    filled(RECT, [], 1.2, .1, 0, mat('marbg', '#DCE8CC', .5, coat=.3, bump=.1, bscale=3)); s = sprig(mat('sg', '#A9C295', .6)); [copy(s, P(540 + (c - 7) * 130 + (r % 2) * 65, -600 + r * 108, 1.05), s=.8) for r in range(30) for c in range(15)]


if __name__ == '__main__':
    w = lambda: ink('#FFF1CF', 'iw', .7); J = [('Join us for', 742, 44, w, 0, 'j'), ('Saint', 880, 176, lambda: ink('#FFC85E', 'iy', .55), 1, 'u'), ('At home', 990, 96, w, 0, 'u'), ('8 February 2027', 1090, 78, w, 0, 'u'), ('10:30 AM onwards', 1168, 46, w, 0, 'j')]
    run(dict(a=title, b=rangoli, c=venue, d=lambda: ending(ground, lambda: mat('dg', '#2C5A3A', .45, coat=.5, bump=.12), J, '#FFF8E8', wstr=.55), door=lambda: doors('mandap', lambda: mat('dw', '#F7EBD3', .6, bump=.3, bscale=6), lambda: mat('dsg', '#86A872', .65, bump=.3), sprig, lock, '#FFF8E8', lights=((3300, '#FFF0D6'), (900, '#E4F2E6')), wstr=.5),
        petals=lambda: cells([pet('#FFFBEF'), pet('#F59A12', 1.5, .44), pet('#F7C9B8', 1.6, .46), pet('#D93A1C', 1.5, .42), up(lambda: marigold('#EE7A12', 'o'), 1.7), up(lambda: marigold('#FFC02E', 'y'), 1.7), up(lambda: marigold('#FFFDF6', 'w'), 1.7), up(lambda: lotus('#F07FAE', 'p'), .92), up(lambda: lotus('#FFE9EE', 'w'), .92), pet('#2F7A44', 1.8, .4, .4, .15, 0), up(lambda: rose('#C4152F', 'r'), 1.75), pet('#5FA33E', 1.8, .42, .5, .2, 0)])))
