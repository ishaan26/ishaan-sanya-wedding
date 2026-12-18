# python ivory.py <out> <hall,ring,court,haldi> [samples] : the ivory palace look for the home page. Carved stone, morning light, jasmine, white and blush roses
from series import *
from things import mandap, block
import layers, kit
CARDS = ['#FFF6E8', '#FFFFFF', '#FFE9DC', '#F4EEE4', '#FFFFFF', '#FFE8CF']


def stone():
    """made first, so every shared part takes these instead of its festive colours"""
    mat('gold', '#DDAE78', .34, 1, bump=.1, bscale=14); mat('brass', '#D2A46C', .34, 1, bump=.15, bscale=10)
    mat('palace', '#EDE5D9', .62, bump=.12, bscale=3); mat('dome', '#F1EBE1', .5, bump=.08, bscale=3); mat('win', '#BBAA94', .7)
    mat('ivory2', '#F3E9DA', .5, bump=.1); mat('thr', '#B98A84', .7, sheen=.8); mat('mcloth', '#D9C3AE', .8, sheen=.5)
    return mat('ivory', '#EEE7DB', .55, bump=.12, bscale=4)


def garden_rose(col, nm, n=34, openness=1, seed=1):
    """petals laid in a spiral, each wrapped round the heart and rolling back at its lip"""
    q = random.Random(seed); V_, F_ = [], []; N, R = 11, 8
    for i in range(n):
        u = (i / (n - 1)) ** .85; th = i * 2.39996 + q.uniform(-.12, .12); L = (.56 - .24 * u) * q.uniform(.94, 1.05); W = (.37 - .2 * u); lift = (.12 + 1.42 * u ** .75) / openness ** .5; bend = .95 * (1 - u * .75); roll = 1.9 * (1 - u) ** .8 * openness + .25; o = len(V_); r, z = .015 + .02 * (1 - u), .16 * u; wrap = 1 / (.95 - .62 * u); ph = q.uniform(0, 6)
        for a in range(N + 1):
            f = a / N; ang = lift + bend * f - roll * ss(.68, 1, f) ; r += cos(ang) * L / N; z += sin(ang) * L / N; w = W * (f ** .55) * max(0, 1 - f ** 7) ** .5 if a < N else W * .28
            for b in range(R + 1):
                s = b / R * 2 - 1; x = s * w; y = r - wrap * x * x; zz = z + .018 * sin(s * 5 + ph) * f * f; V_.append((x * cos(th) - y * sin(th), x * sin(th) + y * cos(th), zz))
        F_ += [(o + a * (R + 1) + b, o + a * (R + 1) + b + 1, o + (a + 1) * (R + 1) + b + 1, o + (a + 1) * (R + 1) + b) for a in range(N) for b in range(R)]
    return add(mesh(nm, V_, F_, petalmat(nm, col)), (0, 99, 0))
def petalmat(nm, col):
    """light passes a little through the petals, so the shade inside stays warm and clean instead of grey"""
    m = mat('pt' + nm, col, .6, sss=.35, vary=.05, sheen=.25); b = m.node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value = rgb(col); b.inputs['Emission Strength'].default_value = .07; b.inputs['Subsurface Radius'].default_value = (.2, .12, .09); return m
def star():
    """an open jasmine flower"""
    return bloom('star', [(6, .3, .085, .18, 0, .4, -.25, 0, 1.1), (3, .06, .03, 1.2, 0, .5, 0, 0, 1)], petalmat('star', '#FFFDF6'))
blooms = lambda: [garden_rose('#FFF8EE', 'w', 34, 1, 1), garden_rose('#FBE9E0', 'b', 36, .9, 2), garden_rose('#F3CFC5', 'p', 34, 1.05, 3), garden_rose('#FFF4E2', 'c', 46, .7, 4), star()]
green = lambda: leafy(mat('sage', '#8A9B7C', .6, vary=.2, sss=.15), 1, .2)
def sun(power=3.3, d=(11, 11, -11), col='#FFF4E6'):
    l = bpy.data.lights.new('sun', 'SUN'); l.energy = power; l.color = rgb(col)[:3]; l.angle = .05; add(bpy.data.objects.new('sun', l), (0, 0, 20)).rotation_euler = V(d).to_track_quat('-Z', 'Y').to_euler()


