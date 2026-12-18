# 3D parts shared by every function invite. Blender (bpy) as a Python module.
# Layout uses the same 1080 x 1920 design px as the site: P(px, py, y) puts a point so it appears there from the camera, y metres deep.
import bpy, math, os, random
from mathutils import Vector, Matrix, Euler

CAM = 26.4
pi, sin, cos = math.pi, math.sin, math.cos
rnd = random.Random(7)
M = {}


def reset(seed=7):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    M.clear(); rnd.seed(seed)


def k(y): return (CAM + y) / CAM
def P(px, py, y=0): return Vector(((px - 540) / 100 * k(y), y, (960 - py) / 100 * k(y)))


def rgb(h):
    h = h.lstrip('#'); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c) + (1,)


def mat(name, col='#ffffff', rough=.5, metal=0, emit=0, trans=0, coat=0, sheen=0, bump=0, bscale=8, vary=0, sss=0, ior=1.45, pure=False):
    if name in M: return M[name]
    m = bpy.data.materials.new(name); m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links; b = n['Principled BSDF']; b.inputs['Base Color'].default_value = rgb(col)
    for a, v in (('Roughness', rough), ('Metallic', metal), ('Transmission Weight', trans), ('Coat Weight', coat), ('Sheen Weight', sheen), ('Subsurface Weight', sss), ('IOR', ior)): b.inputs[a].default_value = v
    if sss: b.inputs['Subsurface Radius'].default_value = (.3, .12, .05)
    if pure: b.inputs['Base Color'].default_value = (0, 0, 0, 1); b.inputs['Specular IOR Level'].default_value = 0
    if emit: b.inputs['Emission Color'].default_value = rgb(col); b.inputs['Emission Strength'].default_value = emit
    if bump or vary:
        t = n.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = bscale; t.inputs['Detail'].default_value = 6; c = n.new('ShaderNodeTexCoord'); l.new(c.outputs['Object'], t.inputs['Vector'])
        if bump: q = n.new('ShaderNodeBump'); q.inputs['Strength'].default_value = bump; q.inputs['Distance'].default_value = .05; l.new(t.outputs['Fac'], q.inputs['Height']); l.new(q.outputs['Normal'], b.inputs['Normal'])
        if vary:
            o = n.new('ShaderNodeObjectInfo'); h = n.new('ShaderNodeHueSaturation'); h.inputs['Color'].default_value = rgb(col); r = n.new('ShaderNodeMapRange'); r.inputs['To Min'].default_value = 1 - vary; r.inputs['To Max'].default_value = 1 + vary * .6
            l.new(o.outputs['Random'], r.inputs['Value']); l.new(r.outputs['Result'], h.inputs['Value']); l.new(h.outputs['Color'], b.inputs['Base Color'])
    if name == 'flame':
        c = n.new('ShaderNodeTexCoord'); s = n.new('ShaderNodeSeparateXYZ'); r = n.new('ShaderNodeValToRGB'); l.new(c.outputs['Generated'], s.inputs[0]); l.new(s.outputs['Z'], r.inputs['Fac']); l.new(r.outputs['Color'], b.inputs['Emission Color']); r.color_ramp.elements.new(.45)
        for e, (p, h) in zip(r.color_ramp.elements, ((0, '#FFC638'), (.4, '#FF8A12'), (1, '#E8380A'))): e.position = p; e.color = rgb(h)
    M[name] = m; return m


gold = lambda: mat('gold', '#E8B04A', .24, 1, bump=.12, bscale=14)
brass = lambda: mat('brass', '#C88A34', .3, 1, bump=.25, bscale=10)
old = lambda: mat('old', '#8C5A20', .42, 1, bump=.3, bscale=7)


def add(o, loc=None, rot=None, s=None, m=None):
    if o.name not in bpy.context.scene.collection.objects: bpy.context.scene.collection.objects.link(o)
    if loc is not None: o.location = loc
    if rot is not None: o.rotation_euler = rot
    if s is not None: o.scale = (s, s, s) if isinstance(s, (int, float)) else s
    if m is not None: o.data.materials.clear(); o.data.materials.append(m)
    return o


def copy(o, loc, rot=(0, 0, 0), s=1, m=None):
    c = o.copy()
    if m is not None: c.data = o.data.copy(); c.data.materials.clear(); c.data.materials.append(m)
    return add(c, loc, rot, s)


