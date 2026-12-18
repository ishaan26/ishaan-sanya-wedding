# python bhajan_site.py <out> [part or all] [samples] : every layer of the Bhajan Sandhya invite
import sys, os, json
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
import layers as Y
from layers import on, shoot, setup, flames
import kit
from kit import *
from things import instruments
V = Vector
OUT = sys.argv[1]; PART = sys.argv[2] if len(sys.argv) > 2 else 'all'; SM = int(sys.argv[3]) if len(sys.argv) > 3 else 160; os.makedirs(OUT, exist_ok=True)


def begin(): reset(); Y.FL.clear(); kit.fonts(os.path.join(here, 'fonts')); return dict(layers={}, flames=[], bells=[])
def end(m, n): json.dump(m, open(f'{OUT}/{n}.json', 'w'))
def say(t, py, s, m, e=None, y=-.8, f='u'): o = kit.words(t, py, s, m, e if f == 'u' else m, y, .07 if f == 'u' else .012, font=kit.FONT[f]); o.visible_shadow = o.visible_glossy = o.visible_diffuse = False; return o
cream = lambda: mat('ink', '#FFF1CF', .4, emit=.8)
amber = lambda: mat('ink2', '#FFC85E', .35, 0, emit=.55)
flowers = lambda: ([marigold('#F59A12', 'a'), marigold('#E2560F', 'b')], mogra(), [lotus('#F07FAE', 'p'), lotus('#FFE1EA', 'w')])


def river(sky_cols, moon, temples, gate_f, gate_b, sf, gc, dia, lot):
    """the ghat: sky, temples, water, two gates"""
    on('sky'); sky(sky_cols, 46, 1); moon()
    for y, c, L in temples:
        on('t1' if y > 30 else 't2')
        for px, s in L:
            b = P(px, 1150, y); b.z = -6.95; m = mat('far' + c, c, .9, emit=.28); lathe('shikhara', [(1.5, 0), (1.5, .8), (1.75, .85), (1.75, 1), (1.45, 1.1), (1.4, 2), (1.15, 3.3), (.75, 4.6), (.4, 5.3), (.5, 5.45), (.5, 5.65), (.2, 5.8), (.08, 6.2), (.04, 6.9), (0, 7)], m, 48, .12, 16, b, s * 1.5)
            if y < 30: [copy(M.setdefault('_w', add(sphere(.11, mat('lampwin', '#FFC25A', 1, emit=3), 10), (0, 99, 0))), b + V((q * s * 1.2, -2.3 * s, 1.8 * s))) for q in (-.5, 0, .5)] # small lamps in the temple windows
    on('water'); plane(-6.9, mat('water', gc[0], .06, coat=1, bump=.35, bscale=1.6), 0, 46)
    fl, mo, pk = flowers(); pad = mat('pad', '#1F6B52', .4, coat=.5, vary=.2)
    for px, y, s, i in lot:
        on('lot1' if y < 7 else 'lot2'); q = V(((px - 540) / 100 * k(y), y, -6.86)); copy(pk[i], q, (0, 0, rnd.uniform(0, 6)), s); lathe('pad', [(0, .015), (.9, .02), (1.25, .05), (1.3, .08)], pad, 40, loc=q + V((.7, .3, 0)), s=s)
    for px, y in dia: on('lot1' if y < 7 else 'lot2'); diya(V(((px - 540) / 100 * k(y), y, -6.88)), .66, 30)
    on('gateb'); gate('temple', 140, 940, 640, 4.4, gate_b, None, 3, mm=sf); on('gate'); gate('temple', 66, 1014, 665, 0, gate_f, sprig(gold()), 4, pitch=165, mm=gc[1])
    return fl, mo, pk


