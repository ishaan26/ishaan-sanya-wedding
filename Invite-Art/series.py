# Parts every function invite shares: carved doors, round ending, petal pictures, the family home
from bhajan_site import *
from things import block, mandap


def ink(col, n='ink', emit=0, rough=.35): return mat(n, col, rough, coat=.6 if not emit else 0, emit=emit)
def ringpts(c, R, n, y=0): return [c + V((cos(a / n * 2 * pi) * R, y, sin(a / n * 2 * pi) * R)) for a in range(n)]
def hide(tag, on=True):
    for o in bpy.context.scene.collection.objects:
        if o.get('L') == tag: o.hide_render = on
def shots(m, s):
    def q(n, tags, d, k=.75, **kw): shoot(OUT, m, f'{s}_{n}', tags, d, k, **kw)
    return q


def doors(kind, main, dark, motif, lock, world, trim=None, lights=((4300, '#FFE6C8'), (1500, '#B9B4FF')), cards=WARM, wstr=.4):
    """two carved leaves: a tall arch between square panels, half the lock on each"""
    m = begin(); on('door'); a_, b_ = main(), dark(); g = trim or gold; filled(RECT, [], 1, .1, 0, b_); sg = motif(g()); fw = flowerlet(g(), 8, .42); bd = add(sphere(.07, g(), 12), (0, 99, 0)); st = add(sphere(.17, g(), 18, (1, .7, 1)), (0, 99, 0))
    box = lambda x0, y0, x1, y1: [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]; PY = ((-560, -60), (30, 440), (1480, 1890), (1980, 2480))
    def rail(x0, y0, x1, y1, w=.06): tube([P(a, b, .0) for a, b in box(x0, y0, x1, y1)], w, g(), True)
    for s in (0, 1):
        L = lambda a, b: (540 + a, 540 + b) if s else (540 - b, 540 - a); x0, x1 = L(14, 700); sp = 760 if kind != 'mandap' else 620; A = arch(kind, *L(70, 470), sp, 1390)
        filled(box(x0, -1200, x1, 3200), [box(L(70, 470)[0], y0, L(70, 470)[1], y1) for y0, y1 in PY] + [A], .35, .35, .05, a_)
        for y0, y1 in PY:
            a, b = L(70, 470); rail(a, y0, b, y1); rail(a + 26, y0 + 26, b - 26, y1 - 26, .03); c = P((a + b) / 2, (y0 + y1) / 2, .75); copy(fw, c, (0, 0, 0), 3.1); [copy(sg, c + V((i * 1.35, .05, j * 1.45)), (0, 0 if j > 0 else pi, 0), 1) for i in (-1, 1) for j in (-1, 1)]
        tube([P(x, y, 0) for x, y in A] + [P(*A[0], 0)], .07, g()); [copy(bd, P(x, y, -.06)) for x, y in resample(arch(kind, L(70, 470)[0] - 16, L(70, 470)[1] + 16, sp - (16 if kind == 'mandap' else 0), 1390)[1:-1], 19)]
        cx = sum(L(70, 470)) / 2; [copy(sg, P(cx + (c - 1.5) * 92 + (r % 2) * 46, 760 + r * 100, .8), (0, 0, 0), .8) for r in range(7) for c in range(4) if abs((c - 1.5) * 92 + (r % 2) * 46) < 160]
        bx = L(505, 505)[0]; [copy(st, P(bx, -500 + i * 105, -.02)) for i in range(29)]; e = L(22, 22)[0]; tube([P(e, -1200, -.02), P(e, 3200, -.02)], .07, g()); [copy(bd, P(L(42, 42)[0], -600 + i * 22, -.02)) for i in range(140)]; [copy(sg, P(L(610, 610)[0], -500 + i * 170, -.04), (0, 0, 0), 1.2) for i in range(18)]
    lock(P(540, 960, -.1)); on('x'); (p0, c0), (p1, c1) = lights; area((-12, -15, 13), (0, 0, 0), p0, c0, 3.5); area((12, -14, -3), (0, 0, 0), p1, c1, 8); studio(cards, 3, 3); setup(SM, world, wstr); shoot(OUT, m, 'door', 'door', 26.4, .85, solid=True); end(m, 'door')


def plate(C, m=None, R=2.2):
    lathe('plate', [(0, .25), (1.5, .25), (1.95, .18), (2.15, 0), (2.2, -.3)], m or brass(), 120, .03, 24, C, R / 2.2, (pi / 2, 0, 0)); tube(ringpts(C, 1.98 * R / 2.2, 90, -.22), .06, gold(), True)


