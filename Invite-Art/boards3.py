# python boards3.py <out> <cocktail1,...|all> [samples] : storyboard pictures for the Cocktail evening. Blush silk, ruby, rose gold, cut gems and champagne
import boards_kit
from boards_kit import *
boards_kit.STROKES['6'] = [arcp(.92, .7, .84, .68, 262, 183), arcp(.5, .7, .42, .29, 180, 535)]
CP = dict(ivory=('#FBEFE6', .5, 0, 0, 0, 0, 0, .1, 4), gold=('#EDBE8E', .17, 1))
CV = ['#FFF1E8', '#FFFFFF', '#FFD9D2', '#FFEDE4', '#FFFFFF', '#F7C9C0']
RUBY, ROSE, PEARL = ('#4A1220', '#8E263E', '#C23C59', '#EE8293'), ('#C45A74', '#EE8FA2', '#FFC2C8', '#FFF0EE'), ('#C9924E', '#F0C684', '#FFE7B8', '#FFFBEE')
cfl = lambda: [garden_rose('#FBEDE4', 'w', 34, 1, 1), garden_rose('#EDBDB8', 'c', 40, .85, 2), garden_rose('#8E2C43', 'r', 40, .9, 3), garden_rose('#E58797', 'p', 34, 1, 4), star()]
def gem(nm, cols, n=8):
    """a brilliant cut stone seen from above: every facet takes its own depth of the colour, as a real one does"""
    M_ = [mat(f'{nm}{i}', c, .07, .15, coat=1) for i, c in enumerate(cols)]; R = [(.52, -.34, 0), (.8, -.2, .5), (1, 0, 0), (1, .08, .5)]; v = [(0, -.34, 0)]
    for r, y, o in R[:3]:
        for i in range(n): a = (i + o) / n * 2 * pi; v.append((cos(a) * r, y, sin(a) * r))
    g = lambda q, i: 1 + q * n + i % n; f, m = [tuple(g(0, i) for i in range(n))], [2]
    for i in range(n): f += [(g(0, i), g(0, i + 1), g(1, i)), (g(0, i), g(1, i), g(2, i)), (g(0, i), g(2, i), g(1, i - 1)), (g(1, i), g(2, i + 1), g(2, i))]; a = i / n * 2 * pi; l = cos(a - 2.2); m += [3 if l > .6 else 1 if l > -.4 else 0, 2 if l > .2 else 1, 1 if i % 2 else 2, 0 if l < 0 else 3]
    me = bpy.data.meshes.new(nm); me.from_pydata(v, [], f); [me.materials.append(x) for x in M_]
    for p, k in zip(me.polygons, m): p.material_index = k
    me.update(); o = bpy.data.objects.new(nm, me); add(o, (0, 99, 0)); return o
def brooch(C, R=1): # the big ruby in its setting
    g = gold(); big, ro, pl = gem('ru', RUBY, 10), gem('ro', ROSE), gem('pe', PEARL); pb = add(sphere(.1, mat('prl', '#FFF4EA', .18, coat=.8), 16), (0, 99, 0)); disc(C, 2.15 * R, g, .1); copy(big, C + V((0, -.1, 0)), s=1.22 * R); tube(ringpts(C, 1.3 * R, 90, -.1), .06 * R, g, True)
    [copy(pb, p, s=R * 1.15) for p in ringpts(C, 1.5 * R, 40, -.16)]; [(copy((big, ro, pl)[i % 3], p, (0, i, 0), (.26, .23, .22)[i % 3] * R), tube(ringpts(p, .28 * R, 24, .02), .02, g, True)) for i, p in enumerate(ringpts(C, 1.87 * R, 18, -.14)[:18])]
    return big, ro, pl, pb
def chain(a, b, dip, y, S, step=30): # a string of set stones between two points
    L = [(a[0] + (b[0] - a[0]) * t / 60, a[1] + (b[1] - a[1]) * t / 60 + dip * 4 * t / 60 * (1 - t / 60)) for t in range(61)]; big, ro, pl, pb = S
    for i, p in enumerate(resample(L, step)): copy((pb, ro, pb, big, pb, pl)[i % 6], P(*p, y), (0, i, 0), (1.15, .17, 1.15, .2, 1.15, .17)[i % 6])