def mesh(name, v, f, m=None, smooth=True, mats=None):
    d = bpy.data.meshes.new(name); d.from_pydata([tuple(x) for x in v], [], f); d.update()
    if smooth: d.polygons.foreach_set('use_smooth', [True] * len(d.polygons))
    if m: d.materials.append(m)
    return bpy.data.objects.new(name, d)


def lathe(name, prof, m, seg=64, flute=0, fn=0, loc=None, s=1, rot=(0, 0, 0)):
    """prof: [(radius, height)] from bottom to top, smoothed; flute: depth of vertical ribs"""
    q = []
    for i in range(len(prof) - 1):
        p0, p1, p2, p3 = prof[max(0, i - 1)], prof[i], prof[i + 1], prof[min(len(prof) - 1, i + 2)]
        for j in range(5):
            t = j / 5; q.append(tuple(.5 * (2 * p1[a] + (p2[a] - p0[a]) * t + (2 * p0[a] - 5 * p1[a] + 4 * p2[a] - p3[a]) * t * t + (3 * p1[a] - p0[a] - 3 * p2[a] + p3[a]) * t ** 3) for a in (0, 1)))
    q.append(prof[-1]); v, f = [], []
    for r, z in q:
        for i in range(seg): a = i / seg * 2 * pi; w = max(r, .0005) * (1 + flute * abs(cos(a * fn / 2)) if flute else 1); v.append((cos(a) * w, sin(a) * w, z))
    for j in range(len(q) - 1):
        for i in range(seg): a, b = j * seg + i, j * seg + (i + 1) % seg; f.append((a, b, b + seg, a + seg))
    return add(mesh(name, v, f, m), loc, rot, s)


def tube(pts, r, m, cyc=False, y=None):
    c = bpy.data.curves.new('tube', 'CURVE'); c.dimensions = '3D'; c.bevel_depth = r; c.bevel_resolution = 4; s = c.splines.new('POLY'); s.points.add(len(pts) - 1)
    for p, q in zip(s.points, pts): p.co = (*q, 1)
    s.use_cyclic_u = cyc; c.materials.append(m); return add(bpy.data.objects.new('tube', c))


def sphere(r=1, m=None, seg=20, sc=(1, 1, 1)):
    v, f = [(0, 0, r * sc[2])], []; n = seg // 2
    for j in range(1, n):
        for i in range(seg): a, b = j / n * pi, i / seg * 2 * pi; v.append((sin(b) * sin(a) * r * sc[0], cos(b) * sin(a) * r * sc[1], cos(a) * r * sc[2]))
    v.append((0, 0, -r * sc[2])); e = len(v) - 1
    for i in range(seg): f.append((0, 1 + (i + 1) % seg, 1 + i)); f.append((e, 1 + (n - 2) * seg + i, 1 + (n - 2) * seg + (i + 1) % seg))
    for j in range(n - 2):
        for i in range(seg): a = 1 + j * seg + i; b = 1 + j * seg + (i + 1) % seg; f.append((a, b, b + seg, a + seg))
    return mesh('ball', v, f, m)


# ---------- arches: 2D outlines in design px, left foot to right foot
def foils(base, n, bulge=.5):
    """scallops between n+1 points taken evenly along a base curve, curving outward"""
    L = [0]
    for a, b in zip(base, base[1:]): L.append(L[-1] + math.dist(a, b))
    def at(t):
        t *= L[-1]
        for i in range(1, len(L)):
            if t <= L[i]: f = (t - L[i - 1]) / (L[i] - L[i - 1] or 1); return tuple(base[i - 1][a] + (base[i][a] - base[i - 1][a]) * f for a in (0, 1))
        return base[-1]
    pts = [at(i / n) for i in range(n + 1)]; out = []
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        c, d = ((x0 + x1) / 2, (y0 + y1) / 2), math.dist((x0, y0), (x1, y1)); nx, ny = (y1 - y0) / d, -(x1 - x0) / d
        for j in range(12): a = j / 12 * pi; out.append((c[0] - cos(a) * (x1 - x0) / 2 + nx * sin(a) * d * bulge, c[1] - cos(a) * (y1 - y0) / 2 + ny * sin(a) * d * bulge))
    return out + [pts[-1]]


