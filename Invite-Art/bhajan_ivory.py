# Bhajan Sandhya: a marble temple on still water at dusk. Purple evening, pearl, pink lotus
from five import *
BP, DUSK, bfl = B1.BP, B1.DUSK, B1.bfl
def lots(): # a little light passes through the petals, so the hearts are not dark from above
    L = B1.lots()
    for o, c in zip(L, ('#EFA9BE', '#FBE3E6')):
        for s in o.data.materials: b = s.node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value = rgb(c); b.inputs['Emission Strength'].default_value = .13
    return L
NIGHT = [(0, '#E9BFD3'), (.36, '#D6A9CF'), (.5, '#A985BE'), (.7, '#684D94'), (1, '#37265F')]


def lake(z=F_, cut=9.1):
    w = lambda: mat('lake', '#75609A', .03, coat=1, bump=.05, bscale=1.3)
    for tag, y0, y1 in (('floor', -25, cut), ('far', cut, 94)): on(tag); plane(z, w(), y0, y1, 130)
def pads(L): # each lotus keeps its distance: the near ones move past you, the far ones stay
    for tag, near in (('lot1', True), ('lot2', False)): on(tag); B1.pads([p for p in L if (p[1] < 2) == near])
def bells(g, y=820):
    for i, x in enumerate((215, 865)): on(f'bell{i}'); bell(P(x, y, -2.2), .62); tube([P(x, y, -2.2) + V((0, 0, .8)), P(x, -900, -2.2)], .022, mat('cord', '#C9A06A', .7))


def title():
    m = begin(); s = look(**BP); on('sky'); sky_(DUSK); lake(); on('t1'); B1.shrine(); on('gate'); A = portal('temple', s, 425, 640)
    pads([(-2.5, 1, .9), (2.6, 3, .9), (-1.2, 6, .8), (3.2, -1.2, 1), (-3.4, -1.6, 1.05), (1, 8.4, .8), (-3, 8, .9), (.4, -2.6, .85), (-1.5, -4.2, .95), (2.4, -4.8, 1.05)]); bells(gold()); on('toran')
    strands([(x, n) for x, n in ((150, 5), (930, 5), (290, 2.2), (790, 2.2))], toparch(A), mogra(), bfl(), -2.2); on('x'); B1.dusk(); ready('#DDD0EE', .6, .05)
    q, c = scene(m, 'a', hole=1); q('floor', 'floor far', 0, .75, floor=F_, near=12, **c); q('lot2', 'lot2', 32, **c); q('lot1', 'lot1', 25.5, **c); [q(f'bell{i}', f'bell{i}', 24.2, .95, without='gate', swing=1, bell=i, **c) for i in (0, 1)]; q('gate', 'gate', 24.4, behind='floor far', without='toran bell0 bell1', **c); q('toran', 'toran', 23.9, .9, without='gate', swing=1, **c); pack_(m, 'a', (540, 1085))


def water():
    """the lake from above: lotuses drift in from the edges and settle as a 4"""
    m = begin(); look(**BP); on('wall'); face(mat('lk', '#503A74', .45, bump=.5, bscale=.5)); L = lots(); pm = mat('pad', '#62887A', .7, vary=.15); q = []
    for i in range(5200):
        x, y = rnd.uniform(-260, 1340), rnd.uniform(-660, 2580); far = max(abs(x - 540) / 470, abs(y - 960) / 790)
        if far > 1 and not any(math.dist((x, y), p) < 96 for p in q):
            q.append((x, y)); z = rnd.uniform(.55, .85); on('corner' if i % 2 else 'wall'); p = P(x, y, .9 - .5 * (i % 2)); add(mesh('pad', [(0, 0, 0)] + [(cos(t) * z, 0, sin(t) * z) for t in B1.ROUND], [(0, j, j + 1) for j in range(1, 31)], pm), p, (0, i, 0)); len(q) % 3 == 0 and copy(L[i % 2], p - V((0, .15, 0)), (pi / 2, i, 0), .66)
    flat('#DDD0EE', .6, .05, 3300, '#FFE6DC', 900); wall_shot(m); m['bits'] = dict(rows=rows('4', 540, 880, 600, 84, 112, (6, 6, 7)), d=26.9); pack_(m, 'b', (540, 880))


def venue():
    """harmonium and tabla waiting on the terrace, the temple far over the water"""
    m = begin(); s = look(**BP); on('sky'); sky_(NIGHT); on('t1'); lake(F_, -24.9); B1.shrine(62)
    for o in bpy.context.scene.collection.objects:
        if o.name.startswith('tower') : o.scale = [v * .72 for v in o.scale]
    on('gate'); A = portal('temple', s, 470, 520); on('floor'); block(-14, 14, -25, 3, -7.6, -6.65, s, bev=.06); fl = bfl(); M['cloth'] = mat('cl3', '#EFE2DE', .8, sheen=.7, bump=.12, bscale=16); M['rose'] = mat('rs2', '#8A4F3A', .35, coat=.5, bump=.12, bscale=3); M['dkw'] = mat('dk2', '#6A3A34', .35, coat=.5); M['red2'] = M['cloth']
    on('music'); K.instruments(fl); on('pots'); L = lots(); [copy(L[i % 2], (x, y, -6.6), (0, 0, i), z) for i, (x, y, z) in enumerate(((-4, -1.9, .85), (4.1, -1.7, .9), (-3.2, -3.4, .7), (3.3, -3.5, .7), (-4.4, -3.9, .6), (4.5, -4.1, .6)))]
    on('toran'); strands([(x, n) for x, n in ((150, 5.2), (195, 4), (930, 5.2), (885, 4))], toparch(A), mogra(), fl, -2.2); on('x'); B1.dusk(1.5, 1100); ready('#DDD0EE', .6, .05)
    q = shots_(m, 'c'); q('sky', 'sky', 36, .55, solid=True); q('t1', 't1 far floor', 35.4, .8); q('terrace', 'floor', 0, .75, floor=-6.65, near=12, dry=1); q('music', 'music', 26.4, 1); q('pots', 'pots', 25); q('gate', 'gate', 24.4, behind='floor'); q('toran', 'toran', 23.9, .9, swing=1); pack_(m, 'c')