def garland(fl, mo, py=120, peak=60, d=1.5):
    on('toran'); string(P(-60, py, -1.2), P(540, peak, -1.2), d, fl, .33, .58); string(P(540, peak, -1.2), P(1140, py, -1.2), d, fl, .33, .58); copy(fl[0], P(540, peak, -1.4), (pi / 2, 0, 0), 1.25)
    for px in (190, 400, 680, 890): hang(P(px, -690, -1), (1.5 if 300 < px < 800 else 2.6) + 7.3, mo, fl[0], .5)


def ghat_steps(back=1.2):
    on('steps'); st = mat('stone', '#6E3B52', .7, bump=.5, bscale=4)
    for z, yf in ((-6.62, -2.4), (-7.6, -4.4), (-8.7, -6.6)):
        add(mesh('st', [(-14, yf, -18), (14, yf, -18), (14, yf, z), (-14, yf, z), (14, back, z), (-14, back, z)], [(0, 1, 2, 3), (3, 2, 4, 5)], st, False)); tube([V((-14, yf - .02, z - .03)), V((14, yf - .02, z - .03))], .05, gold())


WARM = ['#FFD9A0', '#FFFFFF', '#FFB07A', '#C9B8FF', '#FFE9C8', '#FF9A6A']


def river_shots(m, s, bells, floor=True):
    q = lambda n, *a, **kw: shoot(OUT, m, s + n, *a, **kw)
    q('sky', 'sky water', 36, .6, solid=True); q('t1', 't1', 35.2, .6); q('t2', 't2', 34, .6); q('floor', 'water', 0, .75, floor=-6.9); q('lot2', 'lot2', 35); q('lot1', 'lot1', 31); q('gateb', 'gateb', 31); q('gate', 'gate', 26.6); q('toran', 'toran', 25.3, swing=1)
    for i in range(bells): q(f'bell{i}', f'bell{i}', 24.9, swing=1, bell=i)


def title():
    m = begin(); ind = mat('indigo', '#20245E', .55, bump=.35, bscale=5); pl = mat('plum', '#5A2A6B', .55, bump=.35, bscale=5); sf = mat('saff', '#D9702A', .6, bump=.3)
    fl, mo, pk = river([(0, '#C23B2E'), (.3, '#FF9A4A'), (.39, '#FFB65E'), (.5, '#B23A68'), (.64, '#7A2A68'), (1, '#2A2566')], lambda: add(sphere(2.7, mat('moon', '#FFE3A0', 1, emit=1.5), 64), P(540, 1085, 42), s=1.6),
        ((38, '#B5507A', ((170, .8), (900, .95), (640, .5))), (32, '#7A3570', ((60, 1.1), (330, .62), (1010, 1.2))), (27, '#43275F', ((210, .85), (850, .8)))), ind, pl, sf, ('#1C1B4A', mat('ind2', '#151844', .55)),
        ((540, 2.5), (400, 5.5), (690, 6.6), (560, 8), (330, 10.5), (780, 9.4), (470, 12.5), (620, 13.5), (380, 17), (700, 17), (545, 20)), ((300, 3, 1, 0), (790, 4.5, .95, 1), (420, 9, 1, 1), (660, 10, 1.05, 0), (520, 15, 1.2, 0), (250, 14, 1.1, 1), (840, 13, 1.1, 0)))
    for i, (px, py, s) in enumerate(((118, 330, .86), (262, 215, .72), (818, 215, .72), (962, 330, .86))): on(f'bell{i}'); bell(P(px, py, -1.5), s, 14)
    garland(fl, mo); ghat_steps(); on('music'); instruments(fl)
    on('lamps')
    for px, y, z, s in ((90, -1.6, -6.62, 1.1), (235, -1.9, -6.62, .78), (990, -1.6, -6.62, 1.1), (845, -1.9, -6.62, .78), (170, -3.5, -7.6, .95), (910, -3.5, -7.6, .95), (380, -3.6, -7.6, .7), (700, -3.6, -7.6, .7), (540, -3.6, -7.6, .7)): diya(V(((px - 540) / 100 * k(y), y, z)), s, 34)
    on('steps'); [copy(fl[i % 2], V((rnd.choice((-1, 1)) * rnd.uniform(1.9, 4.4), y, z + .1)), (rnd.uniform(0, 1.2), 0, rnd.uniform(0, 6)), rnd.uniform(.28, .46)) for i in range(34) for y in [rnd.uniform(-4.3, -.6)] for z in [-7.6 if y < -2.4 else -6.62]]
    on('words'); say('You are invited to', 455, 44, cream(), f='j'); say('Bhajan', 640, 196, amber(), old()); say('Sandhya', 825, 206, cream(), old())
    on('x'); area((-12, -17, 13), (0, 1, 0), 4200, '#FFE9D6', 5); area((12, -14, 4), (0, 0, -1), 1900, '#A9A4FF', 8); studio(WARM, 3, 3)
    setup(SM, '#8C6BC0', .35); river_shots(m, 'a_', 4); q = lambda n, *a, **kw: shoot(OUT, m, 'a_' + n, *a, **kw)
    q('steps', 'steps', 23.4); q('lamps', 'lamps', 23.2); q('music', 'music', 23.3, 1); q('words', 'words', 25.6, 1.1); flames(m, 'a'); end(m, 'a')