def arch(kind, x0, x1, sp, bot=2100):
    c, w = (x0 + x1) / 2, (x1 - x0) / 2; S = [i / 60 for i in range(61)]
    if kind == 'haveli': b = [(c - cos(t * pi) * w, sp - sin(t * pi) * w) for t in S]; m = foils(b, 9)
    elif kind == 'palace': # pointed, deeply cusped
        h = [(c - w * cos(t * pi / 2) ** .9, sp - w * 1.18 * (sin(t * pi / 2) ** 1.1)) for t in S]; m = foils(h + [(2 * c - x, y) for x, y in h[::-1][1:]], 10, .46)
    elif kind == 'temple': # stepped shoulders and an ogee peak
        h = [(x0, sp), (x0 + w * .13, sp), (x0 + w * .13, sp - w * .2), (x0 + w * .25, sp - w * .2)]
        for t in S: u = 1 - t; h.append((x0 + w * .25 + w * .75 * (3 * u * u * t * .02 + 3 * u * t * t * .78 + t ** 3), sp - w * .2 - w * (3 * u * u * t * .62 + 3 * u * t * t * .72 + t ** 3 * 1.08)))
        m = h + [(2 * c - x, y) for x, y in h[::-1][1:]]
    elif kind == 'sheesh': # stepped fan
        h = [(x0, sp)]; a = w * .16
        for i in range(3): h += [(x0 + a * (i + 1), sp - a * 1.1 * i), (x0 + a * (i + 1), sp - a * 1.1 * (i + 1))]
        e = h[-1]; h += [(e[0] + (c - e[0]) * sin(t * pi / 2), e[1] - w * .52 * (1 - cos(t * pi / 2)) * .8 - w * .16 * t) for t in S[1:]]; m = h + [(2 * c - x, y) for x, y in h[::-1][1:]]
    else: # mandap: flat top with a scalloped valance
        m = foils([(x0 + (x1 - x0) * t, sp - 26 * sin(t * pi)) for t in S], 9, .42)
    return [(x0, bot)] + m + [(x1, bot)]


def filled(outer, holes, y, ext, bev, m, smooth=True):
    c = bpy.data.curves.new('wall', 'CURVE'); c.dimensions = '2D'; c.fill_mode = 'BOTH'; c.extrude = ext; c.bevel_depth = bev; c.bevel_resolution = 3
    for pts in [outer] + holes:
        s = c.splines.new('POLY'); s.points.add(len(pts) - 1); s.use_cyclic_u = True
        for p, q in zip(s.points, pts): v = P(*q, y); p.co = (v.x, v.z, 0, 1)
    c.materials.append(m); return add(bpy.data.objects.new('wall', c), (0, y, 0), (pi / 2, 0, 0))


RECT = [(-900, -900), (1980, -900), (1980, 2800), (-900, 2800)]


def resample(pts, step):
    out, acc = [pts[0]], 0
    for a, b in zip(pts, pts[1:]):
        d = math.dist(a, b); t = step - acc
        while t <= d: out.append((a[0] + (b[0] - a[0]) * t / d, a[1] + (b[1] - a[1]) * t / d)); t += step
        acc = d - (t - step)
    return out


def grow(pts, d):
    """push an arch outline outward from its opening by d px"""
    out = []
    for i, p in enumerate(pts):
        a, b = pts[max(0, i - 2)], pts[min(len(pts) - 1, i + 2)]; l = math.dist(a, b) or 1; out.append((p[0] + (b[1] - a[1]) / l * d, p[1] - (b[0] - a[0]) / l * d))
    return out