def ending(ground, disc, lines, world, lights=((3200, '#FFE6CC'), (1200, '#C9C4FF')), cards=WARM, wstr=.4):
    """a round shield for the closing words; the turning rings of flowers are added by the site"""
    m = begin(); on('bg'); ground(); on('disc'); T = P(540, 960, .6); lathe('en', [(0, .05), (4.3, .05), (4.4, 0)], disc(), 140, loc=T, rot=(pi / 2, 0, 0)); [tube(ringpts(T, R, 140, -.08), w, gold(), True) for R, w in ((4.4, .1), (4.12, .035))]
    b = add(sphere(.06, gold(), 10), (0, 99, 0)); [copy(b, p) for p in ringpts(T, 4.26, 80, -.12)]
    on('words'); [say(t, py, s, c(), old() if e else None, .3, f) for t, py, s, c, e, f in lines]
    on('x'); area((-13, -12, 13), (0, 0, 0), lights[0][0], lights[0][1], 3); area((12, -14, -2), (0, 0, 0), lights[1][0], lights[1][1], 8); studio(cards, 3, 2); setup(SM, world, wstr); q = shots(m, 'd'); q('bg', 'bg', 26.5, .7, solid=True); q('disc', 'disc', 26.4, .9); q('words', 'words', 26.1, 1.15); end(m, 'd')


# ---------- small pictures for the air and the rings
def pet(c, l=1.7, w=.46, cup=.5, curl=.2, r=.1): return lambda x, z: (lambda vf: add(mesh('p', [(a, b - l / 2, d) for a, b, d in vf[0]], vf[1], mat('pt' + c, c, .5, sss=.3)), (x, 0, z), (pi / 2 + .2, r, 0)))(petal(l, w, cup, curl, 12, 8, tip=1))
def up(o, s, t=0): return lambda x, z: copy(o(), V((x, 0, z)), (pi / 2 + t, 0, 0), s)
def gem(c, s=1): return lambda x, z: (lambda o: copy(o, V((x, 0, z)), (-.12, 0, .1), 2.6 * s))(relief([[(0, .3), (.3, 0), (0, -.3), (-.3, 0)]], mat('gm' + c, c, .15, .35, emit=.35), .03, .06))
def laddoo(i=0):
    """a boondi laddoo: a ball of small sweet pearls, with a few green pistachio bits. It sits on z = 0"""
    r_ = random.Random(40 + i); n, g = 120, pi * (3 - 5 ** .5); v, f, mi = [], [], []; b = sphere(1, None, 10); bv = [p.co.copy() for p in b.data.vertices]; bf = [tuple(p.vertices) for p in b.data.polygons]
    def ball(c, r, k): o = len(v); v.extend(c + q * r for q in bv); f.extend(tuple(a + o for a in t) for t in bf); mi.extend([k] * len(bf))
    c0 = Vector((0, 0, .36)); ball(c0, .33, 0)
    for k in range(n): z = 1 - (k + .5) / n * 2; q = (1 - z * z) ** .5; a = k * g; ball(c0 + Vector((cos(a) * q, sin(a) * q, z * .95)) * (.335 + r_.uniform(-.012, .014)), r_.uniform(.062, .078), 2 if r_.random() < .05 else k % 2)
    o = mesh('ladd', v, f); [o.data.materials.append(m) for m in (mat('boon1', '#F08A12', .38, coat=.25), mat('boon2', '#FFB02A', .38, coat=.25), mat('pista', '#7FA63A', .6))]; o.data.polygons.foreach_set('material_index', mi); return add(o, (0, 99, 0))


def heap(at, md, s=1, flat=False):
    """a plate piled with laddoos. flat: the plate faces the camera instead of lying on the floor"""
    for R, n, z in ((1.4, 10, .22), (.78, 6, .3), (0, 1, .4), (1.02, 7, .78), (.36, 3, .86), (0, 1, 1.3)):
        for k in range(n): a = (k + z) / n * 2 * pi; p = Vector((cos(a) * R, sin(a) * R, z)) * s; copy(md[k % 3], Vector(at) + (Vector((p.x, -p.z, p.y)) if flat else p), (pi / 2 if flat else 0, 0, 0 if flat else k), s * 1.12)


def lampcell(x, z):
    R = (pi / 2, 0, 0); lathe('d', [(0, 0), (.42, .06), (.72, .4), (.84, .44), (.76, .36), (.45, .25), (0, .2)], mat('clay', '#B4522A', .75, bump=.3, bscale=9), loc=(x, 0, z), rot=R); lathe('o', [(0, .34), (.66, .34)], mat('oil', '#F0B040', .08, coat=1, emit=.5), loc=(x, 0, z), rot=R); copy(sphere(.2, mat('fl9', '#FFE08A', 1, emit=1.3, pure=True), 16, (1, 1, 1.5)), V((x, -.6, z)))
def cells(L): begin(); on('x'); area((-9, -14, 12), (0, 0, 0), 2600, '#FFF1DE', 4); studio(WARM, 2, 1.5); Y.atlas(OUT, L)


# ---------- the house both home functions are held at
def trees(y, c, n, w, spots, base, lf=None):
    o = leafy(mat('tr' + c, c, .8, emit=.2, vary=.25), 1, .3); tr = mat('trunk', '#7A5A3A', .9, emit=.1)
    for tx, ty, r in spots:
        for i in range(n): a, q = rnd.uniform(0, 6.28), r * rnd.random() ** .5; copy(o, P(tx + cos(a) * q, ty + sin(a) * q * .85, y + rnd.uniform(-.8, .8)), (rnd.uniform(0, 3), rnd.uniform(0, 3), rnd.uniform(0, 6)), w * rnd.uniform(.7, 1.2))
        a, b = P(tx, ty, y), P(tx, base, y); tube([a.lerp(b, t / 6) + V((sin(t * 1.4) * .08, 0, 0)) for t in range(7)], .13, tr)