def thali():
    m = begin(); on('wall'); filled(RECT, [], 1.2, .1, 0, mat('indigo', '#2A2E78', .6, bump=.3, bscale=4)); gm = sprig(gold())
    for r in range(-6, 22):
        for c in range(-1, 10):
            if not (1340 < 10 + r * 122 < 1700 and abs((c - 4) * 150 + (r % 2) * 75) < 400): copy(gm, P(540 + (c - 4) * 150 + (r % 2) * 75, 10 + r * 122, 1.05), s=.85)
    T = P(540, 830, .5); on('ring'); tube([T + V((cos(a / 120 * 2 * pi) * 4.62, -.35, sin(a / 120 * 2 * pi) * 4.62)) for a in range(120)], .13, gold(), True)
    lathe('thali', [(2.96, .02), (3.3, 0), (3.75, .05), (4.3, .22), (4.62, .42), (4.7, .4), (4.5, .1)], brass(), 160, loc=T, rot=(pi / 2, 0, 0)); on('disc'); lathe('enamel', [(0, .05), (3.0, .05), (3.05, .03)], mat('plum', '#4A1B52', .35, coat=.8, bump=.1), 120, loc=T, rot=(pi / 2, 0, 0))
    on('ring'); tube([T + V((cos(a / 120 * 2 * pi) * 3.05, -.1, sin(a / 120 * 2 * pi) * 3.05)) for a in range(120)], .09, gold(), True)
    for R, n, s in ((3.12, 64, 1), (4.62, 96, 1.2)): b = add(sphere(.06, gold(), 10), (0, 99, 0)); [copy(b, T + V((cos(i / n * 2 * pi) * R, -.14 if R < 4 else -.48, sin(i / n * 2 * pi) * R)), s=s) for i in range(n)]
    fl, mo, pk = flowers()
    for i in range(11): a = pi / 2 + i / 11 * 2 * pi; diya(T + V((cos(a) * 3.82, -.75, sin(a) * 3.82 - .3)), .92, 26); a += pi / 11; copy(fl[0], T + V((cos(a) * 3.82, -.4, sin(a) * 3.82)), (pi / 2, a, 0), .55)
    on('ask'); say('Light', 790, 150, amber(), old(), .3); say('a diya', 920, 150, amber(), old(), .3)
    on('date'); say('4', 800, 400, amber(), old(), .3); say('February', 985, 118, cream(), None, .3); say('Thursday', 1045, 40, cream(), None, .3, 'j')
    on('time'); say('5:30 to 8:30 PM', 1470, 112, cream(), None, .9); say('The Lalit', 1590, 100, cream(), None, .9); say('IT Park, Chandigarh', 1655, 46, cream(), None, .9, 'j')
    on('lotus')
    for px, py, s, i in ((70, 1850, 1.7, 0), (1010, 1850, 1.7, 0), (245, 1885, 1.25, 1), (835, 1885, 1.25, 1), (400, 1905, .9, 0), (680, 1905, .9, 0), (-60, 2010, 1.8, 1), (1140, 2010, 1.8, 1), (160, 2040, 1.7, 0), (920, 2040, 1.7, 0), (360, 2040, 1.5, 1), (720, 2040, 1.5, 1), (540, 2030, 1.6, 0), (60, 2190, 1.9, 1), (300, 2200, 1.9, 0), (540, 2200, 1.8, 1), (780, 2200, 1.9, 0), (1020, 2190, 1.9, 1)): copy(pk[i], P(px, py, -.6 - (py - 1850) / 600), (pi / 2 - .5, 0, 0), s)
    for i, px in enumerate((70, 1010)): on(f'bell{i}'); bell(P(px, 520, -.3), .62, 0); hang(P(px, -690, -.3), 11.3, mo, fl[0], .6)
    on('toran'); [hang(P(px, -690, -.3), 9.7, mo, fl[0], .6) for px in (190, 890)]; string(P(-60, 30, -.5), P(540, 20, -.5), 1.3, fl, .36, .66); string(P(540, 20, -.5), P(1140, 30, -.5), 1.3, fl, .36, .66); copy(fl[0], P(540, 20, -.7), (pi / 2, 0, 0), 1.3)
    on('x'); A = [area((-12, -14, 12), (0, 0, 0), 2600, '#FFE4C4', 4), area((12, -14, -3), (0, 0, 0), 1300, '#FFD6E6', 8)]; studio(['#FFD9A0', '#FFFFFF', '#FFB07A', '#FFE9C8', '#FF9A6A'], 3, 2.5)
    setup(SM, '#8C6BC0', .35); q = lambda n, *a, **kw: shoot(OUT, m, 'b_' + n, *a, **kw)
    q('wall1', 'wall', 27.6, .6, solid=True); q('disc1', 'disc', 27, .75); q('ring1', 'ring', 26.8, .9); q('date', 'date', 26.5, 1.1); q('time', 'time', 27.2, 1.1); q('lotus', 'lotus', 25.6); q('toran', 'toran', 25.9, swing=1); [q(f'bell{i}', f'bell{i}', 25.8, swing=1, bell=i) for i in (0, 1)]
    # the same room before any lamp is lit
    for o in bpy.context.scene.collection.objects:
        if o.type == 'LIGHT' and o.data.type == 'POINT': o.data.energy = 0
    A[0].data.energy = 760; A[0].data.color = rgb('#C9C4FF')[:3]; A[1].data.energy = 420; bpy.context.scene.world.node_tree.nodes['Background'].inputs[1].default_value = .22
    for o in bpy.context.scene.collection.objects:
        if o.name.startswith('card'): o.hide_render = True
    q('wall0', 'wall', 27.6, .6, solid=True); q('disc0', 'disc', 27, .75); q('ring0', 'ring', 26.8, .9); q('ask', 'ask', 26.5, 1); a = m['layers']
    for n in ('wall', 'disc', 'ring'): print(n, a[f'b_{n}0']['r'], a[f'b_{n}1']['r'])
    flames(m, 'b'); end(m, 'b')