def gate(kind, x0, x1, sp, y, m, motif=None, steps=3, bead='gold', pitch=150, mm=None, trim=True):
    """a thick carved wall: the opening steps inward in mouldings, with a gold rope, beads and raised motifs on its face"""
    A = arch(kind, x0, x1, sp); e = .22; grow = lambda _, d: arch(kind, x0 - d, x1 + d, sp - (d if kind == 'mandap' else 0))
    for i in range(steps): filled(RECT, [grow(A, (steps - 1 - i) * 17)], y + i * .42, e, .045, m if i % 2 == 0 else mm or m)
    if trim:
        tube([P(px, py, y - e - .06) for px, py in grow(A, (steps - 1) * 17 + 16)], .085, gold()); tube([P(px, py, y - e - .03) for px, py in grow(A, (steps - 1) * 17 + 46)], .045, gold())
        b = add(sphere(.075, gold() if bead == 'gold' else mat('pearl', '#FFF4E0', .18, coat=.6)), (0, 99, 0))
        for px, py in resample(grow(A, (steps - 1) * 17 + 31), 17): copy(b, P(px, py, y - e - .08))
        for px, py in resample(A, 26): copy(b, P(px, py, y + (steps - 1) * .42 - e - .04), s=.8)
    if motif:
        lo = grow(A, 92); inside = lambda px, py: any(abs(px - q[0]) < 62 and abs(py - q[1]) < 62 for q in lo) or (min(abs(px - q[0]) for q in lo) < 40 and any(q[1] < py and abs(q[0] - px) < 60 for q in lo) and x0 - 60 < px < x1 + 60) or (x0 - 70 < px < x1 + 70 and py > sp) or (x0 < px < x1 and any(abs(q[0] - px) < 22 and q[1] - 70 < py for q in lo))
        for r in range(-5, 16):
            for c in range(-5, 12):
                px, py = 540 + (c - 3) * pitch + (r % 2) * pitch / 2, r * pitch * .62 * 1.2
                if not inside(px, py) and -260 < px < 1340: copy(motif, P(px, py, y - e - .04), (0, 0, 0), k(y))
    return A


# ---------- small relief motifs (facing the camera, about 1 unit tall)
def relief(shapes, m, ext=.03, bev=.02):
    c = bpy.data.curves.new('motif', 'CURVE'); c.dimensions = '2D'; c.fill_mode = 'BOTH'; c.extrude = ext; c.bevel_depth = bev
    for pts in shapes:
        s = c.splines.new('POLY'); s.points.add(len(pts) - 1); s.use_cyclic_u = True
        for p, q in zip(s.points, pts): p.co = (*q, 0, 1)
    c.materials.append(m); o = bpy.data.objects.new('motif', c); dg = None; add(o, (0, 99, 0), (pi / 2, 0, 0)); bpy.context.view_layer.update()
    d = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); d.transform(Matrix.Rotation(pi / 2, 4, 'X')); bpy.data.objects.remove(o); return add(bpy.data.objects.new('motif', d), (0, 99, 0))


def drop(cx, cy, a, l, w): # a leaf-shaped outline pointing along angle a
    q = [(t * l, w * sin(pi * t ** .75) * (1 if s else -1)) for s in (1, 0) for t in ([i / 10 for i in range(11)] if s else [i / 10 for i in range(9, 0, -1)])]
    return [(cx + x * cos(a) - y * sin(a), cy + x * sin(a) + y * cos(a)) for x, y in q]


def flowerlet(m, n=8, r=.42): return relief([drop(cos(i / n * 2 * pi) * .09, sin(i / n * 2 * pi) * .09, i / n * 2 * pi, r - .09, .085) for i in range(n)], m)
def sprig(m): return relief([drop(0, -.1, pi / 2 + a, .5 - abs(a) * .08, .085) for a in (-1.15, -.58, 0, .58, 1.15)] + [drop(0, -.16, -pi / 2, .26, .03)], m)
def diamond(m): return relief([[(0, .34), (.07, .2), (0, .07), (-.07, .2)]] + [[(x * cos(a) - y * sin(a), x * sin(a) + y * cos(a)) for x, y in [(.1 + j * .1, -.03), (.17 + j * .1, -.03), (.17 + j * .1, .2 - j * .055), (.1 + j * .1, .2 - j * .055)]] for a in (0, pi / 2, pi, 3 * pi / 2) for j in range(3)], m)


# ---------- plants
def petal(l, w, cup=.3, curl=.2, n=7, r=5, ruffle=0, tip=.6):
    v, f = [], []
    for i in range(n + 1):
        t = i / n; ww = w * (sin(pi * min(1, t ** tip * .97 + .03)) ** .8 if i < n else .05)
        for j in range(r + 1): s = j / r * 2 - 1; v.append((s * ww, t * l, cup * (s * s * ww * .9) + curl * l * t * t + ruffle * sin(s * 7 + i) * t * .12 * l))
    for i in range(n):
        for j in range(r): a = i * (r + 1) + j; f.append((a, a + 1, a + r + 2, a + r + 1))
    return v, f


