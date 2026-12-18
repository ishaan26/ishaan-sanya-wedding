# python openings.py <out folder> <what> [samples] : what makes each invite open, move and end differently
# what: vyah_door, vyah_d, bhajan_door, bhajan_d, saant_door, music_door, music_d, wedding_door (adds the velvet), garlands (home page)
from series import *
W_ = lambda: ink('#FFF1CF', 'iw', .7); A_ = lambda: ink('#FFC85E', 'iy', .55)
FRONT = ((4300, '#FFE6C8'), (1500, '#D8D4FF'))


def lit(world='#FFE0B8', wstr=.4, cards=WARM, lights=FRONT): on('x'); area((-12, -15, 13), (0, 0, 0), lights[0][0], lights[0][1], 3.5); area((12, -14, -3), (0, 0, 0), lights[1][0], lights[1][1], 8); studio(cards, 3, 3); setup(SM, world, wstr)
def ramp(name, cols, rough=.45, sss=.15):
    """a colour that changes along the length of a petal or leaf"""
    m = mat(name, cols[0][1], rough, sss=sss, coat=.15, bump=.12, bscale=3); n, l = m.node_tree.nodes, m.node_tree.links; c = n.new('ShaderNodeTexCoord'); s = n.new('ShaderNodeSeparateXYZ'); r = n.new('ShaderNodeValToRGB'); l.new(c.outputs['Generated'], s.inputs[0]); l.new(s.outputs['Y'], r.inputs['Fac']); l.new(r.outputs['Color'], n['Principled BSDF'].inputs['Base Color']); q = r.color_ramp.elements
    while len(q) < len(cols): q.new(.5)
    for a, (p, h) in zip(q, cols): a.position = p; a.color = rgb(h)
    return m


def giant(tag, py0, L, W, m, vein, n, cup, curl, ruffle=0, tip=.8, px=540, rib=None):
    """one very large petal or leaf, lying flat to the camera with its stalk at the bottom"""
    on(tag); v, f = petal(L, W, cup, curl, n=60, r=24, ruffle=ruffle, tip=tip); o = P(px, py0, 0); add(mesh('gi', v, f, m), o, (pi / 2, 0, 0)); at = lambda t, s: (lambda ww: o + V((s * ww, -(cup * (s * s * ww * .9) + curl * L * t * t) - .03, t * L)))(W * sin(pi * min(1, t ** tip * .97 + .03)) ** .8)
    for i in range(n): s0 = (i / (n - 1) * 2 - 1) * .86; tube([at(t / 40, s0 * (1 - .15 * t / 40)) for t in range(1, 39)], .016, vein)
    if rib: tube([at(t / 40, 0) for t in range(0, 40)], .09, rib)


def vyah_door():
    """a phulkari: red cotton covered in silk diamonds, with the plate of laddoos tied to its middle"""
    from vyah_site import lock
    m = begin(); on('door'); filled(RECT, [], 1, .05, 0, mat('khaddar', '#8E1F1A', .9, sheen=.5, bump=.5, bscale=40)); C = ('#F5A31A', '#FFC83D', '#E8467C', '#FFE9C0', '#2E8B57'); silk = {c: relief([[(0, .33), (.21, 0), (0, -.33), (-.21, 0)]], mat('silk' + c, c, .35, sheen=1, coat=.2, bump=.3, bscale=30), .03, .03) for c in C}; tick = relief([[(0, .1), (.07, 0), (0, -.1), (-.07, 0)]], mat('tk', '#FFE9C0', .4, sheen=1), .02, .02)
    for r in range(-24, 64):
        for c in range(-16, 17): x, y = 540 + c * 44, 960 + (r - 19) * 70 + (abs(c) % 2) * 35; d = (abs(c) + abs(round((y - 960) / 35))) // 2 % 8; copy(silk[C[(0, 0, 1, 2, 2, 3, 1, 4)[d]]], P(x, y, .9))
    on('seal'); lock(P(540, 960, -.1)); lit(); hide('seal'); shoot(OUT, m, 'door', 'door', 26.4, .85, solid=True); hide('seal', False); shoot(OUT, m, 'seal', 'seal', 26.4, .95); end(m, 'door')