def dyed(): # blush silk with ruby dye spreading from the middle, its edge feathering along the threads
    m = mat('dye', '#FAE6DE', .3, sheen=.5, coat=.2, bump=.05, bscale=40); t = m.node_tree; N, Lk = t.nodes, t.links; b = N['Principled BSDF']; g = N.new('ShaderNodeNewGeometry'); s = N.new('ShaderNodeSeparateXYZ'); Lk.new(g.outputs['Position'], s.inputs[0]); c = N.new('ShaderNodeCombineXYZ'); Lk.new(s.outputs[0], c.inputs[0]); Lk.new(s.outputs[2], c.inputs[2]); ln = N.new('ShaderNodeVectorMath'); ln.operation = 'LENGTH'; Lk.new(c.outputs[0], ln.inputs[0])
    n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = .55; n.inputs['Detail'].default_value = 9; n.inputs['Roughness'].default_value = .62; Lk.new(g.outputs['Position'], n.inputs['Vector']); q = N.new('ShaderNodeMath'); q.operation = 'MULTIPLY_ADD'; q.inputs[1].default_value = 5.2; Lk.new(n.outputs[0], q.inputs[0]); Lk.new(ln.outputs['Value'], q.inputs[2])
    r = N.new('ShaderNodeValToRGB'); d = N.new('ShaderNodeMath'); d.operation = 'DIVIDE'; d.inputs[1].default_value = 12; Lk.new(q.outputs[0], d.inputs[0]); Lk.new(d.outputs[0], r.inputs[0]); e = r.color_ramp.elements; e[0].position, e[0].color = .3, rgb('#6E1C31'); e[1].position, e[1].color = .74, rgb('#FBEAE2')
    for p, h in ((.5, '#A3344F'), (.585, '#C96171'), (.62, '#E5A8A5')): x = e.new(p); x.color = rgb(h)
    Lk.new(r.outputs[0], b.inputs['Base Color']); return m
ICE = ('#6F8798', '#BCCCD8', '#F3F8FB', '#FFFFFF')
def band(C, r, t, rot=(0, 0, 0), stone=0): # a wedding ring standing up, facing us before it is turned; stone: how large a diamond it carries
    g = mat('band', '#EDBB8C', .1, 1, coat=.6); h = t * 1.25; from mathutils import Euler; R = Euler(rot).to_matrix(); n = f'bd{len(bpy.data.objects)}'; o = lathe(n, [(r, -h), (r + t * .55, -h * .85), (r + t * .9, -h * .45), (r + t, 0), (r + t * .9, h * .45), (r + t * .55, h * .85), (r, h), (r - t * .12, 0), (r, -h)], g, 160, loc=(0, 99, 0)); o = o or next(q for q in bpy.context.scene.collection.objects if q.name.startswith(n)); copy(o, C, (R @ Euler((pi / 2, 0, 0)).to_matrix()).to_euler()); C = V(C)
    if stone:
        d = gem('ice', ICE, 10); top = R @ V((0, 0, r + t + stone * .62)); copy(d, C + top, (R @ Euler((-.42, 0, 0)).to_matrix()).to_euler(), stone); q_ = (R @ Euler((-.42, 0, 0)).to_matrix()); cl = add(sphere(.13, g, 14, (1, .7, 1.5)), (0, 99, 0)); [copy(cl, C + top + q_ @ (V((cos(a) * .95, -.08, sin(a) * .95)) * stone), (0, pi / 2 - a, 0), stone) for a in (pi / 4, 3 * pi / 4, 5 * pi / 4, 7 * pi / 4)]; sm = gem('ice', ICE, 10)
        for i in range(1, 8): [copy(sm, C + R @ V((sin(e * (.13 + i * .085)) * (r + t * .5), -h * 1.02, cos(e * (.13 + i * .085)) * (r + t * .5))), (R @ Euler((0, 0, 0)).to_matrix()).to_euler(), t * .42) for e in (-1, 1)]
def glint(C, s, a=0): # a crisp four-point sparkle on a stone, always facing us
    m = mat('glint', '#FFFFFF', .5, emit=5); p = []
    for i in range(8): w = a + i / 8 * 2 * pi; q = s * (1 if i % 4 == 2 else .7 if i % 2 == 0 else .055); p.append((cos(w) * q, 0, sin(w) * q))
    o = add(mesh('gli', [(0, 0, 0)] + p, [(0, i + 1, (i + 1) % 8 + 1) for i in range(8)], m, False), C); o.visible_shadow = False; return o