def bloom(name, rings, m):
    """rings: (count, length, width, lift angle, offset, cup, curl, ruffle), petals opening around +Z"""
    V, Fc, o = [], [], 0
    for n, l, w, lift, off, cup, curl, ruf, tip in rings:
        v, f = petal(l, w, cup, curl, ruffle=ruf, tip=tip)
        for i in range(n):
            R = Euler((0, 0, (i + off) / n * 2 * pi)).to_matrix() @ Euler((lift + rnd.uniform(-.06, .06), 0, 0)).to_matrix()
            V += [R @ Vector(x) for x in v]; Fc += [tuple(a + o for a in q) for q in f]; o += len(v)
    return add(mesh(name, V, Fc, m), (0, 99, 0))


def marigold(col='#F29A12', nm='m1'):
    return bloom(nm, [(16, .5, .17, .12, 0, .5, .2, 1.1, 2.4), (17, .47, .15, .4, .5, .5, .2, 1.1, 2.4), (15, .42, .14, .68, .2, .5, .15, 1.1, 2.4), (13, .37, .13, .94, .7, .5, .1, 1.1, 2.4), (10, .31, .11, 1.18, .3, .5, 0, 1, 2.4), (7, .25, .09, 1.4, .6, .5, 0, 1, 2.4)], mat('mari' + nm, col, .55, sss=.25, vary=.2))


def rose(col='#B3122B', nm='r1'):
    return bloom(nm, [(6, .5, .31, .25, 0, .8, .4, .25, 1.9), (6, .47, .29, .62, .5, 1, .25, .2, 1.9), (5, .42, .26, .95, .2, 1.2, .1, .1, 1.9), (5, .38, .21, 1.2, .6, 1.4, -.05, .1, 1.9), (3, .34, .17, 1.42, .1, 1.6, -.1, 0, 1.9)], mat('rose' + nm, col, .48, sss=.2, vary=.15, sheen=.3))


def lotus(col='#E4709B', nm='l1'):
    return bloom(nm, [(9, 1, .27, .22, 0, .9, .3, 0, 1), (9, .95, .26, .62, .5, .9, .22, 0, 1), (8, .85, .24, .98, 0, .9, .15, 0, 1), (6, .7, .2, 1.28, .5, .9, .08, 0, 1)], mat('lotus' + nm, col, .42, sss=.35, vary=.08))


def leafy(m, l=1, w=.22): v, f = petal(l, w, .5, .22, n=10, tip=.85); return add(mesh('leaf', v, f, m), (0, 99, 0))


def mogra(): return add(sphere(.07, mat('mogra', '#FFFBEC', .45, sss=.3), 10, (1, 1, 1.35)), (0, 99, 0))


def string(p0, p1, dip, kinds, gap, s=1, jit=.12):
    """a garland hanging between two points"""
    n = 60; L = [p0.lerp(p1, i / n) - Vector((0, 0, dip * 4 * (i / n) * (1 - i / n))) for i in range(n + 1)]; tube(L, .02, mat('thread', '#7A5A22', .8)); acc, j = 0, 0
    for a, b in zip(L, L[1:]):
        acc += (b - a).length
        if acc >= gap: acc -= gap; o = kinds[j % len(kinds)]; j += 1; copy(o, b + Vector((0, rnd.uniform(-.05, .05), 0)), (pi / 2 + rnd.uniform(-jit, jit) * 3, rnd.uniform(0, 6.28), rnd.uniform(-.5, .5)), s * rnd.uniform(.9, 1.12))


def hang(top, length, mog, flower, s=.6, end=None):
    tube([top, top - Vector((0, 0, length))], .012, mat('thread', '#7A5A22', .8)); n = int(length / .17)
    for i in range(n): copy(mog, top - Vector((rnd.uniform(-.02, .02), rnd.uniform(-.02, .02), i * .17 + .1)), (rnd.uniform(-.3, .3), 0, 0), rnd.uniform(.9, 1.2))
    for z, q in ((length, 1), (length * .5, .75)): copy(flower, top - Vector((0, .05, z)), (pi / 2, rnd.uniform(0, 6), 0), s * q)
    if end: end(top - Vector((0, 0, length + .35)))