def close():
    """a full moon over the water carries the last words"""
    m = begin(); s = look(**BP); on('sky'); sky_([(0, '#B98FC4'), (.38, '#8E6BAF'), (.5, '#6A4E98'), (.72, '#46326F'), (1, '#2C1F52')]); on('disc'); mm = mat('bigmoon', '#FFF0DA', 1, emit=.97, bump=.2, bscale=1.2, pure=True); c = P(540, 800, 92); add(sphere(1, mm, 96), c, s=4.4 * k(92)); cr = mat('crater', '#F8E4CC', 1, emit=.95, pure=True); [add(sphere(1, cr, 40, (1, .05, 1)), P(540 + a, 800 + b, 92 - 4.5 * k(92)), s=z * 2) for a, b, z in ((-290, -150, 1.5), (270, -215, 1.15), (300, 170, 1.7), (-240, 230, 1.2), (-60, 345, 1.0), (70, -350, .85), (-340, 60, .7))]
    lake(); on('t1'); far = mat('farst', '#8C76AE', .85); near = M['ivory']
    for px, y, z, mt in ((40, 34, 1.15, far), (1030, 34, 1.2, far), (170, 27, .7, far), (915, 27, .8, far), (-70, 27, 1, far), (1150, 27, 1, far)): b = P(px, 1150, y); b.z = F_; lathe('tower', [(1.9, 0), (2.0, .3), (1.98, 1.6), (1.82, 3.2), (1.5, 4.9), (1.02, 6.3), (.62, 7.0), (.9, 7.15), (.95, 7.4), (.6, 7.6), (.3, 7.75), (.34, 8.0), (.14, 8.2), (.04, 8.9), (0, 9)], mt, 96, .09, 18, b, z)
    pads([(x * .9, y, z) for x, y, z in ((-3, -5, 1.3), (3.1, -4.4, 1.25), (-.4, -3.2, 1.0), (-4, -1, 1.05), (4.2, -.2, 1.1), (1.6, 1.2, .95), (-2, 2.4, 1), (.3, 5.2, .9), (3.6, 5.6, 1), (-4.4, 7, 1), (-1.4, 8.2, 1), (2.2, 8.4, 1))])
    on('x'); area((-12, -17, 13), (0, 1, -3), 2600, '#FFE9DE', 5); area((12, -14, 4), (0, 0, -4), 1500, '#C9B8FF', 8); ready('#B7A2DC', .5, .05); q = shots_(m, 'd'); q('bg', 'sky', 36, .55, solid=True); q('disc', 'disc', 35.8, .8); q('t1', 't1 far', 35.4, .8); trim(m, 'd_t1'); q('floor', 'floor far', 0, .75, floor=F_, near=12); q('lot2', 'lot2', 32); q('lot1', 'lot1', 25.5); pack_(m, 'd')


def door():
    """one great petal, used many times, and the lotus heart that holds them"""
    import openings as Op
    m = begin(); Op.OUT = OUT; pk = mat('vn', '#FFE3EC', .5); Op.giant('petal', 1900, 16, 4.3, Op.ramp('lp', [(0, '#FFF6EE'), (.25, '#FBD3DE'), (.65, '#F2A9C0'), (1, '#DE7FA3')], .55, .25), pk, 13, .16, .06)
    look(**BP); on('seal'); C = P(540, 960, -.1); f = bfl(); disc(C, 2.1, gold()); disc(C, 1.95, mat('pearl2', '#F3E9EE', .5), -.1); L = lots()[0]; copy(L, C + V((0, -.35, 0)), (pi / 2, 0, 0), 1.9); bd = add(sphere(.07, mat('pr', '#FFF8F2', .2, coat=.7), 14), (0, 99, 0)); [copy(bd, p) for p in ringpts(C, 2.02, 60, -.2)]
    flat('#EADDF2', .5, .05, 4000, '#FFF0EA', 900); hide('seal'); shoot(OUT, m, 'petal', 'petal', 26.4, .6); hide('seal', False); hide('petal'); seal_shot(m); pack_(m, 'door')
def air():
    L = lots; R = lambda i, s: up(lambda: L()[i], s); G = lambda i, s: up(lambda: bfl()[i], s); cells([pet('#EFA9BE'), pet('#FBE3E6', 1.6, .5), pet('#D9B7DE', 1.7, .44), pet('#F6C9D2', 1.6, .46), R(0, 1.05), R(1, 1.05), R(0, 1.08), R(1, 1.08), G(0, 1.75), pet('#7FA08F', 1.8, .4, .4, .15, 0), G(1, 1.75), pet('#FFF1EC', 1.6, .42)])


if __name__ == '__main__': go(a=title, b=water, c=venue, d=close, door=door, petals=air)
