# python wedding_site.py <out> [parts or all] [samples] : the Wedding, a palace at night, a mandap waiting, two varmalas that meet
from series import *
W_ = lambda: ink('#FFF3D6', 'iw', .8, .4); A_ = lambda: ink('#FFCB6A', 'iy', .55)
CARDS = ['#FFE2B0', '#FFFFFF', '#FFC9C0', '#FFE9C8', '#FFB86A', '#FFFFFF']; FZ = -7.2
roses = lambda: [rose('#B3122B', 'r'), rose('#FFE9E0', 'w'), rose('#E2788C', 'p')]


def night(stars):
    on('sky'); sky([(0, '#7A1836'), (.35, '#3A1650'), (.65, '#191447'), (1, '#0B0B2E')], 50, 1); s = add(sphere(.05, mat('star', '#FFF3D0', 1, emit=5), 8), (0, 99, 0)); [copy(s, P(x, y, 48), s=rnd.uniform(.5, 1.6)) for x, y in [(rnd.uniform(-170, 1250), rnd.uniform(-500, 960)) for _ in range(330)] if stars(x, y)]
def firework(i, px, py, R, c):
    on(f'fw{i}'); o = P(px, py, 44); m = mat('fw' + c, c, 1, emit=1.7); s = add(sphere(.07, m, 8), (0, 99, 0))
    for j in range(34): a = j / 34 * 2 * pi; q = R * rnd.uniform(.75, 1.08); L = [o + V((cos(a) * q * t, 0, sin(a) * q * t - .3 * t * t)) for t in [x / 10 for x in range(1, 11)]]; tube(L, .022, m); copy(s, L[-1], s=1.3)


def palace(Y=30, dz=0, S=1):
    ps = mat('palace', '#F3C99A', .7, bump=.25, bscale=3); dm = mat('dome', '#FFD27A', .34, .75, bump=.1, emit=.12); win = mat('win', '#FFB54A', 1, emit=3.2); T = lambda z: (z + 10) * S - 10 + dz
    def dome(x, z, s): lathe('dome', [(.95, 0), (1.02, .1), (1.2, .55), (1.12, 1.1), (.72, 1.6), (.28, 1.95), (.1, 2.2), (.16, 2.32), (.05, 2.5), (.02, 3), (0, 3.05)], dm, 64, .05, 16, V((x * S, Y, T(z))), s * S)
    def chhatri(x, z, s):
        for i in range(6): a = i / 6 * 2 * pi; lathe('col', [(.09, 0), (.07, .2), (.07, 1), (.11, 1.15)], ps, 12, loc=V((x * S + cos(a) * .85 * s * S, Y + sin(a) * .85 * s * S, T(z))), s=s * S)
        lathe('eave', [(1.25, 1.1), (1.3, 1.16), (.9, 1.3)], ps, 40, loc=V((x * S, Y, T(z))), s=s * S); dome(x, z + 1.25 * s, s * .85); light((x * S, Y - .2, T(z + .5 * s)), 60, '#FFB45A', .2)
    def blk(x0, x1, z0, z1): add(mesh('blk', [(a * S, b, T(c)) for c in (z0, z1) for a, b in ((x0, Y - 1), (x1, Y - 1), (x1, Y + 2), (x0, Y + 2))], [(0, 1, 5, 4), (1, 2, 6, 5), (3, 0, 4, 7), (4, 5, 6, 7)], ps, False)); tube([V((x0 * S, Y - 1.05, T(z1))), V((x1 * S, Y - 1.05, T(z1)))], .1 * S, gold())
    blk(-14, 14, -10, -3.8); blk(-5.6, 5.6, -3.8, -1); dome(0, -1, 1.6); [chhatri(x, -1, .95) for x in (-4.4, 4.4)]; [chhatri(x, -3.8, 1.35) for x in (-8.6, 8.6)]; [chhatri(x, -3.8, 1) for x in (-12.6, 12.6)]
    ar = lambda cx, cz, w, h: [(cx - w, cz), (cx - w, cz + h * .6), (cx - w * .7, cz + h * .85), (cx, cz + h), (cx + w * .7, cz + h * .85), (cx + w, cz + h * .6), (cx + w, cz)]
    for z, xs, w, h in ((-7.4, [i * 1.9 for i in range(-7, 8)], .62, 2.6), (-3.4, [i * 1.75 for i in range(-2, 3)], .55, 1.9)):
        for x in xs: q = ar(x, z, w, h); add(mesh('w', [(a * S, Y - 1.04, T(b)) for a, b in q], [tuple(range(7))], win, False)); tube([V((a * S, Y - 1.08, T(b))) for a, b in q], .05 * S, gold())