def swag_row(x0, x1, py, y, n, dip, fl, mog, s=.62, drops=2.2):
    """a full toran: marigold loops, a second mogra loop and hanging strings at every peak"""
    for i in range(n):
        a, b = P(x0 + (x1 - x0) * i / n, py, y), P(x0 + (x1 - x0) * (i + 1) / n, py, y)
        string(a, b, dip, fl, .34 * s / .62, s); string(a - Vector((0, -.1, .1)), b - Vector((0, -.1, .1)), dip * 1.55, [mog], .13, 1)
    for i in range(n + 1):
        a = P(x0 + (x1 - x0) * i / n, py, y - .15); copy(fl[0], a, (pi / 2, 0, 0), s * 1.7); hang(a, drops * (1 if i % 2 == 0 else .7), mog, fl[i % len(fl)], s * .9, lambda p: bell(p, .34))


# ---------- brass and fire
def bell(loc, s=1, chain=0):
    lathe('bell', [(.62, 0), (.66, .05), (.56, .16), (.44, .5), (.38, .86), (.3, 1.06), (.1, 1.16), (.07, 1.24), (.12, 1.3), (0, 1.36)], brass(), loc=loc, s=s); copy(sphere(.12, old()), loc + Vector((0, 0, -.1 * s)), s=s)
    for z, r in ((.1, .62), (.62, .435), (.9, .37)): tube([loc + Vector((cos(i / 32 * 2 * pi) * r, sin(i / 32 * 2 * pi) * r, z)) * 1 if s == 1 else loc + Vector((cos(i / 32 * 2 * pi) * r * s, sin(i / 32 * 2 * pi) * r * s, z * s)) for i in range(32)], .025 * s, gold(), True)
    if chain:
        n = int(chain / (.2 * s)); ring = [Vector((cos(i / 12 * 2 * pi) * .075 * s, 0, sin(i / 12 * 2 * pi) * .12 * s)) for i in range(12)]; l = tube(ring, .022 * s, brass(), True); l.location = (0, 99, 0)
        for i in range(n): copy(l, loc + Vector((0, 0, 1.4 * s + i * .2 * s)), (0, 0, pi / 2 * (i % 2)))


def flame(loc, s=1, power=14, col='#FF9A3A'):
    a = lathe('fl', [(.0, 0), (.1, .06), (.15, .2), (.12, .42), (.055, .66), (.012, .86), (0, .92)], mat('flame', '#FF7A0A', 1, emit=1.15, pure=True), 16, loc=loc, s=s); lathe('fl2', [(0, .04), (.07, .1), (.09, .22), (.05, .42), (0, .56)], mat('flame2', '#FFD04A', 1, emit=1.25, pure=True), 12, loc=loc + Vector((0, -.1 * s, 0)), s=s)
    a.rotation_euler = (0, rnd.uniform(-.06, .06), 0); light(loc + Vector((0, -.25 * s, .55 * s)), power * s, col, .12 * s); return a


def light(loc, power, col='#FFFFFF', size=.2):
    d = bpy.data.lights.new('p', 'POINT'); d.energy = power; d.color = rgb(col)[:3]; d.shadow_soft_size = size; return add(bpy.data.objects.new('p', d), loc)


def area(loc, to, power, col, sx, sy=None):
    d = bpy.data.lights.new('a', 'AREA'); d.energy = power; d.color = rgb(col)[:3]; d.shape = 'RECTANGLE'; d.size = sx; d.size_y = sy or sx; o = add(bpy.data.objects.new('a', d), loc); o.rotation_euler = (Vector(to) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); o.visible_camera = False; return o


def studio(cols, s=3.2, p=3):
    """bright cards behind the camera, seen only in reflections, so gold and mirrors have something to shine with"""
    for i, c in enumerate(cols):
        a = i / len(cols) * 2 * pi; o = add(mesh('card', [(-s, 0, -s * .6), (s, 0, -s * .6), (s, 0, s * .6), (-s, 0, s * .6)], [(0, 1, 2, 3)], mat('card' + c, c, 1, emit=p), False), (cos(a) * 11, -CAM + 2 + rnd.uniform(-4, 6), sin(a) * 11)); o.rotation_euler = (Vector((0, 4, 0)) - o.location).to_track_quat('Y', 'Z').to_euler()
        o.visible_camera = o.visible_diffuse = o.visible_shadow = o.visible_transmission = False