def cushion(c, s=1):
    c = V(c); vl = mat('cush', '#9A344D', .6, sheen=1, bump=.03, bscale=30); v, f = [], []; N = 48
    for i in range(N + 1):
        for j in range(N + 1): a, b = i / N * 2 - 1, j / N * 2 - 1; q = (1 - a ** 4) * (1 - b ** 4); p = 1 - .13 * (1 - abs(a)) * abs(b) ** 3; w = 1 - .13 * (1 - abs(b)) * abs(a) ** 3; v.append((a * 1.5 * w, b * 1.5 * p, .52 * q ** .45 - .16 * math.exp(-(a * a + b * b) * 16)))
    for i in range(N):
        for j in range(N): k_ = i * (N + 1) + j; f.append((k_, k_ + N + 1, k_ + N + 2, k_ + 1))
    o = add(mesh('cus', v, f, vl), (0, 99, 0)); copy(o, c, (0, 0, .0), s); copy(o, c, (pi, 0, 0), s)
    pb = add(sphere(.07, mat('prl', '#FFF4EA', .18, coat=.8), 12), (0, 99, 0)); [copy(pb, c + V((x * 1.5, y * 1.5, 0)) * s, s=s) for q in range(-12, 13) for x, y in ((q / 12, -1), (-1, q / 12), (1, q / 12))]
def coupe():
    """a wide champagne glass, filled"""
    gl = mat('glass', '#FFF8F4', .03, coat=1, trans=.82); wi = mat('wine', '#F2B95A', .1, coat=1, trans=.12, emit=.42); lathe('cpg', [(.42, 0), (.42, .03), (.06, .07), (.045, .62), (.12, .7), (.42, .83), (.56, 1.02), (.6, 1.2), (.58, 1.2), (.53, 1.03), (.4, .87), (.1, .75)], gl, 40, loc=(0, 99, 0)); lathe('cpw', [(0, .77), (.1, .77), (.4, .89), (.51, 1.02), (.53, 1.08), (0, 1.08)], wi, 40, loc=(0, 99, 0)); O = [o for o in bpy.context.scene.collection.objects if o.name.startswith(('cpg', 'cpw'))]
    return lambda c, s=1: [copy(o, c, s=s) for o in O]
def tower(c, n=5, s=1):
    put = coupe(); c = V(c)
    for j in range(n):
        w = n - j
        for a in range(w):
            for b in range(w - a): put(c + V(((a + b / 2 - (w - 1) / 2) * 1.14, (b - (w - 1) / 3) * .99 , j * 1.14)) * s, s)
def salon(Y=22, wall='#F6E2DA', wide=0):
    m = M['ivory']; big = [(-3000, -2200), (4000, -2200), (4000, 2600), (-3000, 2600)]; floorz(-7.2, mat('flo', '#F8EBE3', .14, coat=.4, vary=.08)); X = [540 + i * 420 + (i > 0) * wide - (i < 0) * wide for i in range(-3, 4)]; A = lambda x, d=0: arch('palace', x - 150 - d - (x == 540) * wide, x + 150 + d + (x == 540) * wide, 1090 - (x == 540) * wide * .3, 2500)
    filled(big, [], Y + 1, .1, 0, mat('bk', '#8A2C41', .7)); filled(big, [A(x) for x in X], Y, .3, .05, mat('hw', wall, .7, bump=.08, bscale=3)); [tube([P(a, b, Y - .35) for a, b in A(x, 12)], .09, gold()) for x in X]
    for s in (-1, 1):
        for y in (3, 10, 17): lathe('cm', [(.85, 0), (.85, .4), (.6, .7), (.5, 1), (.46, 10.5), (.6, 11), (.95, 11.6), (1, 12)], m, 60, .08, 16, loc=(s * 6.1, y, -7.2)); [tube([V((s * 6.1 + cos(a / 40 * 2 * pi) * r, y + sin(a / 40 * 2 * pi) * r, -7.2 + z)) for a in range(40)], .05, gold(), True) for r, z in ((.62, .75), (.55, 10.6))]
def evening(p=1500): area((-9, -15, 9), (0, 0, 0), p, '#FFF1E4', 5); area((0, 6, 12), (0, 14, -7), 2100, '#FFEFE4', 8)


def cocktail1():
    start(**CP); drape(-320, 1400, -500, 2500, .9, dyed(), 9, .55); C = P(540, 960, -1.2); S = brooch(C, 1.02); chain((-60, 250), (1140, 250), 190, -.9, S); chain((-60, 130), (1140, 130), 130, -.9, S); soft(3300, '#FFF3E8', 800); done('cocktail1', '#FFF0EA', .55, .2, CV, 3)