def aisle(rs, rows):
    for y in rows:
        on('lot1' if y < 9 else 'lot2')
        for s in (-1, 1): x = s * 3.4; lathe('lamp', [(.4, 0), (.42, .1), (.16, .25), (.1, .9), (.16, 1.05), (.09, 1.2), (.09, 2.1), (.42, 2.35), (.46, 2.42)], gold(), 32, loc=(x, y, FZ)); flame(V((x, y, FZ + 2.38)), .9, 60); [copy(rs[j % 3], (x + cos(j) * .5, y + sin(j) * .5, FZ + .2), (rnd.uniform(0, .6), 0, j), .55) for j in range(7)]
def gates():
    on('gateb'); gate('palace', 140, 940, 690, 4.4, mat('ivory', '#FFEBD0', .6, bump=.3, bscale=5, coat=.1), None, 3, mm=mat('crimson', '#8E0F1E', .5, bump=.3, bscale=5, coat=.2)); on('gate'); gate('palace', 62, 1018, 720, 0, mat('crimson', '#8E0F1E'), flowerlet(gold(), 8, .4), 4, 'pearl', 150, mat('maroon', '#4A0712', .5, bump=.3))
def toran(rs, mo): on('toran'); swag_row(-410, 1490, 30, -1.6, 5, 1.5, [rs[0], rs[0], rs[1]], mo, .72, 2.1); [hang(P(px, -690, -1.5), 7.2, mo, rs[1], .55) for px in (-30, 350, 730, 1110)]
def curtains(rs):
    vel = mat('velvet', '#7D0A1C', .7, sheen=1); on('curtain'); drape(-330, 190, -680, 1760, -2.2, vel, 7, .3, .5, 1); drape(890, 1410, -680, 1760, -2.2, vel, 7, .3, .5, -1); [string(P(px - 70, 1010, -2.9), P(px + 70, 1010, -2.9), .5, [rs[1], rs[0]], .3, .6) for px in (50, 1030)]
def steps(rs, dia):
    on('steps'); m = mat('carpet', '#6A0A1A', .85, sheen=.8, bump=.2, bscale=20)
    for z, yf in ((-7.05, -2.4), (-7.95, -4.6), (-8.95, -6.8)): add(mesh('st', [(-14, yf, -18), (14, yf, -18), (14, yf, z), (-14, yf, z), (14, 2.6, z), (-14, 2.6, z)], [(0, 1, 2, 3), (3, 2, 4, 5)], m, False)); tube([V((-14, yf - .02, z - .03)), V((14, yf - .02, z - .03))], .05, gold())
    for i in range(110): y = rnd.uniform(-6.6, -2.6); z = -7.95 if y < -4.6 else -7.05; copy(rs[i % 3], (rnd.choice((-1, 1)) * rnd.uniform(1.5, 5.4), y, z + .12), (rnd.uniform(0, .8), 0, rnd.uniform(0, 6)), rnd.uniform(.32, .62))
    on('lamps'); [diya(V(((px - 540) / 100 * k(y), y, z)), .9 * s, 36) for px, y, z, s in dia]