def diya(loc, s=1, power=14, lit=True):
    c = mat('clay', '#B4522A', .75, bump=.3, bscale=9)
    lathe('diya', [(.0, 0), (.3, 0), (.42, .06), (.62, .24), (.72, .4), (.7, .43), (.64, .4), (.45, .25), (0, .2)], c, loc=loc, s=s); lathe('oil', [(0, .33), (.56, .33)], mat('oil', '#F0B040', .08, coat=1), loc=loc, s=s)
    for i in range(22): a = i / 22 * 2 * pi; copy(M.setdefault('_dot', add(sphere(.035, mat('white', '#FFF6E0', .4), 8), (0, 99, 0))), loc + Vector((cos(a) * .55, sin(a) * .55, .16)) * s, s=s)
    if lit: flame(loc + Vector((0, -.42, .36)) * s, s * .8, power)


def kalash(loc, s, leafo, fl):
    lathe('kal', [(0, 0), (.42, 0), (.46, .08), (.34, .18), (.62, .4), (.92, .85), (.95, 1.2), (.78, 1.55), (.46, 1.78), (.4, 1.95), (.5, 2.08), (.62, 2.14), (.6, 2.2)], brass(), loc=loc, s=s)
    for z, r in ((.62, .8), (1.02, .965), (1.42, .88)): tube([loc + Vector((cos(i / 40 * 2 * pi) * r, sin(i / 40 * 2 * pi) * r, z)) * s for i in range(40)], .035 * s, gold(), True)
    for i in range(14): a = i / 14 * 2 * pi; copy(M.setdefault('_rub', add(sphere(.08, mat('ruby', '#A3142A', .12, coat=1), 10), (0, 99, 0))), loc + Vector((cos(a) * .95, sin(a) * .95, 1.22)) * s, s=s)
    for i in range(16): a = i / 16 * 2 * pi; copy(leafo, loc + Vector((cos(a) * .4, sin(a) * .4, 2.1)) * s, (.55 + (i % 2) * .5, 0, a - pi / 2), s * (1.35 + (i % 2) * .15))
    copy(sphere(.5, mat('coco', '#6B4223', .9, bump=.9, bscale=12), 24, (1, 1, 1.15)), loc + Vector((0, 0, 2.6)) * s, s=s)
    for i in range(12): a = i / 12 * 2 * pi; copy(fl, loc + Vector((cos(a) * .52, sin(a) * .52, 1.86)) * s, (pi / 2, 0, a + pi / 2), s * .42)


# ---------- words, picture, room
FONT = None


def words(t, py, size, face, edge=None, y=-.6, ext=.07, px=540, font=None):
    """raised letters: coloured enamel on the face, gold on the edges"""
    c = bpy.data.curves.new('t', 'FONT'); c.body = t; c.align_x = 'CENTER'; c.font = font or FONT['u']; c.size = size / 100 * k(y); c.extrude = ext; c.bevel_depth = .016 if size > 70 else .003; c.bevel_resolution = 3; c.space_character = 1 if size > 70 else 1.06
    o = add(bpy.data.objects.new('t', c), P(px, py, y), (pi / 2, 0, 0)); bpy.context.view_layer.update(); d = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o)
    d.materials.clear(); d.materials.append(face); d.materials.append(edge or gold()); d.polygons.foreach_set('material_index', [0 if p.normal.z > .97 else 1 for p in d.polygons]); return add(bpy.data.objects.new('t', d), P(px, py, y), (pi / 2, 0, 0))


def picture(path, px, py_base, h, y, glow=.55, crop=None):
    """a painted cut-out standing in the scene; its colours are kept as painted"""
    im = bpy.data.images.load(path); w = h * im.size[0] / im.size[1]; b = P(px, py_base, y); H, W = h / 100 * k(y), w / 100 * k(y)
    o = mesh('pic', [(-W / 2, 0, 0), (W / 2, 0, 0), (W / 2, 0, H), (-W / 2, 0, H)], [(0, 1, 2, 3)], smooth=False); u = o.data.uv_layers.new(); [setattr(u.data[i], 'uv', q) for i, q in enumerate([(0, 0), (1, 0), (1, 1), (0, 1)])]
    m = bpy.data.materials.new('pic'); m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links; s = n['Principled BSDF']; t = n.new('ShaderNodeTexImage'); t.image = im; l.new(t.outputs['Color'], s.inputs['Base Color']); l.new(t.outputs['Color'], s.inputs['Emission Color']); l.new(t.outputs['Alpha'], s.inputs['Alpha']); s.inputs['Emission Strength'].default_value = glow; s.inputs['Roughness'].default_value = .9
    o.data.materials.append(m); return add(o, b)


