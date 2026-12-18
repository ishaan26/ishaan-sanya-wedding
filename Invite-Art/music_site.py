# python music_site.py <out> [parts or all] [samples] : Musical Night, a mirror hall, a sitar that moves the lights, a record that spins up the date
from series import *
W_ = lambda: ink('#FFF3D6', 'iw', .85, .4); A_ = lambda: ink('#FFB45E', 'iy', .75, .4)
CS = ['#FF3D7F', '#FF7A3D', '#FFC23D', '#3DD6B0', '#4A8CFF']; FZ = -7.2
CARDS = ['#FF5FA8', '#FFD9A0', '#FFFFFF', '#6FE3D0', '#FFB04A', '#FFFFFF', '#8F8CFF', '#FFE0B0']
night = lambda: mat('night', '#34143F', .35, coat=.4, bump=.2, bscale=5); emer = lambda: mat('emer', '#12645F', .5, bump=.2, bscale=5); mag = lambda: mat('mag', '#9A1F68', .38, coat=.5, bump=.2, bscale=5); mir = lambda: mat('mirror', '#E8EEF2', .03, 1)
def tilemotif(_=None): return relief([[(.0, .3), (.3, 0), (0, -.3), (-.3, 0)]], mat('mirror2', '#CFE9EE', .08, 1, emit=.28), .02, .05)


def lantern(i, px, py, y, c):
    on(f'bell{i}'); p = P(px, py, y); lathe('lan', [(.06, -.95), (.2, -.8), (.55, -.35), (.62, .1), (.42, .55), (.2, .75)], mat('gl' + c, c, .15, trans=.55, emit=.9), 12, loc=p, s=1.05); light(p + V((0, -.9, 0)), 45, c, .3); tube([p + V((0, 0, .7)), p + V((0, 0, 18))], .03, gold())
    for z, r in ((-.35, .56), (.1, .635), (.55, .43)): tube([p + V((cos(j / 12 * 2 * pi) * r, sin(j / 12 * 2 * pi) * r, z)) for j in range(12)], .035, gold(), True)
    lathe('cap', [(.46, .55), (.4, .7), (.16, .95), (.05, 1.2), (0, 1.3)], gold(), 24, loc=p); copy(sphere(.1, gold(), 12), p + V((0, 0, -1.05)))


def hall(clear):
    on('sky'); t = mesh('tile', [(-.5, 0, -.5), (.5, 0, -.5), (.5, 0, .5), (-.5, 0, .5), (0, -.16, 0)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)], mir(), False); add(t, (0, 99, 0)); filled(RECT, [], 19, .1, 0, mat('velv', '#4E1250', .6, sheen=.6, bump=.2))
    for r in range(-8, 30):
        for c in range(19):
            x, y = 540 + (c - 9) * 78 + (r % 2) * 39, 60 + r * 78
            if not clear(x, y): copy(t, P(x, y, 18.4), (rnd.uniform(-.2, .2), pi / 4, rnd.uniform(-.2, .2)), .3)
    on('floor'); plane(FZ, mat('gloss', '#12080F', .05, coat=1), -14, 19)
def gates():
    on('gateb'); gate('sheesh', 138, 942, 620, 4, mag(), None, 3, mm=emer()); on('gate'); gate('sheesh', 64, 1016, 650, 0, emer(), tilemotif(), 4, 'pearl', 150, night())
def lanterns(): [lantern(i, *a) for i, a in enumerate(((110, 380, -1.6, '#E0307A'), (262, 250, -1.2, '#1FB59A'), (818, 250, -1.2, '#FF9A2E'), (970, 380, -1.6, '#5B6CFF')))]
def stage():
    on('steps'); st = mat('stage', '#6A1350', .3, coat=.8)
    for z, yf in ((-7.1, -3.4), (-8.1, -5.6)): add(mesh('st', [(-14, yf, -18), (14, yf, -18), (14, yf, z), (-14, yf, z), (14, .9, z), (-14, .9, z)], [(0, 1, 2, 3), (3, 2, 4, 5)], st, False)); tube([V((-14, yf - .02, z - .03)), V((14, yf - .02, z - .03))], .05, gold())
    b = add(sphere(.07, mat('pearl', '#FFF4E0', .18, coat=.6), 12), (0, 99, 0)); [copy(b, V((-8 + i * .26, -3.45, -7.3))) for i in range(62)]