def lit(): area((-12, -17, 13), (0, 1, -1), 4600, '#FFEBD2', 5); area((12, -14, 4), (0, 0, -1), 1700, '#FFC4B8', 8); area((0, 16, -5), (0, 30, 0), 2600, '#FFB066', 14, 3); studio(CARDS, 3, 3)
def base(m, s, words_k=1.1):
    q = shots(m, s); q('sky', 'sky floor', 36, .6, solid=True, hole=1); q('t1', 't1', 35.4, .8, cut=1); q('floor', 'floor', 0, .75, floor=FZ, near=12, cut=1); q('lot2', 'lot2', 35, cut=1); q('lot1', 'lot1', 31, cut=1); [q(f'fw{i}', f'fw{i}', 35.7, .8, fw=i) for i in range(3)]
    q('gateb', 'gateb', 31); q('gate', 'gate', 26.6); q('toran', 'toran', 25, swing=1); q('curtain', 'curtain', 24.2); q('steps', 'steps', 23.4); q('lamps', 'lamps', 23.2); q('words', 'words', 25.6, words_k); return q


def title():
    m = begin(); night(lambda x, y: not (180 < x < 900 and 530 < y < 800)); firework(0, 335, 395, 2.9, '#FFC24A'); firework(1, 765, 405, 3, '#FF6A8A'); firework(2, 560, 310, 2.1, '#FFF0C0'); on('t1'); palace(); on('floor'); plane(FZ, mat('pool', '#2A0A22', .05, coat=1, bump=.12, bscale=1.2), -14, 46); rs = roses(); mo = mogra(); aisle(rs, [3 + i * 3.1 for i in range(7)])
    gates(); toran(rs, mo); curtains(rs); steps(rs, ((205, -5.2, -7.95, 1), (875, -5.2, -7.95, 1), (90, -3, -7.05, 1), (990, -3, -7.05, 1), (400, -5.4, -7.95, .8), (680, -5.4, -7.95, .8))); on('mandap'); mandap(rs, mo); on('float'); diya(P(540, 1500, 2), .9, 0)
    on('words'); say('You are invited to the wedding of', 592, 44, W_(), f='j'); say('Ishaan & Sanya', 718, 134, W_(), gold())
    on('x'); lit(); setup(SM, '#5A3A7A', .45)
    for o in bpy.context.scene.collection.objects:
        if o.get('L') == 'float': o.visible_glossy = o.visible_shadow = o.visible_diffuse = False
    q = base(m, 'a'); q('mandap', 'mandap', 23.35, 1); q('float', 'float', 30, 1); m['mid'] = [540, 1010]; flames(m, 'a'); end(m, 'a')