def sky(cols, y=40, strength=1, mid=.5):
    """a lit backdrop with a vertical gradient: cols = [(position 0 bottom to 1 top, hex)]"""
    b = P(540, 960, y); W, H = 14 * k(y), 22 * k(y); o = mesh('sky', [(-W, 0, -H), (W, 0, -H), (W, 0, H), (-W, 0, H)], [(0, 1, 2, 3)], smooth=False); m = bpy.data.materials.new('sky'); m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links
    e = n.new('ShaderNodeEmission'); e.inputs['Strength'].default_value = strength; r = n.new('ShaderNodeValToRGB'); c = n.new('ShaderNodeTexCoord'); s = n.new('ShaderNodeSeparateXYZ'); l.new(c.outputs['Window'], s.inputs[0]); l.new(s.outputs['Y'], r.inputs['Fac']); l.new(r.outputs['Color'], e.inputs['Color']); l.new(e.outputs[0], n['Material Output'].inputs['Surface'])
    q = r.color_ramp.elements
    while len(q) < len(cols): q.new(.5)
    for a, (p, h) in zip(q, cols): a.position = p; a.color = rgb(h)
    o.data.materials.append(m); return add(o, b)


def plane(z, m, y0=-10, y1=40, w=60): return add(mesh('floor', [(-w, y0, z), (w, y0, z), (w, y1, z), (-w, y1, z)], [(0, 1, 2, 3)], m, False))


def drape(px0, px1, py0, py1, y, m, folds=7, amp=.35, gather=0, side=1):
    """hanging cloth; gather > 0 pulls it toward one side halfway down, like a tied curtain"""
    n, r, v, f = 110, 60, [], []
    for j in range(r + 1):
        t = j / r; g = gather * math.exp(-((t - .58) / .2) ** 2) + gather * .35 * ss(.5, 1, t)
        for i in range(n + 1):
            s = i / n; q = s * (1 - g) if side > 0 else 1 - (1 - s) * (1 - g); p = P(px0 + (px1 - px0) * q, py0 + (py1 - py0) * t, y); a = amp * (.35 + .65 * t) * (1 - g * .45); p.y += sin(s * folds * 2 * pi + t * 1.3) * a + sin(s * folds * 4.3 * pi + t * 3) * a * .22; v.append(p)
    for j in range(r):
        for i in range(n): a = j * (n + 1) + i; f.append((a, a + 1, a + n + 2, a + n + 1))
    return add(mesh('drape', v, f, m))


def ss(a, b, x): x = min(1, max(0, (x - a) / (b - a))); return x * x * (3 - 2 * x)


def render(path, res=.6, samples=160, world='#FFFFFF', wstr=.4, exposure=0, look=None, clear=False):
    S = bpy.context.scene; S.render.engine = 'CYCLES'; p = bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type = 'OPTIX'; p.get_devices()
    for d in p.devices: d.use = d.type == 'OPTIX'
    S.cycles.device = 'GPU'; S.cycles.samples = samples; S.cycles.use_denoising = True; S.cycles.denoiser = 'OPENIMAGEDENOISE'; S.cycles.max_bounces = 8; S.cycles.transmission_bounces = 8; S.cycles.sample_clamp_indirect = 6; S.cycles.caustics_reflective = S.cycles.caustics_refractive = False
    S.render.resolution_x, S.render.resolution_y = int(1080 * res), int(1920 * res); S.render.film_transparent = clear; S.view_settings.view_transform = 'Khronos PBR Neutral'; S.view_settings.exposure = exposure
    w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = rgb(world); w.node_tree.nodes['Background'].inputs[1].default_value = wstr
    c = bpy.data.cameras.new('c'); c.sensor_fit = 'HORIZONTAL'; c.angle = 2 * math.atan(5.4 / CAM); o = add(bpy.data.objects.new('c', c), (0, -CAM, 0), (pi / 2, 0, 0)); S.camera = o
    S.render.image_settings.file_format = 'PNG'; S.render.filepath = os.path.abspath(path); bpy.ops.render.render(write_still=True)


def fonts(d):
    global FONT; FONT = {a: bpy.data.fonts.load(os.path.join(d, f)) for a, f in (('u', 'u.ttf'), ('j', 'j.ttf'))}