def cloud(line, fl, lf, mo, width, dense=1, y=-.5):
    """a bank of flowers along a line of design points: big roses in the middle, buds and leaves at the edges. width: t (0 to 1) -> px"""
    L = [0]; [L.append(L[-1] + math.dist(a, b)) for a, b in zip(line, line[1:])]
    def at(t):
        q = t * L[-1]; i = next((i for i in range(1, len(L)) if q <= L[i]), len(L) - 1); f = (q - L[i - 1]) / (L[i] - L[i - 1] or 1); return [line[i - 1][a] + (line[i][a] - line[i - 1][a]) * f for a in (0, 1)]
    n = int(L[-1] / 15 * dense); done = []
    for i in range(n * 9):
        t = rnd.random(); w = width(t); r = abs(rnd.gauss(0, .5)); a = rnd.uniform(0, 2 * pi); c = at(t)
        if w < 8 or r > 1.15: continue
        q = (c[0] + cos(a) * r * w, c[1] + sin(a) * r * w); s = rnd.choice((.95, .8, .62, .48)) * (1.15 - .45 * r) * min(1, .5 + w / 90)
        if any(math.dist(q, p) < (s + z) * 33 for p, z in done): continue
        done.append((q, s)); u = rnd.random(); f = fl[0] if u < .46 else fl[1] if u < .74 else fl[2] if u < .88 else fl[3]
        copy(f, P(*q, y - .55 * (1 - r) * min(1, w / 80)), (pi / 2 + rnd.uniform(-.5, .5), rnd.uniform(0, 6), rnd.uniform(-.5, .5)), s * 1.18)
    for i in range(int(n * 2.6)):
        t = rnd.random(); w = width(t); a = rnd.uniform(0, 2 * pi); c = at(t); r = rnd.uniform(.45, 1.12)
        if w > 8: copy(lf, P(c[0] + cos(a) * r * w, c[1] + sin(a) * r * w, y + .18), (pi / 2 - rnd.uniform(0, .6), pi / 2 + a + rnd.uniform(-.6, .6), 0), rnd.uniform(.5, .95))
    for i in range(int(n * 1.6)): # open jasmine, scattered between the roses
        t = rnd.random(); w = width(t); a = rnd.uniform(0, 2 * pi); c = at(t); r = rnd.uniform(.3, 1.2)
        if w > 8: copy(fl[4], P(c[0] + cos(a) * r * w, c[1] + sin(a) * r * w, y - .42 + r * .3), (pi / 2 + rnd.uniform(-.5, .5), rnd.uniform(0, 6), rnd.uniform(-.5, .5)), rnd.uniform(.7, 1.05))


def strands(xs, top, mo, fl, y=-.35):
    for x, n in xs: hang(P(x, top(x), y), n, mo, fl[int(x) % 2], .42)


SP = 500
def openings(): return [(540 + i * 1240 - 478, 540 + i * 1240 + 478) for i in (-2, -1, 0, 1, 2)]
def wallface(m, y=0):
    """the arcade: cusped arches stepping inward, a carved border, one fine gold line"""
    O = openings(); sp = SP; big = [(-4200, -1400), (5300, -1400), (5300, 3600), (-4200, 3600)]; A = lambda i, d: arch('palace', O[i][0] - d, O[i][1] + d, sp, 3000)
    for j in range(4): filled(big, [A(i, (3 - j) * 15) for i in range(5)], y + j * .34, .18, .04, m)
    bd = add(sphere(.055, m, 10), (0, 99, 0)); sg = sprig(m); fw = flowerlet(m, 8, .42)
    for i in range(1, 4):
        tube([P(a, b, y - .2) for a, b in A(i, 62)], .035, gold()); tube([P(a, b, y - .19) for a, b in A(i, 112)], .05, m)
        for p in resample(A(i, 87), 20): copy(bd, P(*p, y - .2))
        for s in (-1, 1): c = (O[i][0] + O[i][1]) / 2 + s * 395; copy(fw, P(c, -20, y - .2), s=2.3); tube([P(c + cos(a / 60 * 2 * pi) * 122, -20 - sin(a / 60 * 2 * pi) * 122, y - .2) for a in range(60)], .04, m, True); [copy(sg, P(c + cos(a) * 92, -20 - sin(a) * 92, y - .19), (0, pi / 2 - a, 0), .62) for a in [q / 10 * 2 * pi for q in range(10)]]
    for i in range(1, 5): # slim fluted columns between the arches
        x = (i - 2.5) * 12.4; z0 = -7.2; h = (960 - SP) / 100 - z0; o = V((x, y - .25, z0)); lathe('cl', [(1.15, 0), (1.15, .35), (.95, .45), (1.02, .7), (.78, .9), (.7, 1.2)], m, 64, loc=o, s=(1, .62, 1)); lathe('sh', [(.68, 1.15), (.64, h * .5), (.6, h - 1.5)], m, 140, .1, 18, loc=o, s=(1, .62, 1)); lathe('cp', [(.62, h - 1.5), (.78, h - 1.35), (.66, h - 1.15), (.8, h - .7), (1.12, h - .2), (1.2, h)], m, 64, loc=o, s=(1, .62, 1)); [tube([o + V((cos(a / 60 * 2 * pi) * r, sin(a / 60 * 2 * pi) * r * .62, zz)) for a in range(60)], .03, gold(), True) for r, zz in ((.79, h - 1.35), (.8, .9))]