def shot(name, world, wstr, exp, cards, p, cam=None, f=0, look=None): # like done(), with the rings in focus and the rest soft. cam: where the camera stands; f: how soft
    layers.R0 = (0, 0, 1080, 1920); on('x'); studio(cards, 3, p); setup(SM, world, wstr); S = bpy.context.scene; S.view_settings.exposure = exp; c = S.camera; base = c.location.copy()
    if cam: c.location = V(cam)
    if f: c.data.dof.use_dof = True; c.data.dof.focus_distance = abs(c.location.y + 2.7); c.data.dof.aperture_fstop = f
    shoot(OUT, dict(layers={}), name, 's', 26.4, boards_kit.K_, solid=True); print('camera', tuple(base), c.data.lens, flush=True)
def hall(shut=False): # shut: maroon velvet still drawn behind the rings
    m = start(**CP); salon(wide=75); portal('palace', m, 430, 640); v = mat('vel', '#86293F', .9, sheen=.25, coat=0, sss=.05); drape(-200, 340, -60, 1990, -1.6, v, 6, .3, .6, 1); drape(740, 1280, -60, 1990, -1.6, v, 6, .3, .6, -1); chandelier(540, 350, 6, .9, 420); g = gold()
    for e in (-1, 1): lathe('tab', [(0, 0), (.9, 0), (.9, .1), (.2, .25), (.17, 1.6), (.35, 1.8), (1.45, 1.9), (1.5, 1.98), (1.5, 2.06), (0, 2.06)], g, 64, loc=(e * 3.75, 5, -7.2)); tower((e * 3.75, 5, -5.14), 3, .72)
    lathe('ped', [(1.7, 0), (1.7, .16), (1.4, .28), (1.15, .5), (1.05, 1.5), (1.25, 1.72), (1.62, 1.84), (1.68, 2.0), (0, 2.0)], m, 80, loc=(0, -2.6, -7.2)); cushion((0, -2.6, -4.84), 1.0); z = -4.84 + .4
    band((-.58, -2.85, z + .86), .84, .125, (0, 0, .42), .36); band((.58, -2.55, z + .9), .88, .15, (0, 0, -.42), .34); glint((-.56, -3.3, z + 2.12), .62, .16); glint((.72, -3.1, z + 2.2), .46, .16)
    f, lf = cfl(), green(); [bunch((s_ * 3.45, -1.5, -6.9), 1.05, f, lf, 120, .6) for s_ in (-1, 1)]; evening(); area((-5, -13, 4), (0, -2.6, -3.4), 300, '#FFFFFF', 1.6); area((6, -11, 1), (0, -2.6, -3.4), 220, '#FFE9D6', 1.2)
    if shut: drape(-900, 1980, -900, 2500, 2.2, mat('vel2', '#86293F', .9, sheen=.25, coat=0, sss=.05), 13, .5); area((-7, -6, 8), (0, 2, -2), 2600, '#FFE9DF', 5)
def cocktail2(): hall(True); shot('cocktail2', '#FFEDE6', .55, .2, CV, 3, cam=(0, -15.2, -3.0), f=.13)
def cocktail3(): hall(); shot('cocktail3', '#FFEDE6', .6, .24, CV, 3, f=.12)
def cocktail4():
    start(**CP); drape(-400, 1500, -400, 2400, 1.9, mat('vel', '#86293F', .9, sheen=.25, coat=0, sss=.05), 10, .62); C = P(540, 900, .5); S = brooch(P(540, 99999, 99)); big, ro, pl, pb = S; g = gold(); disc(C, 4.35, g, .1, .2); disc(C, 4.2, mat('tray', '#F6E6DC', .4, coat=.3, sheen=.2), 0, .14); [copy(pb, p, s=1.35) for p in ringpts(C, 4.02, 96, -.2)]
    for i, p in enumerate(numeral('6', 540, 900, 540, 50)): q = i % 3; copy((big, ro, pl)[(0, 1, 0, 2)[i % 4]], P(*p, .15), (0, i * 1.7, 0), (.38, .31, .36, .3)[i % 4]); tube(ringpts(P(*p, .22), (.39, .32, .37, .31)[i % 4], 24), .025, g, True)
    f, lf, mo = cfl(), green(), mogra(); cloud([(-30, 1640), (170, 1850), (520, 1970)], f, lf, mo, lambda t: 92, 1.5, .4); cloud([(690, -40), (940, 60), (1110, 260)], f, lf, mo, lambda t: 84, 1.5, .4); soft(3300, '#FFF2E6', 800); done('cocktail4', '#FFEEE8', .55, .2, CV, 3)