def bhajan_door():
    m = begin(); V_ = mat('vn', '#FFD0E0', .5); giant('petal', 1900, 16, 4.3, ramp('lp', [(0, '#FFF0D8'), (.22, '#FFC3D6'), (.6, '#E8699C'), (1, '#B52C6E')]), V_, 13, .16, .06)
    on('seal'); C = P(540, 960, -.1); plate(C); copy(lotus('#F07FAE', 'p'), C + V((0, -.3, 0)), (pi / 2, 0, 0), 1.95); copy(marigold('#FFC23A', 'y'), C + V((0, -.95, 0)), (pi / 2, 0, 0), .75)
    lit('#FFD9E8', .5); hide('seal'); shoot(OUT, m, 'petal', 'petal', 26.4, .6); hide('seal', False); hide('petal'); shoot(OUT, m, 'seal', 'seal', 26.4, .95); end(m, 'door')


def saant_door():
    from saant_site import lock
    m = begin(); giant('leaf', 2250, 21, 3.1, ramp('bl', [(0, '#8DB84A'), (.3, '#3F8F3A'), (1, '#1F6B33')], .4), mat('lv', '#86C060', .5), 2, .13, .03, .05, .62, rib=mat('rib', '#D9E59A', .5)); on('leaf') # side veins, as a banana leaf has
    L, W, o = 21, 3.1, P(540, 2250, 0); ww = lambda t: W * sin(pi * min(1, t ** .62 * .97 + .03)) ** .8; vn = mat('lv', '#86C060', .5)
    for i in range(1, 62):
        for s in (-1, 1): t = i / 64; tube([o + V((s * ww(t) * q * .97, -(.13 * (q * q * ww(t) * .9) + .03 * L * t * t) - .035, min(t + .075 * q ** 1.4, .995) * L)) for q in (0, .25, .5, .75, 1) if ww(min(.99, t + .075 * q ** 1.4)) > ww(t) * q * .97 - .05] or [o, o + V((.01, 0, 0))], .013, vn)
    on('seal'); lock(P(540, 960, -.1)); lit('#F4FFE8', .5); hide('seal'); shoot(OUT, m, 'leaf', 'leaf', 26.4, .55); hide('seal', False); hide('leaf'); shoot(OUT, m, 'seal', 'seal', 26.4, .95); end(m, 'door')


def music_door():
    """a wall of mirror work: every square is a tile the site can turn over by itself"""
    from music_site import lock, CARDS, mir
    m = begin(); on('door'); filled(RECT, [], 1.2, .1, 0, mat('nb', '#2A1048', .7, bump=.15)); CT = ('#C21E66', '#5B2A9A', '#12756E', '#E0762A', '#2F4FB8'); S = 120; enam = [mat('en' + c, c, .25, .2, coat=1) for c in CT]; tile = mesh('tl', [(-.5, 0, -.5), (.5, 0, -.5), (.5, 0, .5), (-.5, 0, .5), (0, -.14, 0)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)], mir(), False); add(tile, (0, 99, 0)); sp = [copy(tile, (0, 99, 0), m=q) for q in [mir(), mat('gldt', '#FFD27A', .12, 1), mat('spkw', '#FFFFFF', .1, .9, emit=.35)]]; g = gold(); bd = add(sphere(.07, g, 10), (0, 99, 0)); fl = flowerlet(g, 8, .4)
    for r in range(-13, 30):
        for c in range(-8, 9):
            x, y = 540 + c * S, 960 + (r - 8) * S; k_ = (c * 7 + r * 3) % 5; filled([(x - 56, y - 56), (x + 56, y - 56), (x + 56, y + 56), (x - 56, y + 56)], [], .9, .06, .04, enam[k_]); copy(sp[(c + r) % 3], P(x, y, .72), (rnd.uniform(-.12, .12), pi / 4, rnd.uniform(-.12, .12)), .62); [copy(bd, P(x + a * 45, y + b * 45, .76)) for a in (-1, 1) for b in (-1, 1)]
    on('seal'); lock(P(540, 960, -.1)); lit('#4A2A6A', .5, CARDS, ((4200, '#FFE0D0'), (2200, '#FF8FC0'))); hide('seal'); shoot(OUT, m, 'door', 'door', 26.4, .85, solid=True); hide('seal', False); shoot(OUT, m, 'seal', 'seal', 26.4, .95); end(m, 'door')