def glowlights(): area((0, -20, -5), (0, -3, -9.5), 1500, '#FFB0D8', 9); area((-12, -16, 13), (0, 1, 0), 4200, '#FFE8D0', 5); area((12, -14, 3), (0, 1, -1), 1700, '#FF8FC0', 7); area((0, 8, 12), (0, 12, -4), 900, '#7FD8FF', 8); studio(CARDS, 2.4, 7)
def mirrorball(px, py, y, R):
    b = P(px, py, y); n = 17; fac = mesh('fc', [(-.5, 0, -.5), (.5, 0, -.5), (.5, 0, .5), (-.5, 0, .5)], [(0, 1, 2, 3)], mir(), False); add(fac, (0, 99, 0)); spk = [mir()] + [mat('spk' + c, c, .1, .9, emit=e) for c, e in (('#FFFFFF', .9), ('#FFD08A', .7), ('#FF7DB8', .6), ('#7FE0D8', .5), ('#B9A8E8', .25), ('#8E7CC0', .2))]; facs = [copy(fac, (0, 99, 0), m=q) for q in spk]; copy(sphere(R * .98, old(), 32), b)
    for j in range(1, n):
        t = j / n * pi; c = max(4, int(2 * pi * R * sin(t) / (.206 * R)))
        for i in range(c): a = i / c * 2 * pi; d = V((cos(a) * sin(t), sin(a) * sin(t), cos(t))); copy(facs[rnd.randrange(7)], b + d * R, (d * -1).to_track_quat('Y', 'Z').to_euler(), .194 * R)
    tube([b, b + V((0, 0, 24))], .05, gold()); copy(lotus('#E8B04A', 'g'), b + V((0, 0, R - .1)), (0, 0, 0), .47 * R, gold())