def varmala():
    """two garlands are brought together; petals part to show the date"""
    m = begin(); on('wall'); filled(RECT, [], 1.2, .1, 0, mat('crim', '#3D0614', .6, sheen=.5, bump=.2, bscale=5)); gm = flowerlet(gold(), 8, .34)
    for r in range(-6, 24):
        for c in range(-1, 10):
            x = (c - 4) * 150 + (r % 2) * 75
            if not (1380 < 10 + r * 122 < 1760 and abs(x) < 440) and not (500 < 10 + r * 122 < 960 and abs(x) < 190): copy(gm, P(540 + x, 10 + r * 122, 1.05), s=.62)
    rs = [rose('#E01B36', 'r'), rose('#FFF3EA', 'w'), rose('#F7A3B2', 'p')]; mo = mogra(); lf = leafy(mat('rl', '#2E5F34', .45, vary=.2, coat=.2), .95, .22)
    def mala(cx, w, py0, py1, seq, y):
        n = 400; L = [P(cx + w * sin(a) * (1 - .16 * cos(a)), (py0 + py1) / 2 - (py1 - py0) / 2 * cos(a), y) for a in [i / n * 2 * pi for i in range(n + 1)]]; acc = 0; j = 0
        for a, b in zip(L, L[1:]):
            acc += (b - a).length
            if acc > .5:
                acc -= .5; q = b + V((0, rnd.uniform(-.05, .05), 0)); j += 1; d = (b - a).normalized(); s = V((d.z, 0, -d.x)); copy(seq[j % len(seq)], q, (pi / 2 + rnd.uniform(-.2, .2), rnd.uniform(0, 6), rnd.uniform(-.2, .2)), rnd.uniform(.92, 1.06))
                for e in (-1, 1): copy(rs[(j + 1) % 3], q + s * e * .36 + V((0, .22, 0)), (pi / 2, j, e * .4), .62); copy(lf, q + s * e * .42 + V((0, .3, 0)), (pi / 2 - .3, math.atan2(s.x * e, s.z * e) + rnd.uniform(-.5, .5), 0), .8)
        e = P(cx, py1, y - .2); copy(rs[0], e, (pi / 2, 0, 0), 2); [hang(e + V((x, .1, -.3)), 1.5 - abs(x) * .7, mo, rs[1], .6) for x in (-.5, -.17, .17, .5)]
    on('mala0'); mala(428, 366, 110, 1250, [rs[0], rs[0], rs[0], rs[1]], .1); on('mala1'); mala(652, 366, 110, 1250, [rs[1], rs[2], rs[1]], -.5)
    on('date'); say('9', 690, 330, A_(), old(), .9); say('February', 850, 80, W_(), None, .9); say('Tuesday', 902, 40, W_(), None, .9, 'j'); on('time'); say('8 PM onwards', 1530, 112, W_(), None, .9); say('The Palace Banquet Hall', 1640, 84, W_(), None, .9); say('Near Ramgarh Fort, Ramgarh–Derabassi Road', 1705, 40, W_(), None, .9, 'j')
    on('ask'); say('Bring', 640, 110, A_(), old(), .9); say('the two', 750, 96, W_(), None, .9); say('together', 850, 96, W_(), None, .9)
    on('corner'); [copy(rs[i % 3], P(rnd.uniform(-190, 1270), 1935 + abs(rnd.gauss(0, 60)) * (1 if i % 3 else -1) + (i % 7) * 60, rnd.uniform(-.8, .6)), (pi / 2 + rnd.uniform(-.5, .5), rnd.uniform(0, 6), rnd.uniform(-.5, .5)), rnd.uniform(1, 1.5)) for i in range(230)]
    on('x'); area((-13, -12, 13), (0, 0, 0), 4600, '#FFE6CC', 2.5); area((12, -14, -2), (0, 0, 0), 2400, '#FFE4DE', 8); studio(CARDS, 3, 3); setup(SM, '#FFE8E0', .3); q = shots(m, 'b')
    for o in bpy.context.scene.collection.objects:
        if str(o.get('L')).startswith('mala'): o.visible_glossy = False
    for o in bpy.context.scene.collection.objects: o['sh'] = o.visible_shadow; o.visible_shadow = o.visible_shadow and not str(o.get('L')).startswith('mala') # the garlands move, so their shadows must not stay on the wall
    q('wall0', 'wall', 27.6, .7, solid=True, hole=1); q('date', 'date', 27.2, 1.1); q('time', 'time', 27.2, 1.1); q('ask', 'ask', 27.2, 1)
    for o in bpy.context.scene.collection.objects: o.visible_shadow = bool(o['sh'])
    hide('mala1'); q('mala0', 'mala0', 26.5, .9); hide('mala1', False); hide('mala0'); q('mala1', 'mala1', 25.9, .9); hide('mala0', False); q('corner', 'corner', 26); m['mid'] = [540, 700]; end(m, 'b')