def garden(m, fl, lf, mo, Y=34, cols=None, size=(2.2, 1.5)):
    """morning courtyard: a still pool between clipped hedges, the white palace at its end"""
    from wedding_site import palace
    sky(cols or [(0, '#F8E6D2'), (.42, '#FCEFE2'), (.6, '#F8EEE4'), (.8, '#E6ECEC'), (1, '#CFDDE2')], 95, 1.0).scale = (2.2, 1, 2); gl = M['gold']; M['gold'] = M['palace']; palace(Y, *size); M['gold'] = gl; F = -7.2
    for o in bpy.context.scene.collection.objects:
        if o.name.startswith('dome') and abs(o.location.x) < .1: o.location.y += 3
        if o.type == 'LIGHT': o.data.energy = 0
    plane(F, mat('marble', '#E6DED1', .35, coat=.2, bump=.04, bscale=2), -25, 94, 130); w = mat('water', '#A9BEBE', .04, coat=1, bump=.06, bscale=1.6); add(mesh('pool', [(-2.5, 1, F + .03), (2.5, 1, F + .03), (2.5, 30, F + .03), (-2.5, 30, F + .03)], [(0, 1, 2, 3)], w, False))
    from things import block; [block(s * 2.5 - .18, s * 2.5 + .18, .8, 30, F, F + .28, m) for s in (-1, 1)]; hd = mat('hedge', '#7F9073', .9, bump=.9, bscale=9, sheen=.3)
    for s in (-1, 1):
        block(s * 4.9 - .75, s * 4.9 + .75, 5, 29, F, F + 1.1, hd, bev=.12); block(s * 19 - 11, s * 19 + 11, 22, 24, F, F + 1.5, hd, bev=.12); block(s * 12.4 - 1.6, s * 12.4 + 1.6, 6, 9, F, F + 1, hd, bev=.12)
        for i in range(150): copy(fl[rnd.choice((0, 0, 1, 2))], (s * 12.4 + rnd.uniform(-1.6, 1.6), rnd.uniform(6, 9), F + 1.05 + rnd.uniform(0, .15)), (rnd.uniform(-.2, .9), rnd.uniform(-.5, .5), i), rnd.uniform(.6, .95))
        for xx, yy in ((10, 25), (13, 25), (16, 25), (19, 25), (22, 25), (25, 25), (28, 25)): lathe('cyp', [(.05, 0), (.8, .5), (1.05, 1.6), (.85, 3.6), (.45, 5.4), (.02, 6.8)], mat('cyp', '#7C8C74', .95, bump=1, bscale=7), 40, loc=V((s * xx, yy, F + .4)), s=1.15)
        for i in range(260): copy(fl[rnd.choice((0, 0, 1, 2))], (s * 4.9 + rnd.uniform(-.8, .8), rnd.uniform(5, 28), F + 1.12 + rnd.uniform(0, .12)), (rnd.uniform(-.5, .7), rnd.uniform(-.5, .5), i), rnd.uniform(.42, .7))
        for j, yy in enumerate((7, 13, 19, 25)):
            x = s * 7.7; lathe('cyp', [(.05, 0), (.8, .5), (1.05, 1.6), (.85, 3.6), (.45, 5.4), (.02, 6.8)], mat('cyp', '#7C8C74', .95, bump=1, bscale=7), 40, loc=V((x, yy, F + .4)))
        for yy in (4.2,): # stone urns of roses at the near end of the pool
            c = V((s * 3.75, yy, F)); lathe('urn', [(.62, 0), (.66, .15), (.3, .4), (.24, .75), (.5, 1.0), (.85, 1.5), (.92, 1.75), (.8, 1.85)], m, 48, .04, 14, c)
            for i in range(90): a, b = rnd.uniform(0, 2 * pi), rnd.uniform(0, pi / 2); n = V((cos(a) * cos(b), sin(a) * cos(b), sin(b))); copy(fl[rnd.choice((0, 0, 1, 1, 2, 3))], c + V((0, 0, 2.05)) + n * rnd.uniform(.78, 1), n.to_track_quat('Z', 'Y').to_euler(), rnd.uniform(.5, .75))