def title():
    m = begin(); hall(lambda x, y: 560 < y < 1080 and abs(x - 540) < 330 or y > 1330); on('eq')
    for i, h in enumerate([2.6, 1.5, 3.2, 2, 2.9, 1.4, 2.3, 1.5, 3.1, 2.1, 3.3, 1.6, 2.7]): c = CS[i % 5]; x = (i - 6) * .98; lathe('eq', [(.3, 0), (.3, h), (.36, h + .05), (.3, h + .2), (.18, h + .5), (.04, h + .75), (0, h + .95)], mat('eq' + c, c, .3, emit=1.1), 24, loc=(x, 14, FZ)); tube([V((x + cos(a / 24 * 2 * pi) * .38, 14 + sin(a / 24 * 2 * pi) * .38, -7.1)) for a in range(24)], .06, gold(), True)
    on('ball'); mirrorball(540, 395, 6, 1.6)
    on('music'); g = V((2.45, -1.4, -7.05)); wood = mat('wood', '#5A1E12', .25, coat=.9, bump=.15, bscale=3); v = [(a * 1.35, c * 1.1, z) for z in (0, 1) for a, c in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; add(mesh('box', v, [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 6, 7)], wood, False), g, (0, 0, -.25)); rz = Euler((0, 0, -.25)).to_matrix(); [tube([g + rz @ V((a * 1.37, c * 1.12, z)) for a, c in ((-1, -1), (1, -1), (1, 1), (-1, 1))], .06, gold(), True) for z in (.04, .98)]; copy(flowerlet(gold(), 8, .42), g + rz @ V((0, -1.14, .5)), (0, 0, -.25), .85)
    lathe('rec', [(0, 1.1), (1.05, 1.1), (1.08, 1.13), (0, 1.15)], mat('vinyl', '#0A080A', .18, coat=1), 64, loc=g); lathe('lab', [(0, 1.17), (.36, 1.17)], mat('lab', '#D62C56', .4), 40, loc=g)
    k_ = [g + V((.75, .55, 1.1)), g + V((.95, .7, 1.9)), g + V((.8, .7, 2.6)), g + V((.2, .4, 3))]; tube([k_[0].lerp(k_[1], t / 8) if t < 8 else k_[1].lerp(k_[2], (t - 8) / 8) if t < 16 else k_[2].lerp(k_[3], (t - 16) / 8) for t in range(25)], .14, gold()); lathe('horn', [(.14, 0), (.2, .5), (.36, 1), (.7, 1.5), (1.3, 1.95), (1.85, 2.15), (2, 2.14)], gold(), 120, .12, 12, g + V((.35, .45, 2.95)), .88, (1.0, 0, -.62))
    s0 = V((-3.75, -1.2, -6.0)); rs = Euler((.05, -.06, 0)).to_matrix(); w2 = mat('sit', '#A8481C', .22, coat=1, bump=.1, bscale=3); S = lathe('gourd', [(0, -1.1), (.7, -.95), (1.1, -.3), (1.08, .3), (.75, .9), (.3, 1.3), (.22, 1.5)], w2, 64, loc=s0, rot=(.05, -.06, 0)); S.scale = (1, .75, 1); tube([s0 + rs @ V((0, 0, 1.2 + i * .55)) for i in range(11)], .2, w2); lathe('face', [(0, 0), (.82, 0), (.86, -.05)], mat('tabli', '#E6A24C', .4, coat=.6), 48, loc=s0 + rs @ V((0, -.72, -.1)), rot=(pi / 2, 0, .0))
    [tube([s0 + rs @ V(((i - 2.5) * .05, -.8, -.6)), s0 + rs @ V(((i - 2.5) * .045, -.27, 6.6))], .009, mat('wire', '#FFE9B0', .2, 1)) for i in range(6)]; [tube([s0 + rs @ V((-.24, -.2, 1.6 + i * .33)), s0 + rs @ V((.24, -.2, 1.6 + i * .33))], .03, gold()) for i in range(14)]; [copy(sphere(.11, mat('peg', '#F6E6C0', .3), 12), s0 + rs @ V((.36, 0, 4.2 + i * .42))) for i in range(6)]; copy(sphere(.5, w2, 24), s0 + rs @ V((0, 0, 6.9)))
    lanterns(); stage(); on('words'); say('You are invited to', 640, 46, W_(), f='j'); say('Musical', 790, 196, A_(), old()); say('Night', 990, 226, W_(), old())
    on('x'); glowlights(); light((0, 10, -3), 500, '#FF8A4A', 1.5).visible_glossy = False; setup(SM, '#3A2A5A', .5); q = shots(m, 'a'); q('sky', 'sky floor', 36, .7, solid=True, hole=1); q('floor', 'floor', 0, .75, floor=FZ, dry=1, near=24, cut=1); q('eq', 'eq', 35.4, cut=1); q('ball', 'ball', 32.4, 1)
    q('steps', 'steps', 23.4); q('music', 'music', 23.3, 1); [q(f'bell{i}', f'bell{i}', 25.1, swing=1, bell=i) for i in range(4)]; q('words', 'words', 25.6, 1.1); m['mid'] = [540, 1120]; end(m, 'a')