def venue():
    m = begin(); night(lambda x, y: not (170 < x < 910 and 490 < y)); firework(0, 300, 330, 2.5, '#FF8AA0'); firework(1, 790, 320, 2.6, '#FFD27A'); firework(2, 545, 250, 2.0, '#CFE6FF'); on('t1'); palace(30, -1.3, .5); on('floor'); plane(FZ, mat('pool', '#1A0A2E', .05, coat=1, bump=.12, bscale=1.2), -14, 46); rs = roses(); mo = mogra(); aisle(rs, [2.6 + i * 2.6 for i in range(9)])
    # a petal walk down the middle of the water
    on('lot1'); pw = mat('walk', '#F0D9B8', .5, coat=.3, bump=.1); block(-1.5, 1.5, 1.4, 9, FZ, FZ + .14, pw, bev=.02); [copy(rs[i % 3], (rnd.uniform(-1.3, 1.3), rnd.uniform(1.6, 8.8), FZ + .2), (rnd.uniform(0, .7), 0, rnd.uniform(0, 6)), rnd.uniform(.26, .42)) for i in range(70)]; on('lot2'); block(-1.5, 1.5, 9, 28, FZ, FZ + .14, pw, bev=.02)
    gates(); toran(rs, mo); curtains(rs); steps(rs, ((150, -3, -7.05, 1.1), (930, -3, -7.05, 1.1), (290, -3.2, -7.05, .85), (790, -3.2, -7.05, .85), (205, -5.2, -7.95, 1), (875, -5.2, -7.95, 1), (400, -5.4, -7.95, .8), (680, -5.4, -7.95, .8))); on('float'); diya(P(540, 1500, 2), .9, 0)
    on('words'); say('at', 520, 46, W_(), f='j'); say('The Palace', 690, 186, A_(), old()); say('Banquet Hall, near Ramgarh Fort', 772, 46, W_(), f='j')
    on('x'); lit(); setup(SM, '#4A3A8A', .45)
    for o in bpy.context.scene.collection.objects:
        if o.get('L') == 'float': o.visible_glossy = o.visible_shadow = o.visible_diffuse = False
    q = base(m, 'c'); q('float', 'float', 30, 1); m['mid'] = [540, 900]; flames(m, 'c'); end(m, 'c')


def lock(C): plate(C); lf = leafy(mat('rl', '#2E5F34', .45, vary=.2, coat=.2), 1, .3); [copy(lf, C + V((cos(t) * 1.0, -.36, sin(t) * 1.0)), (pi / 2 - .2, pi / 2 - t, 0), 1) for t in [i / 12 * 2 * pi for i in range(12)]]; copy(rose('#D0142F', 'big'), C + V((0, -.45, 0)), (pi / 2, 0, 0), 3.3)
def ground():
    filled(RECT, [], 1.2, .1, 0, mat('gb', '#4A0714', .55, sheen=.5, bump=.2)); f = flowerlet(gold(), 8, .34); [copy(f, P(540 + (c - 7) * 120 + (r % 2) * 60, -600 + r * 100, 1.05), s=.6) for r in range(33) for c in range(15)]


if __name__ == '__main__':
    J = [('Join us for the wedding of', 742, 44, W_, 0, 'j'), ('Ishaan & Sanya', 860, 116, A_, 1, 'u'), ('The Palace', 978, 96, W_, 0, 'u'), ('9 February 2027', 1082, 78, W_, 0, 'u'), ('8 PM onwards', 1166, 46, W_, 0, 'j')]
    run(dict(a=title, b=varmala, c=venue, d=lambda: ending(ground, lambda: mat('dc', '#7A0C1E', .42, coat=.6, bump=.12), J, '#FFE0D8', cards=CARDS, wstr=.35), door=lambda: doors('palace', lambda: mat('crimson', '#8E0F1E', .5, bump=.3, bscale=5, coat=.2), lambda: mat('div', '#E9CFA6', .6, bump=.25), lambda g: flowerlet(g, 8, .42), lock, '#FFD8D0', cards=CARDS, wstr=.35),
        petals=lambda: cells([pet('#C4152F'), pet('#E9879A', 1.6, .5), pet('#FFE3DA', 1.7, .44), pet('#8E0F1E', 1.6, .46), up(lambda: rose('#C4152F', 'r'), 1.75), up(lambda: rose('#FFF3EA', 'w'), 1.75), up(lambda: marigold('#FFFDF6', 'm'), 1.7), up(lambda: rose('#F29AAB', 'p'), 1.75), up(lambda: marigold('#FFC84A', 'y'), 1.7), pet('#2E5F34', 1.8, .4, .4, .15, 0), lampcell, pet('#D8485F', 1.7, .42, .5, .2, 0)])))