def finish(name, r0, k, cam='s', wstr=.5, clear=False, exposure=.06):
    layers.R0 = r0; studio(CARDS, 3, 2.2); setup(SM, '#EAF0F4', wstr); bpy.context.scene.view_settings.exposure = exposure; globals()['MT'] = dict(layers={}); shoot(OUT, MT, name, cam, 26.4, k, solid=not clear)


def hall():
    """the whole opening view, wide enough for a desktop; a phone sees the middle of it"""
    begin(); m = stone(); on('s'); fl, lf, mo = blooms(), green(), mogra(); garden(m, fl, lf, mo); wallface(m)
    A = arch('palace', 540 - 478, 540 + 478, SP, 3000); top = lambda x: min((q for q in A if abs(q[0] - x) < 14), key=lambda q: q[1], default=(0, SP))[1] - 10
    out = arch('palace', 540 - 566, 540 + 566, SP - 10, 2100)[1:-1]; half = len(out) // 2
    L = [(10, 1330), (-4, 1000), (-18, 640)] + out[:half + 1]; cloud(L, fl, lf, mo, lambda t: 18 + 92 * sin(pi * min(1, t * 1.05)) ** 1.3 * (1 if t < .75 else .8), 1.5)
    R = [(1076, 960), (1092, 640)] + out[half:][::-1]; cloud(R, fl, lf, mo, lambda t: 14 + 66 * sin(pi * min(1, t * 1.02)) ** 1.2, 1.4)
    strands([(98, 5.2), (128, 4.1), (160, 3.3), (194, 2.3), (232, 1.5), (1000, 3.6), (970, 2.7), (936, 1.9), (900, 1.2)], top, mo, fl)
    for s in (-1, 1): # the side arches carry less
        B = [(q[0] + s * 1240, q[1]) for q in out]; cloud(B[::s][:half + 40], fl, lf, mo, lambda t: 70 * sin(pi * t) ** 1.1, 1.1); tp = lambda x, s=s: top(x - s * 1240)
        strands([(x + s * 1240, n) for x, n in ((110, 3.4), (150, 2.4), (970, 3), (930, 2))], tp, mo, fl)
    pe = [add(mesh('pe', *petal(.3, .15, .5, .3), M['pt' + n]), (0, 99, 0)) for n in 'wp']
    for i in range(150): copy(pe[i % 2], (rnd.choice((-1, 1)) * (1.2 + abs(rnd.gauss(0, 3))), rnd.uniform(-5, 4), -7.15), (rnd.uniform(-.3, .3), rnd.uniform(-.3, .3), i), rnd.uniform(.7, 1.2))
    on('x'); sun(); area((-14, -16, 8), (0, 0, 0), 900, '#FFF1DF', 6); finish('hall', (-1330, -208, 3740, 2337), float(os.environ.get('K', .4)))