def record():
    """the needle drops and the record spins up the date"""
    m = begin(); on('wall'); filled(RECT, [], 1.2, .1, 0, mat('velv', '#4A1048', .55, sheen=.5, bump=.2)); sp = [mat('spk' + c, c, .1, .9, emit=e) for c, e in (('#FFFFFF', .7), ('#FFD08A', .5), ('#FF7DB8', .5), ('#7FE0D8', .4))]; t = relief([[(0, .3), (.3, 0), (0, -.3), (-.3, 0)]], mat('mirror', '#E8EEF2', .05, 1), .02, .05); ts = [copy(t, (0, 99, 0), m=q) for q in sp] + [t] * 3
    for r in range(-7, 30):
        for c in range(17): copy(ts[rnd.randrange(7)], P(540 + (c - 8) * 92 + (r % 2) * 46, 10 + r * 92, 1.05), (rnd.uniform(-.2, .2), 0, rnd.uniform(-.2, .2)), .55)
    filled([(-400, 1445), (1480, 1445), (1480, 2800), (-400, 2800)], [], .2, .2, .06, mat('mag', '#5A1040', .6, bump=.2)); tube([P(-400, 1445, -.1), P(1480, 1445, -.1)], .07, gold()); b = add(sphere(.07, mat('pearl', '#FFF4E0', .18, coat=.6), 12), (0, 99, 0)); [copy(b, P(-320 + i * 22, 1464, -.12)) for i in range(80)]
    on('disc'); C = P(540, 860, .4); lathe('rec', [(0, 0), (4.7, 0), (4.76, .05), (4.7, .12), (4.6, .1), (0, .1)], mat('vinyl', '#0B070C', .16, coat=1), 200, loc=C, rot=(pi / 2, 0, 0)); [tube(ringpts(C, 2.42 + i * .064 + (i // 9) * .05, 150, -.1), .017, mat('groove', '#2A2030', .22, coat=1), True) for i in range(34)]
    lathe('label', [(0, .12), (2.3, .12), (2.34, .1)], mat('lab', '#B01A4C', .38, coat=.5, bump=.1), 120, loc=C, rot=(pi / 2, 0, 0)); [tube(ringpts(C, R, 120, -.14), .035, gold(), True) for R in (2.3, 2.12)]
    on('date'); say('8', 840, 235, A_(), old(), .22); say('February', 938, 92, W_(), None, .22); say('Monday', 990, 38, W_(), None, .22, 'j'); on('time'); say('8 PM onwards', 1562, 104, W_(), None, -.15); say('Ziva Hall', 1652, 88, W_(), None, -.15); say('Noura Resort & Villas, Dera Bassi', 1706, 42, W_(), None, -.15, 'j')
    on('ask'); say('Drop', 850, 118, A_(), old(), .22); say('the needle', 940, 92, W_(), None, .22)
    on('arm'); lathe('piv', [(0, 0), (.62, 0), (.66, .12), (.5, .3), (.3, .5), (.3, .8), (0, .86)], gold(), 64, loc=P(985, 345, .7), rot=(pi / 2, 0, 0)); L = [P(985, 345, -.5), P(975, 520, -.6), P(935, 690, -.55), P(880, 810, -.35), P(848, 860, -.2)]; Q = []
    for i in range(len(L) - 1):
        a, b1, c1, d = L[max(0, i - 1)], L[i], L[i + 1], L[min(len(L) - 1, i + 2)]
        for j in range(10): u = j / 10; Q.append(.5 * (2 * b1 + (c1 - a) * u + (2 * a - 5 * b1 + 4 * c1 - d) * u * u + (3 * b1 - a - 3 * c1 + d) * u ** 3))
    tube(Q + [L[-1]], .1, gold()); copy(sphere(.2, gold(), 20, (1, 1, 1.6)), L[-1], (0, -.7, 0))
    [lantern(i, px, py, -.6, c) for i, (px, py, c) in enumerate(((105, 190, '#E0307A'), (290, 120, '#1FB59A'), (790, 110, '#5B6CFF')))]
    on('x'); A = [area((-12, -13, 12), (0, 0, 0), 3000, '#FFE0C8', 3), area((12, -13, -2), (0, 0, 0), 1400, '#FF8FC0', 6)]; studio(CARDS, 2.2, 4); setup(SM, '#4A2A5A', .45); q = shots(m, 'b')
    for o in bpy.context.scene.collection.objects:
        if o.get('L') == 'arm': o.visible_shadow = o.visible_glossy = False
    q('wall1', 'wall', 27.6, .7, solid=True, hole=1); q('disc1', 'disc', 26.9, .9, hole=1); q('date', 'date', 26.6, 1.1); q('time', 'time', 26.2, 1.1); q('ask', 'ask', 26.6, 1); q('arm', 'arm', 25.9, 1); [q(f'bell{i}', f'bell{i}', 25.7, swing=1, bell=i) for i in range(3)]
    A[0].data.energy = 900; A[0].data.color = rgb('#B7A8FF')[:3]; A[1].data.energy = 420; bpy.context.scene.world.node_tree.nodes['Background'].inputs[1].default_value = .25
    for n, M_ in M.items():
        if str(n).startswith('spk'): M_.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = .06
    q('wall0', 'wall', 27.6, .7, solid=True, hole=1); q('disc0', 'disc', 26.9, .9, hole=1); m['mid'] = [540, 860]; m['bars'] = dict(c=[540, 860], r=495, n=60, d=26.9, cols=CS); end(m, 'b')


def venue():
    """a chandelier-lit hall with a stage; a suggestion of the evening, not a picture of the real room"""
    m = begin(); hall(lambda x, y: 430 < y); on('t2')
    for s in (-1, 1): # tall lit columns either side of a draped stage
        for i, (x, h) in enumerate(((430, 200), (330, 170), (240, 140))): X = 540 + s * x; c = CS[(i * 2 + (s > 0)) % 5]; filled([(X - 26, 1330 - h), (X + 26, 1330 - h), (X + 26, 1330), (X - 26, 1330)], [], 13, .3, .05, mat('col' + c, c, .35, emit=.8)); tube([P(X + a, 1330 - b, 12.6) for a, b in ((-30, 0), (-30, h + 4), (30, h + 4), (30, 0))], .06, gold())
    drape(300, 780, 1150, 1342, 12.5, mat('dr', '#8E1B5C', .5, sheen=1), 12, .25); string(P(300, 1150, 11.8), P(540, 1150, 11.8), .5, [marigold('#FFC02E', 'y'), marigold('#FFFDF2', 'w')], .3, .6); string(P(540, 1150, 11.8), P(780, 1150, 11.8), .5, [marigold('#FFC02E', 'y'), marigold('#FFFDF2', 'w')], .3, .6)
    on('lot1'); b = mat('riser', '#3A0F3E', .25, coat=.8); z = FZ; block(-4.2, 4.2, 6, 10.5, z, z + .7, b, bev=.05); tube([V((-4.2, 5.97, z + .66)), V((4.2, 5.97, z + .66))], .05, gold()); bulb = add(sphere(.09, mat('bulb', '#FFDf9A', 1, emit=3), 10), (0, 99, 0)); [copy(bulb, V((-4 + i * .4, 5.9, z + .35))) for i in range(21)]
    for s in (-1, 1): # speakers, and a microphone with two stools waiting
        block(-.55, .55, -.45, .45, z + .7, z + 3.1, mat('spkb', '#171018', .5), (s * 3.3, 7.6, 0), 0, .05)
        for h, r in ((1.45, .4), (2.45, .28)): lathe('cone', [(0, .12), (r * .4, .05), (r, 0), (r * 1.12, .03)], mat('cone', '#4A3A4E', .3, coat=.6), 40, loc=(s * 3.3, 7.12, z + h), rot=(pi / 2, 0, 0)); tube([V((s * 3.3 + cos(i / 40 * 2 * pi) * r * 1.1, 7.08, z + h + sin(i / 40 * 2 * pi) * r * 1.1)) for i in range(40)], .03, gold(), True)
        lathe('stool', [(.5, 0), (.5, .06), (.1, .12), (.08, .85), (.1, .9), (.48, .98), (.52, 1.08), (.46, 1.16), (0, 1.18)], mat('stl', '#C21E56', .5, sheen=.6), 40, loc=(s * 1.5, 7.6, z + .7))
    tube([V((0, 7, z + .7)), V((0, 7, z + 2.7))], .045, gold()); lathe('base', [(.42, 0), (.4, .06), (.08, .14)], gold(), 32, loc=(0, 7, z + .7)); copy(sphere(.2, mat('mic', '#E8EEF2', .2, 1, bump=.8, bscale=40), 20, (1, 1, 1.35)), V((0, 6.9, z + 2.9)))
    for i, (px, py, y, s) in enumerate(((540, 345, 3, 1.1), (250, 290, 8, 1.0), (830, 290, 8, 1.0))): # chandeliers
        on('canopy'); c = P(px, py, y); cr = mat('crys', '#FFF1D0', .05, trans=.7, emit=.55); tube([c + V((0, 0, .4)), c + V((0, 0, 26))], .04, gold())
        for R, z2, n in ((1.25 * s, 0, 16), (.85 * s, .5, 12), (.45 * s, .95, 8)):
            tube([c + V((cos(a / 48 * 2 * pi) * R, sin(a / 48 * 2 * pi) * R, z2)) for a in range(48)], .045, gold(), True)
            for j in range(n): a = j / n * 2 * pi; q = c + V((cos(a) * R, sin(a) * R, z2)); lathe('cr', [(0, 0), (.09, .12), (.05, .4), (0, .5)], cr, 8, loc=q - V((0, 0, .52))); copy(bulb, q + V((0, 0, .14)), s=.9)
        light(c + V((0, -.8, -.5)), 160, '#FFD9A0', .5)
    stage(); on('words'); say('at', 520, 46, W_(), f='j'); say('Ziva Hall', 686, 176, A_(), old()); say('Noura Resort & Villas, Dera Bassi', 772, 46, W_(), f='j')
    on('x'); glowlights(); area((0, 5, 12), (0, 9, -6), 1300, '#FFD2A8', 4); setup(SM, '#3A2A5A', .5); q = shots(m, 'c'); q('sky', 'sky floor', 36, .7, solid=True, hole=1); q('floor', 'floor', 0, .75, floor=FZ, dry=1, near=24, cut=1); q('t2', 't2', 35.2, cut=1); q('lot1', 'lot1', 33, 1, cut=1); q('canopy', 'canopy', 31.6, 1)
    q('steps', 'steps', 23.4); q('words', 'words', 25.6, 1.1); m['mid'] = [540, 900]; end(m, 'c')


def lock(C):
    lathe('rec', [(0, 0), (2.1, 0), (2.16, .05), (2.1, .12), (0, .1)], mat('vinyl', '#0B070C', .16, coat=1), 140, loc=C, rot=(pi / 2, 0, 0)); [tube(ringpts(C, .92 + i * .062, 120, -.1), .014, mat('groove', '#2A2030', .22, coat=1), True) for i in range(18)]; tube(ringpts(C, 2.16, 120, -.06), .07, gold(), True)
    lathe('label', [(0, .13), (.8, .13), (.84, .1)], mat('lab', '#C21E56', .38, coat=.5), 80, loc=C, rot=(pi / 2, 0, 0)); tube(ringpts(C, .8, 80, -.14), .03, gold(), True); copy(flowerlet(gold(), 8, .42), C + V((0, -.16, 0)), s=1.4)
def ground():
    filled(RECT, [], 1.2, .1, 0, mat('nb', '#241346', .75, bump=.15)); t = tilemotif(); [copy(t, P(540 + (c - 9) * 88 + (r % 2) * 44, -620 + r * 88, 1.05), (rnd.uniform(-.15, .15), 0, rnd.uniform(-.15, .15)), .42) for r in range(38) for c in range(19)]


if __name__ == '__main__':
    J = [('Join us for the', 742, 44, W_, 0, 'j'), ('Musical Night', 866, 128, A_, 1, 'u'), ('Ziva Hall', 985, 104, W_, 0, 'u'), ('8 February 2027', 1088, 78, W_, 0, 'u'), ('8 PM onwards', 1168, 46, W_, 0, 'j')]; g = lambda c: gem(c)
    run(dict(a=title, b=record, c=venue, d=lambda: ending(ground, lambda: mat('dm', '#6A1148', .4, coat=.6, bump=.12), J, '#4A2A5A', cards=CARDS, wstr=.5), door=lambda: doors('sheesh', lambda: mat('dn', '#4A1B58', .7, bump=.25, bscale=5), lambda: mat('de', '#0F5A56', .75, bump=.25), lambda _: tilemotif(), lock, '#4A2A6A', lights=((3800, '#FFE0D0'), (1800, '#FF8FC0')), cards=CARDS, wstr=.45),
        petals=lambda: cells([g('#FF3D7F'), g('#FFC23D'), g('#3DD6B0'), g('#4A8CFF'), up(lambda: marigold('#FF8A2E', 'o'), 1.7), up(lambda: marigold('#FFC84A', 'y'), 1.7), up(lambda: marigold('#FFFDF6', 'w'), 1.7), up(lambda: lotus('#FF6AA8', 'p'), .92), g('#FFFFFF'), pet('#12806F', 1.8, .4, .4, .15, 0), g('#FF7A3D'), pet('#C21E56', 1.7, .42, .5, .2, 0)])))