def home(y, base, wall, trim, door, fl, mo):
    """two floors, a balcony, a flower toran on the door and the number on the gatepost"""
    X, W = 540, 285; r = lambda x0, y0, x1, y1: [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]; glow = mat('hwin', '#FFCF85', 1, emit=1.1); g1, g2, top = base - 30, base - 205, base - 372
    ar = lambda cx, b, w, h: [(cx - w, b), (cx - w, b - h * .62), (cx - w * .7, b - h * .86), (cx, b - h), (cx + w * .7, b - h * .86), (cx + w, b - h * .62), (cx + w, b)]
    filled(r(X - W, g2, X + W, g1), [ar(X, g1 + 1, 46, 138)] + [ar(X + s * x, g1 - 34, 25, 82) for s in (-1, 1) for x in (122, 212)], y, .3, .03, wall); filled(r(X - W + 26, top, X + W - 26, g2), [ar(X + q * 92, g2 - 22, 24, 92) for q in (-2, -1, 0, 1, 2)], y + .5, .3, .03, wall)
    filled(r(X - W + 5, top + 5, X + W - 5, g1), [], y + 1.2, .05, 0, glow); [tube([P(a, b, y - .34 + o) for a, b in q], .035, trim) for q, o in [(ar(X, g1, 46, 138), 0)] + [(ar(X + s * x, g1 - 34, 25, 82), 0) for s in (-1, 1) for x in (122, 212)] + [(ar(X + q * 92, g2 - 22, 24, 92), .5) for q in (-2, -1, 0, 1, 2)]]
    for s in (-1, 1): filled([(X + s * 2, g1 - 130), (X + s * 43, g1 - 88), (X + s * 43, g1), (X + s * 2, g1)], [], y + .5, .05, .01, door); copy(sphere(.05, gold(), 10), P(X + s * 10, g1 - 55, y + .35))
    for a, b, h, o in ((W + 22, g2, 9, -.5), (W + 4, top, 8, 0), (W + 30, g1 + 8, 12, -.9), (W + 60, base + 2, 14, -1.6)): filled(r(X - a, b - h, X + a, b + h), [], y + o, .5, .03, trim)
    tube([P(X - W, g2 - 46, y - .9), P(X + W, g2 - 46, y - .9)], .05, trim); [tube([P(X - W + i * 19, g2 - 46, y - .9), P(X - W + i * 19, g2 - 6, y - .9)], .028, trim) for i in range(31)]
    for i in range(6): string(P(X - W + i * 95, top + 12, y - .9), P(X - W + (i + 1) * 95, top + 12, y - .9), .4, fl, .2, .34)
    string(P(X - 62, g1 - 140, y - .8), P(X + 62, g1 - 140, y - .8), .3, fl, .16, .32); [hang(P(X + s * 62, g1 - 140, y - .8), 1.35, mo, fl[0], .34) for s in (-1, 1)]; [hang(P(X + s * 270, g2 + 4, y - 1.1), 1.5, mo, fl[1], .34) for s in (-1, 1)]
    for s in (-1, 1): filled(r(X + s * 330 - 24, base - 150, X + s * 330 + 24, base), [], y - 1.6, .3, .04, wall); copy(sphere(.26, trim, 20), P(X + s * 330, base - 168, y - 1.6)); filled(r(X + s * 330 - 30, base - 154, X + s * 330 + 30, base - 144), [], y - 1.6, .4, .02, trim)
    filled(r(X - 48, top - 36, X + 48, top - 4), [], y - .2, .12, .02, trim); kit.words('1155', top - 11, 30, mat('num', '#FFF1CF', .4, emit=.6), mat('num', '#FFF1CF', .4, emit=.6), y - .36, .005, font=kit.FONT['j'])
    pot = mat('pot', '#A9502C', .7, bump=.3); lf = leafy(mat('potl', '#3B7A38', .5, vary=.25, coat=.2), .6, .12)
    for px in (X - 250, X - 170, X + 170, X + 250):
        p = P(px, base - 4, y - 2); lathe('pot', [(0, 0), (.2, 0), (.3, .4), (.34, .42), (.3, .38)], pot, 28, loc=p); [copy(lf, p + V((0, 0, .38)), (.5 + (i % 3) * .35, 0, i * .7), 1.1) for i in range(16)]; [copy(fl[i % 2], p + V((cos(i * 1.6) * .25, -.15 + sin(i * 1.6) * .15, .75 + (i % 2) * .16)), (pi / 2 - .5, i, 0), .26) for i in range(4)]


def run(parts):
    for n, f in parts.items():
        if PART in ('all', n) or n in PART.split(','): f()