def wedding_door():
    """the doors stay; this adds one half of a velvet curtain for the middle of the invite"""
    m = json.load(open(f'{OUT}/door.json')); begin(); on('velvet'); drape(-420, 640, -700, 2700, 0, mat('velvet', '#7A0818', .7, sheen=.6), 7, 1.0); g = gold(); [tube([P(x, -700 + i * 170, -.55 - .1 * sin(i)) for i in range(21)], .05, g) for x in (603, 628)]
    b = add(sphere(.09, mat('prl', '#FFF1DC', .2, coat=.7), 12), (0, 99, 0)); [copy(b, P(616, -690 + i * 21, -.72)) for i in range(160)]; rs = [rose('#C4152F', 'r'), rose('#FFE9E0', 'w')]; [copy(rs[i % 2], P(585, -660 + i * 118, -.8), (pi / 2, i, 0), .62) for i in range(29)]
    lit('#FFD8D0', .16, lights=((4600, '#FFEBD2'), (500, '#FFC4B8'))); shoot(OUT, m, 'velvet', 'velvet', 26.4, .75); end(m, 'door')


# ---------- closings: a kite, a moon, a sign
def vyah_d():
    from vyah_site import sun_sky, day, kite, toran
    m = begin(); sun_sky(); add(sphere(1.6, mat('sun', '#FFD25A', 1, emit=1.6), 48), P(215, 250, 38), s=1.2)
    for i, (px, w, h, c) in enumerate(((-60, 190, 280, '#E3AE84'), (110, 210, 360, '#E9B98C'), (300, 200, 250, '#F0CBA0'), (480, 170, 310, '#DFA57C'), (660, 210, 235, '#F2D2A6'), (850, 190, 370, '#E3AE84'), (1040, 200, 280, '#F0CBA0'), (1200, 190, 330, '#E9B98C'))):
        filled([(px - w / 2, 1830 - h), (px + w / 2, 1830 - h), (px + w / 2, 3000), (px - w / 2, 3000)], [[(px + q + a * 17, 1830 - h + 62 + r * 84 + b * 26) for a, b in [(-1, 1), (-1, -.4), (0, -1.1), (1, -.4), (1, 1)]] for q in (-w * .27, 0, w * .27) for r in range(8)], 30, .4, .04, mat('town' + c, c, .9, emit=.18)); filled([(px - w / 2 - 9, 1822 - h), (px + w / 2 + 9, 1822 - h), (px + w / 2 + 9, 1838 - h), (px - w / 2 - 9, 1838 - h)], [], 29.4, .3, .03, mat('corn', '#FFF0D2', .8, emit=.2))
    kite(0, 170, 560, .9, .4, '#1F8A70', '#FFD23F'); kite(1, 925, 330, 1.0, -.35, '#D6336C', '#F2F2E0'); kite(2, 950, 1480, .75, .3, '#E4572E', '#3BB0C9')
    on('disc'); y = .6; top, bot, R, cx = 330, 1570, 482, 540; q = lambda a: [(cx, 960 - (960 - top) * a), (cx + R * a, 930), (cx, 960 + (bot - 960) * a), (cx - R * a, 930)]; M_ = lambda c: mat('paper' + c, c, .75, sss=.15, bump=.12, bscale=6)
    filled(q(1), [], y, .03, .02, M_('#F2A21C')); filled(q(.9), [], y - .06, .03, .02, M_('#C41E4A')); filled(q(.82), [], y - .12, .03, .02, M_('#8E1F16'))
    cane = mat('cane', '#E2B36A', .45, coat=.4); tube([P(cx, top - 14, y - .2), P(cx, 560, y - .2)], .05, cane); tube([P(cx, 1300, y - .2), P(cx, bot + 14, y - .2)], .05, cane); g = gold(); [tube([P(a, b, y - .18) for a, b in q(s)], w, g, True) for s, w in ((1, .05), (.82, .035))]
    b = add(sphere(.075, g, 10), (0, 99, 0)); pts = q(.91); [copy(b, P(a, b_, y - .16)) for a, b_ in resample(pts + [pts[0]], 34)]; mg = [marigold('#F59A12', 'a'), marigold('#D93A1C', 'r'), marigold('#FFFDF2', 'w')]; [copy(mg[1], P(a, b_, y - .4), (pi / 2, 0, 0), 1.25) for a, b_ in q(1)]
    rib = [P(cx + 46 * sin(i * .34) * (i / 44), bot + 10 + i * 19, y - .1) for i in range(60)]; tube(rib, .04, mat('rb', '#F2A623', .6)); bow = [mat('bw' + c, c, .6, sheen=.5) for c in ('#1F8A5A', '#E8467C', '#FFD23F')]; [(copy(sphere(.2, bow[(i // 8) % 3], 14, (1.6, .5, .8)), rib[i] + V((s * .3, -.05, 0)), (0, s * .4, 0))) for i in range(6, 60, 8) for s in (-1, 1)]
    on('words'); say('Join us for', 712, 44, W_(), None, .2, 'j'); say('Vyah Hath', 850, 136, A_(), old(), .2); say('At home', 966, 96, W_(), None, .2); say('3 February 2027', 1070, 80, W_(), None, .2); say('11:30 AM onwards', 1150, 44, W_(), None, .2, 'j')
    fl, mo = toran(); on('x'); day(); setup(SM, '#FFE9C8', .55); q = shots(m, 'd'); hide('disc'); hide('words'); q('bg', 'sky', 36, .7, solid=True); hide('disc', False); hide('words', False)
    for i in range(3): q(f'bell{i}', f'bell{i}', 35.3, swing=1, bell=i)
    q('disc', 'disc', 26.9, .95); q('toran', 'toran', 25, swing=1); q('words', 'words', 26.3, 1.15); end(m, 'd')


def bhajan_d():
    """a full moon over the river carries the last words"""
    import bhajan_site as B; B_ink = lambda: ink('#2A1550', 'moonink'); P_ink = lambda: ink('#A0245E', 'moonpink')
    ind = mat('indigo', '#20245E'); m = begin(); on('sky'); sky([(0, '#3D2A78'), (.38, '#8A3F8E'), (.5, '#4A2E86'), (.72, '#1E1F5E'), (1, '#0E0F38')], 46, 1); st = add(sphere(.06, mat('star', '#FFF3D0', 1, emit=4), 8), (0, 99, 0)); [copy(st, P(x, y, 45), s=rnd.uniform(.5, 1.7)) for x, y in [(rnd.uniform(-160, 1240), rnd.uniform(-500, 1200)) for _ in range(300)] if math.dist((x, y), (540, 800)) > 520]
    on('disc'); mm = mat('bigmoon', '#FFE9BC', 1, emit=.95, bump=.25, bscale=1.2, pure=True); c = P(540, 800, 42); add(sphere(1, mm, 96), c, s=4.35 * k(42)); cr = mat('crater', '#FADFAC', 1, emit=.93, pure=True); [add(sphere(1, cr, 40, (1, .05, 1)), P(540 + a, 800 + b, 42 - 4.4 * k(42)), s=s) for a, b, s in ((-290, -150, 1.5), (270, -215, 1.15), (300, 170, 1.7), (-240, 230, 1.2), (-60, 345, 1.0), (70, -350, .85), (-340, 60, .7))]
    for y, cc, L in ((32, '#4A2E86', ((60, 1.15), (1010, 1.2))), (27, '#2A2058', ((175, .75), (905, .85), (-60, 1), (1140, 1)))):
        on('t1' if y > 30 else 't2')
        for px, s in L: b = P(px, 1150, y); b.z = -6.95; lathe('shikhara', [(1.5, 0), (1.5, .8), (1.75, .85), (1.75, 1), (1.45, 1.1), (1.4, 2), (1.15, 3.3), (.75, 4.6), (.4, 5.3), (.5, 5.45), (.5, 5.65), (.2, 5.8), (.08, 6.2), (.04, 6.9), (0, 7)], mat('far' + cc, cc, .9, emit=.28), 48, .12, 16, b, s * 1.5)
    on('water'); plane(-6.9, mat('water', '#12153F', .06, coat=1, bump=.35, bscale=1.6), -14, 46); fl, mo, pk = B.flowers(); pad = mat('pad', '#1F6B52', .4, coat=.5, vary=.2)
    for px, y, s, i in ((240, -6, 1.5, 0), (860, -5.2, 1.4, 1), (500, -3.4, 1.15, 1), (130, -1.5, 1.2, 1), (960, 0, 1.25, 0), (700, 1, 1.0, 0), (330, 2.5, 1.05, 0), (560, 5.6, .9, 0), (820, 6.5, 1, 1), (200, 8, 1, 1), (440, 10, 1.1, 1), (680, 12, 1.1, 0)):
        on('lot1' if y < 2 else 'lot2'); q = V(((px - 540) / 100 * k(y), y, -6.86)); copy(pk[i], q, (0, 0, rnd.uniform(0, 6)), s); lathe('pad', [(0, .015), (.9, .02), (1.25, .05), (1.3, .08)], pad, 40, loc=q + V((.7, .3, 0)), s=s); lathe('pad', [(0, .015), (.9, .02), (1.25, .05), (1.3, .08)], pad, 40, loc=q + V((-1.2, -.5, 0)), s=s * .7)
    for px, y in ((540, -6.4), (380, -4.6), (700, -3.8), (860, -2), (270, -1.6), (560, 0), (440, 1.8), (800, 3), (160, 4), (620, 5), (480, 7.5), (740, 9), (340, 11), (560, 14), (640, 17)): on('lot1' if y < 2 else 'lot2'); diya(V(((px - 540) / 100 * k(y), y, -6.88)), .78, 34)
    on('words'); say('Join us for the', 588, 44, B_ink(), y=-.3, f='j'); say('Bhajan Sandhya', 712, 122, P_ink(), None, -.3); say('The Lalit', 832, 104, B_ink(), None, -.3); say('4 February 2027', 932, 78, B_ink(), None, -.3); say('5:30 to 8:30 PM', 1010, 46, B_ink(), None, -.3, 'j')
    on('x'); area((-12, -17, 13), (0, 1, -3), 3600, '#FFE9D6', 5); area((12, -14, 4), (0, 0, -4), 2000, '#A9A4FF', 8); studio(WARM, 3, 3); setup(SM, '#6C6BC0', .35); q = shots(m, 'd'); q('bg', 'sky water', 36, .6, solid=True); q('disc', 'disc', 35.8, .8); q('t1', 't1', 35.5, .6); q('t2', 't2', 35.2, .6); q('floor', 'water', 0, .75, floor=-6.9, near=12); q('lot2', 'lot2', 34.9); q('lot1', 'lot1', 27.6, .8); q('words', 'words', 26.1, 1.15); flames(m, 'd'); end(m, 'd')


def music_d():
    """a sign outside the party, its bulbs lit in two turns"""
    from music_site import CARDS, CS, hall, lantern, glowlights
    m = begin(); hall(lambda x, y: False); box = lambda x0, y0, x1, y1, r: [(x1 - r + cos(a) * r, y0 + r - sin(a) * r) for a in [i / 8 * pi / 2 for i in range(9)]][::-1] + [(x1 - r + cos(a) * r, y1 - r + sin(a) * r) for a in [i / 8 * pi / 2 for i in range(9)]] + [(x0 + r - sin(a) * r, y1 - r + cos(a) * r) for a in [i / 8 * pi / 2 for i in range(9)]] + [(x0 + r - cos(a) * r, y0 + r - sin(a) * r) for a in [i / 8 * pi / 2 for i in range(9)]]
    on('disc'); y = .6
    star = [(540 + cos(a) * r, 470 - sin(a) * r) for i in range(32) for a, r in [(i / 32 * 2 * pi + pi / 2, 300 if i % 4 == 0 else 225 if i % 2 == 0 else 150)]]; filled(star, [], y + .9, .2, .05, mat('star', '#FFB52E', .3, .3, coat=.8)); st2 = [(540 + (a - 540) * .82, 470 + (b - 470) * .82) for a, b in star]; filled(st2, [], y + .6, .1, .04, mat('star2', '#C21E66', .7, coat=.1))
    filled(box(62, 500, 1018, 1330, 90), [], y + .25, .3, .07, mat('bd0', '#12756E', .6, coat=.15)); filled(box(96, 534, 984, 1296, 62), [], y - .1, .12, .05, gold()); filled(box(152, 590, 928, 1240, 30), [], y - .28, .06, .03, mat('bd2', '#3A0F52', .85, coat=0, bump=.08)); tube([P(a, b, y - .36) for a, b in box(166, 604, 914, 1226, 26)], .03, gold(), True)
    arrow = [(250, 1400), (720, 1400), (720, 1350), (860, 1452), (720, 1554), (720, 1504), (250, 1504)]; filled(arrow, [], y + .2, .2, .06, mat('arw', '#F2561F', .7, coat=.05)); [tube([P(x, 1330, y + .5), P(x, 1410, y + .5)], .06, gold()) for x in (330, 640)]
    off = mat('boff', '#FFE7B8', .2, emit=.25, trans=.2); cap = add(sphere(.15, gold(), 12, (1, .5, 1)), (0, 99, 0)); bu = [add(sphere(.135, mat('blb', '#FFDF9A', 1, emit=3.2), 14), (0, 99, 0)), add(sphere(.125, off, 14), (0, 99, 0))]; path = box(124, 562, 956, 1268, 46); P1 = resample(path + [path[0]], 46.2)[:-1]; arr = resample(arrow + [arrow[0]], 44)[:-1]; P2 = [(540 + (a - 540) * .9, 1452 + (b - 1452) * .74) for a, b in arr]; tips = [(540 + cos(i / 8 * 2 * pi + pi / 2) * 262, 470 - sin(i / 8 * 2 * pi + pi / 2) * 262) for i in range(8)]; tips = [t for t in tips if t[1] < 470]
    for j, (a, b) in enumerate(P1 + P2 + tips): p = P(a, b, y - .3 if j < len(P1) else y); on('disc'); copy(cap, p + V((0, .1, 0))); copy(bu[1], p); on('tw' + str(j % 2)); copy(bu[0], p - V((0, .02, 0)))
    for s in (-1, 1): [lantern({-1: 0, 1: 2}[s] + i, 540 + s * x, py, -1.6, c) for i, (x, py, c) in enumerate(((440, 330, CS[0] if s < 0 else CS[4]), (330, 190, CS[3] if s < 0 else CS[1])))]
    on('steps'); [copy(rnd.choice(M.setdefault('_lo', [marigold('#FF8A2E', 'o'), marigold('#FFC84A', 'y'), lotus('#FF6AA8', 'p'), marigold('#FFFDF6', 'w')])), P(rnd.uniform(-200, 1280), 1760 + abs(rnd.gauss(0, 90)) + (i % 5) * 60, rnd.uniform(-1.6, .4)), (pi / 2 + rnd.uniform(-.5, .5), rnd.uniform(0, 6), rnd.uniform(-.5, .5)), rnd.uniform(.9, 1.4)) for i in range(210)]
    on('words'); say('Join us for the', 692, 44, W_(), None, .1, 'j'); say('Musical Night', 818, 124, A_(), old(), .1); say('Ziva Hall', 938, 106, W_(), None, .1); say('8 February 2027', 1044, 82, W_(), None, .1); say('8 PM onwards', 1136, 48, W_(), None, .1, 'j')
    on('x'); glowlights(); area((0, -16, -3), (0, 0, -9.5), 2200, '#FFD2E4', 8); area((-13, -12, 13), (0, 0, 0), 1500, '#FFE6CC', 3); setup(SM, '#3A2A5A', .5); hide('tw0'); hide('tw1'); q = shots(m, 'd'); q('bg', 'sky floor', 36, .7, solid=True); q('disc', 'disc', 27, .95); hide('tw0', False); q('tw0', 'tw0', 26.9, .95); hide('tw0'); hide('tw1', False); q('tw1', 'tw1', 26.9, .95); hide('tw1'); [q(f'bell{i}', f'bell{i}', 25.1, swing=1, bell=i) for i in range(4)]; q('steps', 'steps', 25.4); q('words', 'words', 26.1, 1.15); end(m, 'd')


def garlands():
    """two half rings of flowers that close into one: the picture at the top of the home page"""
    m = begin(); lf = leafy(mat('rl', '#2E5F34', .45, vary=.25, coat=.2), 1, .28); reds = [rose('#B3122B', 'r'), rose('#8E0F22', 'd'), marigold('#F59A12', 'o')]; lights = [rose('#FFE9E0', 'w'), rose('#E2788C', 'p'), marigold('#FFD25A', 'y')]; mo = mogra(); C = P(540, 960, 0)
    for s, tag, F in ((-1, 'left', reds), (1, 'right', lights)):
        on(tag); n = 23; at = lambda t, R: C + V((s * sin(t) * R, 0, cos(t) * R))
        for i in range(n): t = (i + .5) / n * pi; p = at(t, 4.0); copy(F[0] if i % 4 else F[2], p + V((0, -.3, 0)), (pi / 2 + rnd.uniform(-.15, .15), i, 0), 1.12 + (i % 4 == 0) * .12)
        for i in range(n * 2): t = (i + .5) / n / 2 * pi; a = i % 2 * 2 - 1; copy(F[1 if i % 3 else 2], at(t, 4.0 + a * .55) + V((0, .02, 0)), (pi / 2 + rnd.uniform(-.3, .3), i, 0), .72)
        for i in range(n * 2): t = (i + .5) / n / 2 * pi; a = i % 2 * 2 - 1; d = t if a > 0 else t + pi; copy(lf, at(t, 4.0 + a * .55) + V((0, .25, 0)), (pi / 2 - .3, s * d + rnd.uniform(-.4, .4), 0), 1.05)
        for i in range(70): copy(mo, at((i + .5) / 70 * pi, 3.22), s=1.15)
    lit('#FFE8E0', .5, lights=((4300, '#FFEBD2'), (1500, '#FFD0C8')))
    for a, b in (('left', 'right'), ('right', 'left')): hide(b); shoot(OUT, m, a, a, 26.4, .95); hide(b, False)
    end(m, 'g')


if __name__ == '__main__':
    for w in PART.split(','): globals()[w]()