def venue():
    m = begin(); pl = mat('plum', '#5B1F55', .55, bump=.35, bscale=5); tl = mat('teal', '#1B5566', .55, bump=.35, bscale=5); sf = mat('rosew', '#C2557A', .6, bump=.3)
    def night():
        st = add(sphere(.06, mat('star', '#FFF3D0', 1, emit=4), 8), (0, 99, 0)); [copy(st, P(x, y, 44), s=rnd.uniform(.5, 1.7)) for x, y in [(rnd.uniform(-160, 1240), rnd.uniform(-300, 1110)) for _ in range(260)] if not (170 < x < 910 and 470 < y)]
    fl, mo, pk = river([(0, '#3D2A78'), (.4, '#6B3F8E'), (.52, '#3A2E7A'), (.72, '#1B1C56'), (1, '#0E0F38')], night,
        ((38, '#54408F', ((250, .8), (800, .9), (560, .5))), (32, '#3F2E78', ((90, 1.15), (420, .6), (980, 1.1), (690, .7))), (27, '#2A2058', ((190, .72), (890, .8)))), pl, tl, sf, ('#12153F', mat('pl2', '#3E123C', .55)),
        ((540, 3), (400, 4.6), (660, 5.4), (300, 6.6), (770, 6.4), (540, 7.5), (430, 9), (640, 10), (330, 11), (760, 12), (520, 13), (600, 16), (440, 17), (690, 19), (360, 20), (540, 22)), ((330, 2.6, .95, 1), (770, 3.2, 1, 0), (500, 5.6, .9, 0), (680, 8.5, 1, 1), (380, 8, 1, 0), (560, 11, 1.1, 1), (820, 10, 1.1, 0), (260, 12, 1.2, 1)))
    for i, (px, py, s) in enumerate(((100, 400, .95), (980, 400, .95))): on(f'bell{i}'); bell(P(px, py, -1.5), s, 14)
    garland(fl, mo, 90, 40, 1.3); ghat_steps(); on('lamps')
    for px, y, z, s in ((80, -1.6, -6.62, 1.05), (220, -1.9, -6.62, .8), (350, -2, -6.62, .7), (1000, -1.6, -6.62, 1.05), (860, -1.9, -6.62, .8), (730, -2, -6.62, .7), (130, -3.5, -7.6, .9), (950, -3.5, -7.6, .9), (290, -3.6, -7.6, .75), (790, -3.6, -7.6, .75), (450, -3.6, -7.6, .75), (630, -3.6, -7.6, .75)): diya(V(((px - 540) / 100 * k(y), y, z)), s, 34)
    on('float'); diya(P(540, 1500, 2), .9, 0)
    on('words'); say('at', 520, 44, cream(), f='j'); say('The Lalit', 690, 216, amber(), old()); say('IT Park, Chandigarh', 772, 48, cream(), f='j')
    on('x'); area((-12, -17, 13), (0, 1, 0), 3600, '#FFE9D6', 5); area((12, -14, 4), (0, 0, -1), 2000, '#A9A4FF', 8); studio(WARM, 3, 3)
    setup(SM, '#6C6BC0', .35)
    for o in bpy.context.scene.collection.objects:
        if o.get('L') == 'float': o.visible_glossy = o.visible_shadow = o.visible_diffuse = False
    river_shots(m, 'c_', 2); q = lambda n, *a, **kw: shoot(OUT, m, 'c_' + n, *a, **kw); q('steps', 'steps', 23.4); q('lamps', 'lamps', 23.2); q('words', 'words', 25.6, 1.1); q('float', 'float', 30, 1); flames(m, 'c'); end(m, 'c')