def ring():
    """the turning wreath: ivory and blush roses, jasmine, soft green. Even all the way round, because it turns"""
    begin(); stone(); on('s'); fl, lf, mo = blooms(), green(), mogra(); C = P(540, 960); at = lambda t, r, y=0: C + V((cos(t) * r, y, sin(t) * r)); done = []
    for i in range(6000):
        t, r = rnd.uniform(0, 2 * pi), 4.0 + rnd.gauss(0, .36); s = rnd.choice((1.15, .95, .78, .58)) * (1.1 - abs(r - 4) * .55); p = at(t, r)
        if abs(r - 4) > .8 or any((p - q).length < (s + z) * .36 for q, z in done): continue
        done.append((p, s)); u = rnd.random(); copy(fl[0] if u < .42 else fl[1] if u < .72 else fl[2] if u < .88 else fl[3], p + V((0, -.45 + abs(r - 4) * .5, 0)), (pi / 2 + rnd.uniform(-.35, .35), rnd.uniform(0, 6), rnd.uniform(-.35, .35)), s * 1.15)
    for i in range(260): t = i / 260 * 2 * pi + rnd.uniform(-.02, .02); o = i % 3 > 0; copy(lf, at(t, 4.42 if o else 3.6, .22), (pi / 2 - rnd.uniform(.1, .5), (pi / 2 - t) + (0 if o else pi) + rnd.uniform(-.7, .7), 0), rnd.uniform(.6, 1.0))
    for i in range(210): t, r = rnd.uniform(0, 2 * pi), 4 + rnd.choice((-1, 1)) * rnd.uniform(.25, .95); copy(fl[4], at(t, r, -.4 + abs(r - 4) * .3), (pi / 2 + rnd.uniform(-.5, .5), rnd.uniform(0, 6), rnd.uniform(-.5, .5)), rnd.uniform(.7, 1.05))
    on('x'); area((-11, -15, 13), (0, 0, 0), 3500, '#FFF3E2', 4); area((12, -14, -2), (0, 0, 0), 700, '#FFF0EA', 8); finish('ring', (0, 420, 1080, 1080), 1.2, clear=True, wstr=.6)


def frame_(m, w=470, sp=975):
    """the carved window every card looks through"""
    big = [(-900, -300), (1980, -300), (1980, 2300), (-900, 2300)]
    for j in range(4): filled(big, [arch('palace', 540 - w - (3 - j) * 14, 540 + w + (3 - j) * 14, sp, 2000)], -2.6 + j * .3, .16, .04, m)
    tube([P(a, b, -2.82) for a, b in arch('palace', 540 - w - 60, 540 + w + 60, sp, 2000)], .035, gold())