def cocktail5():
    m = start(**CP); g = gold(); big = [(-3000, -2200), (4000, -2200), (4000, 2600), (-3000, 2600)]; Y = 6; floorz(-7.2, mat('flo', '#F8EBE3', .14, coat=.4, vary=.08)); A = lambda i, d=0: arch('palace', 540 + i * 330 - 140 - d, 540 + i * 330 + 140 + d, 960, 2500); filled(big, [A(i) for i in range(-3, 4)], Y, .3, .05, mat('hw', '#F6DFD7', .7, bump=.08, bscale=3)); filled(big, [], Y + 1.4, .1, 0, mat('lit', '#F8DDBB', .6, emit=.5)); [tube([P(a, b, Y - .3) for a, b in A(i, 13)], .06, g) for i in range(-3, 4)]; put = coupe()
    z = lambda y: P(0, y, Y + .7).z; bt = [(.26, 0), (.28, .05), (.28, .95), (.1, 1.35), (.1, 1.75), (.13, 1.78), (0, 1.8)]; cols = ('#7E253E', '#B4626E', '#C98F52', '#3E1220')
    for i, c in enumerate(cols): lathe(f'bot{i}', bt, mat(f'bo{i}', c, .06, coat=1, trans=.35), 32, loc=(0, 99, i))
    B_ = [o for o in bpy.context.scene.collection.objects if o.name.startswith('bot')]
    for i in range(-2, 3):
        for r, py in enumerate((1010, 1180)):
            h = z(py); cx = P(540 + i * 330, py, Y + .7).x; block(cx - 1.7, cx + 1.7, Y + .35, Y + 1.2, h - .09, h, g, bev=.02)
            for j in range(5): x = cx - 1.2 + j * .6; put((x, Y + .7, h), .52) if (i + r) % 2 else copy(B_[(i + j + r) % 4], (x, Y + .7, h), s=.72)
    bar = -7.2 + 3.3; block(-9, 9, 2.2, 3.6, -7.2, bar - .25, mat('mar', '#7E253E', .25, coat=.8, bump=.05), bev=.05); block(-9.2, 9.2, 1.9, 3.8, bar - .25, bar, M['ivory'], bev=.06); [tube([V((x - .8, 2.12, -6.9)), V((x - .8, 2.12, bar - .9)), V((x, 2.12, bar - .45)), V((x + .8, 2.12, bar - .9)), V((x + .8, 2.12, -6.9))], .04, g) for x in [i * 1.9 for i in range(-4, 5)]]
    tower((0, 2.9, bar), 3, .62); [put((x, 2.6, bar), .62) for x in (-3.2, -2.5, 2.5, 3.2)]; f, lf = cfl(), green(); [bunch((s * 4.2, 1.6, bar + .3), .85, f, lf, 100, .52) for s in (-1, 1)]
    for s in (-1, 1): lathe('sto', [(.62, 0), (.62, .08), (.08, .16), (.08, 2.1), (.3, 2.2), (.62, 2.25), (.7, 2.4), (.66, 2.6), (0, 2.68)], mat('vel', '#9A344D', .6, sheen=1), 48, loc=(s * 1.75, -.4, -7.2)); tube([V((s * 1.75 + cos(a / 40 * 2 * pi) * .63, -.4 + sin(a / 40 * 2 * pi) * .63, -4.95)) for a in range(40)], .05, g, True)
    chandelier(540, 190, 2, .8, 300); evening(1300); done('cocktail5', '#FFEDE6', .6, .24, CV, 3)
def cocktail6():
    start(**CP); drape(-320, 1400, -500, 2500, 1.4, mat('bsilk', '#FAE6DE', .3, sheen=.5, coat=.2, bump=.05, bscale=40), 9, .5); band(P(540, 900, -.4), 4.0, .34, (0, 0, 0), .86); band(P(600, 1400, -.4), 1.75, .26, (pi - .1, 0, .75), .62); f, lf, mo = cfl(), green(), mogra(); cloud([(-30, 1500), (120, 1740), (420, 1900), (700, 1980)], f, lf, mo, lambda t: 92, 1.5, .5); cloud([(700, -60), (960, 60), (1120, 280)], f, lf, mo, lambda t: 80, 1.5, .5); soft(3300, '#FFF3E8', 800); done('cocktail6', '#FFF0EA', .55, .2, CV, 3)
ALL = [f'cocktail{i}' for i in range(1, 7)]
if __name__ == '__main__': run(globals())