def ending():
    m = begin(); on('bg'); filled(RECT, [], 1.2, .1, 0, mat('pond', '#1C2F6B', .3, bump=.9, bscale=.9)); pad = mat('padb', '#1F6B52', .45, coat=.4, vary=.35)
    for i in range(80):
        a = rnd.uniform(0, 6.28); r = rnd.uniform(12.5, 17); o = lathe('pad', [(0, .05), (.8, .02), (1.2, .05), (1.28, .12)], pad, 36, loc=V((cos(a) * r, 1.0 - i * .001, sin(a) * r)), s=rnd.uniform(.6, 1.15), rot=(pi / 2, rnd.uniform(0, 6), 0))
    on('disc'); T = P(540, 960, .6); lathe('en', [(0, .05), (4.3, .05), (4.4, 0)], mat('plum', '#4A1B52', .4, coat=.6, bump=.12), 140, loc=T, rot=(pi / 2, 0, 0)); [tube([T + V((cos(a / 140 * 2 * pi) * R, -.08, sin(a / 140 * 2 * pi) * R)) for a in range(140)], w, gold(), True) for R, w in ((4.4, .1), (4.12, .035))]
    b = add(sphere(.06, gold(), 10), (0, 99, 0)); [copy(b, T + V((cos(i / 80 * 2 * pi) * 4.26, -.12, sin(i / 80 * 2 * pi) * 4.26))) for i in range(80)]
    on('words'); say('Join us for the', 742, 42, cream(), None, .3, 'j'); say('Bhajan Sandhya', 862, 120, amber(), old(), .3); say('The Lalit', 985, 104, cream(), None, .3); say('4 February 2027', 1088, 78, cream(), None, .3); say('5:30 to 8:30 PM', 1168, 46, cream(), None, .3, 'j')
    on('x'); area((-13, -12, 13), (0, 0, 0), 3200, '#FFE6CC', 3); area((12, -14, -2), (0, 0, 0), 1200, '#C9C4FF', 8); studio(WARM, 3, 2)
    setup(SM, '#8C8BD0', .4); shoot(OUT, m, 'd_bg', 'bg', 26.5, .7, solid=True); shoot(OUT, m, 'd_disc', 'disc', 26.4, .9); shoot(OUT, m, 'd_words', 'words', 26.1, 1.15); end(m, 'd')