def court():
    """the Wedding card: a white flower mandap in the courtyard"""
    begin(); m = stone(); on('s'); fl, lf, mo = blooms(), green(), mogra(); gl = M['gold']; garden(m, fl, lf, mo, 40)
    for o in list(bpy.context.scene.collection.objects):
        if o.name.startswith(('urn', 'pool')) or (o.location.y < 14 and o.location.y > 0 and abs(o.location.x) < 5.8): bpy.data.objects.remove(o)
    mandap([fl[0], fl[1], fl[2]], mo, -5.2, 1.5)
    sh = mat('sheer', '#FFF8EE', .8, sss=.2); [drape(x0, x1, 850, 1395, 2.6, sh, 4, .1, .45, s) for x0, x1, s in ((255, 420, 1), (660, 825, -1))]
    add(mesh('walk', [(-60, -20, -5.2), (60, -20, -5.2), (60, 10, -5.2), (-60, 10, -5.2)], [(0, 1, 2, 3)], M['marble'], False)); pe = add(mesh('pe', *petal(.3, .15, .5, .3), M['ptp']), (0, 99, 0)); [copy(pe, (rnd.gauss(0, 2.4), rnd.uniform(-2.6, -.6), -5.15), (rnd.uniform(-.3, .3), 0, i), rnd.uniform(.6, 1)) for i in range(60)]
    for s in (-1, 1): [copy(fl[rnd.choice((0, 0, 1, 2))], (s * rnd.uniform(3.3, 4.7), rnd.uniform(-.6, .8), -5.1 + rnd.uniform(0, .5)), (rnd.uniform(.2, 1.3), 0, rnd.uniform(0, 6)), rnd.uniform(.7, 1.1)) for i in range(60)]
    frame_(m); out = arch('palace', -6, 1086, 965, 2000)[1:-1]; cloud(out[: len(out) // 2 + 30], fl, lf, mo, lambda t: 12 + 62 * sin(pi * min(1, t)) ** 1.2, 1.4, -3.2)
    on('x'); sun(); finish('court', (0, 360, 1080, 1200), 1)
def haldi():
    """the Haldi card: the same palace, in marigold and brass"""
    begin(); m = stone(); on('s'); ye = [garden_rose('#F6B93B', 'y1', 46, .75, 5), garden_rose('#FBD46A', 'y2', 46, .75, 6), garden_rose('#FFF6E2', 'w', 34, 1, 1), garden_rose('#EFA024', 'y3', 46, .7, 7), star()]; lf, mo = green(), mogra(); garden(m, ye, lf, mo, 40)
    for o in list(bpy.context.scene.collection.objects):
        if o.name.startswith(('urn', 'pool')) or (o.location.y < 14 and o.location.y > 0 and abs(o.location.x) < 5.8): bpy.data.objects.remove(o)
    z = -5.2; block(-9, 9, -2.4, 3, z - 1, z, m, bev=.06); br = mat('brass', '#B8935A'); c = V((0, .2, z)); lathe('urli', [(0, 0), (1.3, 0), (1.5, .12), (2.7, .7), (3.1, 1.15), (3.35, 1.22), (3.3, 1.3), (3.0, 1.2), (2.6, .85), (0, .8)], br, 96, loc=c); tube([c + V((cos(a / 90 * 2 * pi) * 3.36, sin(a / 90 * 2 * pi) * 3.36, 1.24)) for a in range(90)], .06, gold(), True)
    for i in range(420):
        a, r = rnd.uniform(0, 2 * pi), 2.9 * rnd.random() ** .5; copy(ye[rnd.choice((0, 0, 1, 2, 3))], c + V((cos(a) * r, sin(a) * r, 1.15 + (1 - (r / 3) ** 2) * 1.0 + rnd.uniform(-.05, .05))), (rnd.uniform(-.4, .9), rnd.uniform(-.4, .4), i), rnd.uniform(.62, .9))
    for s in (-1, 1):
        o = V((s * 3.9, -1.2, z)); lathe('bowl', [(0, 0), (.4, 0), (.45, .08), (.8, .42), (.95, .75), (.9, .78), (.7, .6), (0, .62)], br, 64, loc=o, s=1.15); lathe('hal', [(.86, .7), (.6, .92), (.25, 1.06), (0, 1.1)], mat('haldi', '#E9A81C', .95, bump=.8, bscale=14), 48, loc=o, s=1.15)
        [copy(ye[i % 4], (s * rnd.uniform(1.8, 5), rnd.uniform(-2.2, -1.6), z + .14), (rnd.uniform(0, .8), 0, i), rnd.uniform(.5, .75)) for i in range(9)]
    frame_(m); out = arch('palace', -6, 1086, 965, 2000)[1:-1]; cloud(out[: len(out) // 2 + 30], ye, lf, mo, lambda t: 12 + 62 * sin(pi * min(1, t)) ** 1.2, 1.4, -3.2)
    tp = lambda x: min((q for q in arch('palace', 70, 1010, 975, 2000) if abs(q[0] - x) < 14), key=lambda q: q[1])[1]; strands([(x, n) for x, n in ((190, 3.4), (250, 2.4), (310, 1.6), (890, 3.0), (830, 2.0), (770, 1.3))], tp, mo, ye, -2.4)
    on('x'); sun(); finish('haldi', (0, 360, 1080, 1200), 1)
def crest():
    """their initials in gold, held by two jasmine sprays"""
    begin(); stone(); g = mat('foil', '#CB9556', .24, 1); on('s'); say('I', 1012, 250, g, g, 0); bpy.context.view_layer.update()
    for o in bpy.context.scene.collection.objects:
        if o.name.startswith('t'): o.location.x -= .62
    say('S', 1012, 250, g, g, 0); [setattr(o.location, 'x', .62) for o in bpy.context.scene.collection.objects if o.name.startswith('t') and abs(o.location.x) < .01]; block(-.02, .02, -.05, .05, -.8, 1.35, g, (0, 0, 0), 0, 0)
    C = P(540, 930)
    for s in (-1, 1):
        at = lambda t, r=2.05: C + V((s * sin(t) * r, 0, -cos(t) * r)); tube([at(t / 40 * 2.35 + .12) for t in range(41)], .028, g)
        for i in range(15): t = .22 + i * .155; d = (pi / 2 - t) * -1; q = 1 - i * .028; [add(relief([drop(0, 0, 0, .5 * q, .1 * q)], g, .015, .02), at(t), (0, -(t if s > 0 else pi - t) - e * .62, 0)) for e in (-1, 1)]
    copy(flowerlet(g, 5, .3), C + V((0, -.1, -2.05)), s=.95); on('x'); area((-9, -15, 12), (0, 0, 0), 2600, '#FFF3E2', 5); area((12, -12, -2), (0, 0, 0), 900, '#FFFFFF', 8); finish('crest', (240, 620, 600, 600), 1.6, clear=True, wstr=.5)


if __name__ == '__main__':
    for w in PART.split(','): globals()[w]()