def doors():
    m = begin(); on('door'); ind = mat('indigo', '#20245E', .5, bump=.35, bscale=5); dk = mat('ind2', '#151844', .5, bump=.3); pl = mat('plum', '#5A2A6B', .5, bump=.3); filled(RECT, [], 1, .1, 0, dk); sg = sprig(gold()); fw = flowerlet(gold(), 8, .42); bd = add(sphere(.07, gold(), 12), (0, 99, 0)); st = add(sphere(.17, brass(), 18, (1, .7, 1)), (0, 99, 0))
    box = lambda x0, y0, x1, y1: [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    def rail(x0, y0, x1, y1, w=.06): tube([P(a, b, .0) for a, b in box(x0, y0, x1, y1)], w, gold(), True)
    for s in (0, 1): # each leaf: a tall temple arch between square panels
        L = lambda a, b: (540 + a, 540 + b) if s else (540 - b, 540 - a); x0, x1 = L(14, 700); filled(box(x0, -1200, x1, 3200), [box(L(70, 470)[0], y0, L(70, 470)[1], y1) for y0, y1 in ((-560, -60), (30, 440), (1480, 1890), (1980, 2480))] + [arch('temple', *L(70, 470), 760, 1390)], .35, .35, .05, ind)
        for y0, y1 in ((-560, -60), (30, 440), (1480, 1890), (1980, 2480)):
            a, b = L(70, 470); rail(a, y0, b, y1); rail(a + 26, y0 + 26, b - 26, y1 - 26, .03); c = P((a + b) / 2, (y0 + y1) / 2, .75); copy(fw, c, (0, 0, 0), 3.1); [copy(sg, c + V((i * 1.35, .05, j * 1.45)), (0, 0 if j > 0 else pi, 0), 1) for i in (-1, 1) for j in (-1, 1)]
        A = arch('temple', *L(70, 470), 760, 1390); tube([P(x, y, 0) for x, y in A] + [P(*A[0], 0)], .07, gold()); [copy(bd, P(x, y, -.06)) for x, y in resample(arch('temple', L(70, 470)[0] - 16, L(70, 470)[1] + 16, 760, 1390)[1:-1], 19)]
        cx = sum(L(70, 470)) / 2; [copy(sg, P(cx + (c - 1.5) * 92 + (r % 2) * 46, 760 + r * 100, .8), (0, 0, 0), .8) for r in range(7) for c in range(4) if abs((c - 1.5) * 92 + (r % 2) * 46) < 160]
        bx = L(505, 505)[0]; [copy(st, P(bx, -500 + i * 105, -.02)) for i in range(29)]; e = L(22, 22)[0]; tube([P(e, -1200, -.02), P(e, 3200, -.02)], .07, gold()); [copy(bd, P(L(42, 42)[0], -600 + i * 22, -.02)) for i in range(140)]; [copy(sg, P(L(610, 610)[0], -500 + i * 170, -.04), (0, 0, 0), 1.2) for i in range(18)]
    # the lotus lock: half on each leaf
    C = P(540, 960, -.1); lathe('plate', [(0, .25), (1.5, .25), (1.95, .18), (2.15, 0), (2.2, -.3)], brass(), 120, .03, 24, C, 1, (pi / 2, 0, 0)); [tube([C + V((cos(a / 90 * 2 * pi) * 1.98, -.22, sin(a / 90 * 2 * pi) * 1.98)) for a in range(90)], .06, gold(), True)]
    copy(lotus('#F07FAE', 'p'), C + V((0, -.3, 0)), (pi / 2, 0, 0), 1.95); copy(marigold('#FFC23A', 'y'), C + V((0, -.95, 0)), (pi / 2, 0, 0), .75)
    on('x'); area((-12, -15, 13), (0, 0, 0), 4300, '#FFE6C8', 3.5); area((12, -14, -3), (0, 0, 0), 1500, '#B9B4FF', 8); studio(WARM, 3, 3); setup(SM, '#8C6BC0', .4); shoot(OUT, m, 'door', 'door', 26.4, .85, solid=True); end(m, 'door')


def petals():
    m = begin(); pm = lambda c: mat('pt' + c, c, .5, sss=.3)
    def pet(c, l, w, cup, curl, r): return lambda x, z: (lambda vf: add(mesh('p', [(a, b - l / 2, d) for a, b, d in vf[0]], vf[1], pm(c)), (x, 0, z), (pi / 2 + .2, r, 0)))(petal(l, w, cup, curl, 12, 8, tip=1))
    def up(o, s, t=0): return lambda x, z: copy(o(), V((x, 0, z)), (pi / 2 + t, 0, 0), s)
    def dy(x, z): diya(V((x, 0, z)), 1.1, 0, False) ; o = [q for q in bpy.context.scene.collection.objects if q.location.x > 90]
    def lamp(x, z):
        c = mat('clay', '#B4522A', .75, bump=.3, bscale=9); R = (pi / 2, 0, 0); lathe('d', [(0, 0), (.42, .06), (.72, .4), (.84, .44), (.76, .36), (.45, .25), (0, .2)], c, loc=(x, 0, z), rot=R); lathe('o', [(0, .34), (.66, .34)], mat('oil', '#F0B040', .08, coat=1, emit=.5), loc=(x, 0, z), rot=R); copy(sphere(.2, mat('fl9', '#FFE08A', 1, emit=1.3, pure=True), 16, (1, 1, 1.5)), V((x, -.6, z)))
    L = marigold
    on('x'); area((-9, -14, 12), (0, 0, 0), 2600, '#FFF1DE', 4)
    Y.atlas(OUT, [pet('#F07FAE', 1.7, .46, .5, .2, .1), pet('#E85F97', 1.6, .5, .4, .3, -.1), pet('#FFD3E1', 1.7, .44, .5, .25, 0), pet('#F59A12', 1.3, .4, .4, .2, .1), up(lambda: L('#EE7A12', 'o'), 1.7), up(lambda: L('#FFC02E', 'y'), 1.7), up(lambda: (mat('mariw', '#FFFDF6', .5, sss=.3, emit=.35), L('#FFFDF6', 'w'))[1], 1.7), up(lambda: lotus('#F07FAE', 'p'), .92), up(lambda: lotus('#FFE1EA', 'w'), .92), pet('#2F7A44', 1.8, .4, .4, .15, 0), lamp, pet('#C23A78', 1.7, .42, .5, .2, 0)]); bpy.context.scene


if __name__ == '__main__':
    for n, f in dict(a=title, b=thali, c=venue, d=ending, door=doors, petals=petals).items():
        if PART in ('all', n): f()
