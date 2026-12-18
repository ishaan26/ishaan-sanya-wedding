# K=2 python hold.py <out> cloth            : simulates the sleeves and the dupatta for the whole move, once
# K=2 python hold.py <out> passes 0,40.5,95 : flat data pictures of those frames (halves allowed; files are numbered at 60 a second), for ink2.py. 162 frames at 30 a second: 122 of movement, then the cloth comes to rest
import os, sys
ARG = sys.argv[3] if len(sys.argv) > 3 else '95'; sys.argv = sys.argv[:3] + ['8']
from hands import *
import hands as HN, handskin as HS
from math import sqrt
from mathutils.bvhtree import BVHTree
N, TOT, PRE, k = 122, 162, 70, float(os.environ.get('K', 2)); SZ = (1680, 860)
n_ = lambda v: np.asarray(v, float) / np.linalg.norm(v)
mix = lambda a, b, q: np.asarray(a, float) + (np.asarray(b, float) - np.asarray(a, float)) * q if np.ndim(a) else a + (b - a) * q
HIS, HER, HENNA = '#D39C76', '#F5D3BA', '#A0452A'


# ---------- the move. t runs 0 to 1
OP, CL = eval(os.environ.get('THUMB', '(((0, -14, -4), (0, 0, 4)), ((-12, 0, 46), (0, 4, 16)))')) # his thumb: open, and closed over her hand
LT = float(os.environ.get('LT', 18)); UP = eval(os.environ.get('LIFT', '((0, -45, 20), (0, 0, 4))')) # halfway, the thumb is lifted clear of the palm, then comes down on her fingers
arc = lambda a, b, c, q: np.asarray(a, float) * (1 - q) ** 2 + 2 * q * (1 - q) * np.asarray(b, float) + np.asarray(c, float) * q * q
def move(t):
    """He offers an open palm and lifts it a little as she nears. Her wrist leads and the fingers trail, then reach; the fingertips touch first, the hand slides in and drapes.
    His fingers close one after another, his thumb last, with one soft squeeze, and both hands sink and come to rest"""
    e = lambda a, b, t=t: EZ(t, a, b); bump = lambda a, b, c: e(a, b) * (1 - e(b, c)); fh, fs = (lambda t: 1 - EZ(t, -.24, .44)), (lambda t: 1 - EZ(t, -.10, .60)); far_h, far_s = fh(t) * 1.15, fs(t)
    vh, vs = [(g(t - .035) - g(t + .035)) / .07 / 2.75 for g in (fh, fs)] # how fast each arm is travelling, 0 to 1: what hangs from it trails by this much
    near, lie = e(.50, .80), e(.56, .86); reach = bump(.34, .56, .78); sink = -.24 * bump(.62, .84, 1.12) - .04 * e(.8, 1); offer = .22 * bump(.20, .50, .74); squeeze = bump(.80, .91, 1.0)
    f = [e(.64 + d, .88 + d * .8) for d in (.09, .06, .03, .0)]; op = [e(.06 + d, .46 + d) for d in (.09, .06, .03, .0)]; th1, th2 = e(.60, .95), e(.64, .99); live = lambda k: sin(t * 8 + k) * 1.6 * (1 - near)
    his = curls(*[mix(mix(c0, c1, op[i]), c2, f[i]) + squeeze * 1.5 + 5 * vh + live(i * .6) for i, (c0, c1, c2) in enumerate(((7, 5, 4), (9, 5, 5), (11, 7, 5), (14, 9, 5)))], mix(3, -8, e(.5, .82)), arc(mix((-4, -6, 0), OP[0], op[0]), UP[0], np.array(CL[0]) + (0, 0, squeeze * 2), th1), arc(mix((0, 0, 9), OP[1], op[1]), UP[1], CL[1], th2))
    g = [e(.20 + d, .56 + d) for d in (.0, .03, .06, .09)]; dr = [e(.56 + d, .86 + d) for d in (.0, .025, .05, .075)]
    hers = curls(*[mix(mix(c0, c1, g[i]), c2, dr[i]) - 6 * vs * (1 - g[i] * .4) - live(i * .7) * .8 for i, (c0, c1, c2) in enumerate(((20, 5, 10), (27, 8, 11), (33, 14, 13), (38, 20, 16)))], mix(1.5, 1, lie), (mix(-16, -42, e(.48, .80)), 0, mix(6, -10, e(.48, .80)) - LT * bump(.46, .61, .76)), (mix(-16, -8, lie), 0, mix(14, 0, lie)))
    Rh = frame((1, .08, .04 + .16 * far_h - .12 * (op[0] - e(.52, .84)) - .10 * vh), (-.1 - .10 * far_h, -.42 - .12 * far_h - .05 * squeeze, 1)); z = .20 * lie + .34 * vs - .26 * reach * (1 - lie) - .10 * far_s
    Rs = frame((-1, -.12 * e(.4, .8) + .06 * far_s, z), (.2 * lie + max(0, -z) * .8 + .12 * far_s, .34 - .12 * far_s, -1))
    dh, ds = n_((-1, -.16 + .06 * far_h, -.44 - .12 * far_h)), n_((1, .10, .50 + .12 * far_s + .10 * (1 - lie) + .05 * squeeze)) # the forearms: his rises from below, hers comes down, so both wrists bend
    ph = np.array([-1.75, .12, -.5 + sink + offer]) + dh * 9.5 * far_h; ps = np.array([2.0 + 1.55 * (1 - near), .25 - .25 * (1 - near), 1.10 + 1.05 * (1 - e(.50, .84)) + sink * .95 + .55 * sin(pi * min(1, far_s))]) + ds * 10 * far_s
    out = dict(his=his, hers=hers, Rh=Rh, Rs=Rs, ph=ph, ps=ps, dh=dh, ds=ds); 'END' in os.environ and out.update(eval(os.environ['END'])); return out


C0 = np.array([.034, -.012, 0]); put_ = lambda q, R, at, slim: (np.asarray(q) - C0) * [1, slim, 1] * K @ R.T + np.array(at)
def wrist(m, w): return put_(np.array([[.036, -.008, HS.ZK + (.050 - HS.ZK) * HS.PALM]]), m['Rh' if w == 'h' else 'Rs'], m['ph' if w == 'h' else 'ps'], 1 if w == 'h' else .88)[0]
def armf(m, w): # forearm frame: z runs from the wrist toward the elbow, y stays close to up
    z = n_(m['dh' if w == 'h' else 'ds']); x = n_(np.cross((0, -.35, 1), z)); return np.stack([x, np.cross(z, x), z], 1), wrist(m, w)


def limb(m, w, seg=56, n=60):
    """wrist and forearm as one sweep: it leaves the palm in the hand's own direction and eases round into the forearm, so the outline never steps"""
    R, at, sl = (m['Rh'], m['ph'], 1) if w == 'h' else (m['Rs'], m['ps'], .88); A, p = armf(m, w); g = 1 if w == 'h' else .9; c = lambda z: put_(np.array([[.0385, -.0103, HS.ZK + (z - HS.ZK) * HS.PALM]]), R, at, sl)[0]; P0, T0 = c(.030), n_(c(.06) - c(.03)); P1, T1 = p + A[:, 2] * 3.0, A[:, 2]; L = np.linalg.norm(P1 - P0); wh, th = R[:, 1], R[:, 0]; wa, ta = A[:, 0] * np.sign(A[:, 0] @ wh), A[:, 1] * np.sign(A[:, 1] @ th); V_ = []
    for i in range(n):
        s = i / (n - 1) * 2.2; q = min(1, s); h = (2 * q ** 3 - 3 * q * q + 1, q ** 3 - 2 * q * q + q, -2 * q ** 3 + 3 * q * q, q ** 3 - q * q); C = h[0] * P0 + h[1] * L * T0 + h[2] * P1 + h[3] * L * T1 + max(0, s - 1) * L * T1; k_ = q * q * (3 - 2 * q); a, b = n_(wh + (wa - wh) * k_), n_(th + (ta - th) * k_)
        rw = np.interp(s, [0, .10, .22, .42, 1, 2.2], [.60 * sl, .74 * sl, .765 * sl, .755 * (sl + (g - sl) * .5), .93 * g, 1.12 * g]); rt = np.interp(s, [0, .10, .22, .42, 1, 2.2], [.40, .52, .555, .57 * g, .74 * g, .9 * g]); V_ += [C + a * rw * cos(t) + b * rt * sin(t) for t in [j / seg * 2 * pi for j in range(seg)]]
    return np.array(V_), tubev([(0, 1), (1, 1)], 0, 1, n, seg)[1]


# ---------- cloth
def tubev(rad, z0, z1, n, seg, sq=.86, sag=0): 
    v = [((r := float(np.interp(z, *zip(*rad)))) * cos(a), r * sq * sin(a) - sag * (r - .9), z) for z in np.linspace(z0, z1, n) for a in [i / seg * 2 * pi for i in range(seg)]]; return np.array(v), [(j * seg + i, j * seg + (i + 1) % seg, (j + 1) * seg + (i + 1) % seg, (j + 1) * seg + i) for j in range(n - 1) for i in range(seg)]
ARM = [(0, .66), (.5, .74), (2, .88), (6, 1.12), (12, 1.3)]
SL = dict(h=([(-.15, 1.14), (.8, 1.24), (4, 1.62), (12, 1.95)], -.15, 12.2, 84, 96), s=([(2.75, 1.16), (3.5, 1.24), (6, 1.5), (12, 1.8)], 2.75, 12.2, 70, 96))
DU = (46, 150) # dupatta: points across its width, along its length
def dupv():
    W, L = DU; v = []
    for j in range(L):
        s = (j / (L - 1) - .42) * 18; R = 1.98
        for i in range(W):
            w = i / (W - 1); pl = .17 * sin(w * 2 * pi * 4 + .4 * sin(s)); z = 4.15 + (3.1 + min(1.3, .22 * max(0, abs(s) - 2))) * w + .10 * sin(s * 1.3 + w * 5); r = R + pl + .12
            a = s / R; v.append((r * sin(a), r * cos(a) * .95, z) if abs(a) < pi / 2 else ((r if s > 0 else -r) * 1.0, -(abs(s) - R * pi / 2) * 1.0, z))
    return np.array(v), [(j * W + i, j * W + i + 1, (j + 1) * W + i + 1, (j + 1) * W + i) for j in range(L - 1) for i in range(W - 1)]


def cloth():
    S = bpy.context.scene; begin(); S = bpy.context.scene; S.render.fps = 30; S.frame_start, S.frame_end = 1, PRE + TOT; S.gravity = (0, 0, -26); frames_ = [move(min(1, max(0, (f - PRE - 1) / (N - 1)))) for f in range(1, PRE + TOT + 1)]; objs = {}
    for w in 'hs':
        e = bpy.data.objects.new('arm' + w, None); S.collection.objects.link(e); e.rotation_mode = 'QUATERNION'; last = None
        for i, m in enumerate(frames_):
            R, p = armf(m, w); q = Matrix(R.tolist()).to_quaternion(); last and last.dot(q) < 0 and q.negate(); last = q; e.location = p; e.rotation_quaternion = q; e.keyframe_insert('location', frame=i + 1); e.keyframe_insert('rotation_quaternion', frame=i + 1)
        v, f = tubev(ARM, -.2, 12.5, 40, 40); c = mesh('col' + w, v, f); add(c); c.parent = e; c.modifiers.new('c', 'COLLISION'); c.collision.thickness_outer = .05; c.collision.cloth_friction = 12
        rad, z0, z1, n, seg = SL[w]; v, f = tubev(rad, z0, z1, n, seg, .9, .25); parts = [('sl' + w, v, f, seg, n)]
        if w == 's': v2, f2 = dupv(); parts.append(('dup', v2, f2, *DU)); v3, f3 = tubev([(a, b + .34) for a, b in SL['s'][0]], 2.6, 12.4, 40, 40, .9); c2 = mesh('cold', v3, f3); add(c2); c2.parent = e
        for nm, v, f, a, b in parts:
            o = mesh(nm, v, f); add(o); o.parent = e; g = o.vertex_groups.new(name='pin')
            if nm == 'dup':
                for j in range(b):
                    d = abs(j / (b - 1) - .42) * 18; d < .75 and g.add([j * a + i for i in range(a)], 1 if d < .45 else .6, 'REPLACE')
            else:
                g.add(list(range((b - 5) * a, b * a)), 1, 'REPLACE'); g.add([i for i in range(2 * a) if v[i][1] > .55 * v[:2 * a, 1].max()], .85, 'REPLACE')
            c = o.modifiers.new('cl', 'CLOTH'); s = c.settings; s.quality = 9; s.mass = .25; s.tension_stiffness = s.compression_stiffness = 22; s.shear_stiffness = 8; s.bending_stiffness = .18 if nm != 'dup' else 1.6; nm == 'dup' and setattr(s, 'shear_stiffness', 30); s.bending_damping = 1.5; s.air_damping = 2.2 if nm != 'dup' else 3.5; s.vertex_group_mass = 'pin'; s.shrink_min = s.shrink_max = {'slh': -.2, 'sls': -.05, 'dup': -.02}[nm]; c.collision_settings.distance_min = .06; c.collision_settings.collision_quality = 3; c.collision_settings.use_self_collision = nm == 'dup'; c.collision_settings.self_distance_min = .04; c.point_cache.frame_end = PRE + TOT; objs[nm] = o
    out_ = {q: [] for q in objs}
    for f in range(1, PRE + TOT + 1):
        S.frame_set(f)
        if f > PRE:
            dg = bpy.context.evaluated_depsgraph_get()
            for q, o in objs.items(): x = o.evaluated_get(dg); d = x.data; a = np.empty(len(d.vertices) * 3, np.float32); d.vertices.foreach_get('co', a); a = a.reshape(-1, 3); W = np.array(x.matrix_world); out_[q].append(a @ W[:3, :3].T + W[:3, 3])
    w_ = [i if i < N + 2 else N + 2 + 27 * (1 - (1 - (i - N - 2) / (TOT - N - 3)) ** 2.2) for i in range(TOT)]; rest = lambda v: np.array([v[int(a)] * (1 - a % 1) + v[min(TOT - 1, int(a) + 1)] * (a % 1) for a in w_], np.float32); np.savez(f'{OUT}/cloth.npz', **{q: rest(v) for q, v in out_.items()}); print({q: np.ptp(np.array(v[-1]), 0).round(2) for q, v in out_.items()})


def fabric(): # painted cloth: woven flowers, and a worked gold border
    def flower(d, x, y, r, c, st_=None):
        for i in range(8): a = i / 8 * 2 * pi; d.ellipse([x + cos(a) * r * .62 - r * .3, y + sin(a) * r * .62 - r * .3, x + cos(a) * r * .62 + r * .3, y + sin(a) * r * .62 + r * .3], fill=c)
        d.ellipse([x - r * .26, y - r * .26, x + r * .26, y + r * .26], fill=st_ or c)
    def border(d, n, y0, s, g, deep, flip=1):
        Y = lambda q: y0 + flip * q * s; bar = lambda a, b, c: d.rectangle([0, *sorted((Y(a), Y(b)))], fill=c) if 0 else d.rectangle([0, min(Y(a), Y(b)), n, max(Y(a), Y(b))], fill=c)
        bar(0, 12, g); bar(17, 20, g); bar(24, 66, deep); bar(70, 73, g); bar(78, 84, g); m = max(6, round(n / (46 * s)))
        for i in range(m): x = (i + .5) / m * n; flower(d, x, Y(45), 15 * s, g, deep)
        for i in range(m * 2): x = (i + .5) / (m * 2) * n; r = 7 * s; d.polygon([(x - r, Y(86)), (x, Y(104)), (x + r, Y(86))], fill=g)
    def cloth_(name, w, h, base, g, deep, stepx, stepy, r, b):
        im = Image.new('RGB', (w, h), base); d = ImageDraw.Draw(im)
        for j in range(int(h / stepy) + 1):
            for i in range(-1, int(w / stepx) + 2): flower(d, (i + j % 2 * .5) * stepx, (j + .5) * stepy, r, g)
        b(d); im.save(f'{OUT}/{name}.png')
    cloth_('f_h', 2000, 2400, '#FFF9EC', '#C99A4E', '#EAD3A4', 250, 170, 25, lambda d: (d.rectangle([0, 0, 2000, 300], fill='#FFF9EC'), border(d, 2000, 0, 2.1, '#C99A4E', '#F3E2BC')))
    cloth_('f_s', 2000, 2000, '#D99A94', '#E8C583', '#B9545C', 200, 150, 20, lambda d: (d.rectangle([0, 0, 2000, 290], fill='#D99A94'), border(d, 2000, 0, 2.0, '#DDB266', '#A9424E')))
    def edges(d):
        border(d, 1100, 0, 2.2, '#D3A455', '#C4626A'); border(d, 1100, 4800, 2.2, '#D3A455', '#C4626A', -1)
        for x in (0, 1100): d.rectangle([x - 34, 0, x + 34, 4800], fill='#D3A455'); d.rectangle([x - 52, 0, x - 43, 4800], fill='#D3A455'); d.rectangle([x + 43, 0, x + 52, 4800], fill='#D3A455')
    cloth_('f_d', 1100, 4800, '#FBE9DF', '#D9B06A', '#C4626A', 220, 190, 22, edges)


def tmat(name, img):
    m = mat(name, '#FFFFFF', .8); n, l = m.node_tree.nodes, m.node_tree.links; t = n.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(os.path.abspath(img)); l.new(t.outputs[0], n['Principled BSDF'].inputs['Base Color']); return m


# ---------- hands
def paintmat(name, out):
    m = mat(name, '#FFFFFF', .5); n, l = m.node_tree.nodes, m.node_tree.links; a = n.new('ShaderNodeVertexColor'); a.layer_name = 'dorsal'; q = n.new('ShaderNodeMix'); q.data_type = 'RGBA'; l.new(a.outputs[0], q.inputs[0])
    for i, w in ((6, 'p'), (7, 'b')): t = n.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(os.path.abspath(f'{out}_{w}.png')); l.new(t.outputs[0], q.inputs[i])
    l.new(q.outputs[2], n['Principled BSDF'].inputs['Base Color']); return m


def band(H, pt, T, w, gem): # a ring on the ring finger: plain for him, one stone for her
    A, B = H['J']['ring-finger-phalanx-proximal'], H['J']['ring-finger-phalanx-intermediate']; ax = n_(B - A); up = n_(np.array([1, 0, 0]) - ax * ax[0]); sd = np.cross(ax, up); c = A + (B - A) * .60; V = H['V']; i = H['N'].index('ring-finger-phalanx-proximal'); q = V[(H['W'][:, i] > .55)] - c; q = q[abs(q @ ax) < .006]; y, x = q @ sd, q @ up; cy, cx, ry, rx = (y.max() + y.min()) / 2, (x.max() + x.min()) / 2, np.ptp(y) / 2, np.ptp(x) / 2; M_ = T['ring-finger-phalanx-proximal']; go = lambda p: Vector(pt((np.append(p, 1) @ M_.T)[:3][None])[0]); gd = mat('rg', '#D9A84E', .3)
    at_ = lambda a, k=1.0, z=0: c + sd * (cy + cos(a) * ry * k) + up * (cx + sin(a) * rx * k) + ax * z
    for z in ((-.0007, .0007) if not gem else (0,)): tube([go(at_(i / 64 * 2 * pi, 1.06, z)) for i in range(64)], .034 if gem else .038, gd, True)
    if not gem: return
    o = at_(pi / 2, 1.06); R0 = .0030; rim = lambda r, h, k, off=0: [go(o + up * h + (sd * cos(a) + ax * sin(a)) * r) for a in [(j + off) / k * 2 * pi for j in range(k)]]; v = rim(R0, .0016, 8) + rim(R0 * .58, .0026, 8, .5) + [go(o + up * .0027), go(o - up * .0004)]; f = [(j, (j + 1) % 8, 8 + j) for j in range(8)] + [(8 + j, (j + 1) % 8, 8 + (j + 1) % 8) for j in range(8)] + [(8 + j, 8 + (j + 1) % 8, 16) for j in range(8)] + [((j + 1) % 8, j, 17) for j in range(8)]
    g = mesh('gem', [tuple(q) for q in v], f, mat('gem', '#EAF4FA', .1)); add(g, (0, 0, 0)); [setattr(p, 'use_smooth', False) for p in g.data.polygons]; tube(rim(R0 * 1.08, .0013, 24), .02, gd, True)


def nailpatch(H, f, parts, long, bvh):
    p1, p2 = H['J'][f'{f}-{parts[-2]}'], H['J'][f'{f}-{parts[-1]}']; ax = n_(p2 - p1); up = np.array([1, 0, 0]) if f != 'thumb' else np.array([.62, .55, .2]); up = n_(up - ax * up.dot(ax)); sd = np.cross(ax, up); V = H['V']; near = V[np.linalg.norm(V - p2, axis=1) < .02]; near = near[np.linalg.norm((near - p2) - np.outer((near - p2) @ ax, ax), axis=1) < .011]; end = ((near - p2) @ ax).max()
    z = (1.2 if long else 1.12) if f == 'thumb' else .8 if f == 'pinky' else 1; a, b, hw = end - .0122 * z, end + (.0022 if long else -.0012), .0046 * z * (1 if long else 1.08); n, w = 22, 11; v = []
    for i in range(n):
        s = i / (n - 1); q = min(1, s / (.22 if long else .42)); c = sqrt(max(0, 1 - (1 - q) ** 2)); q = max(0, (s - .5) / .5); tp = sqrt(max(0, 1 - q ** (2.0 if long else 2.3))); row = []
        for j in range(w):
            t = (j / (w - 1) * 2 - 1) * hw * max(.04, c * tp); o = p2 + ax * (a + (b - a) * s) + sd * t; h = bvh.ray_cast(Vector(o + up * .02), Vector(-up)); row.append((o, h[0] and float((np.array(h[0]) - p2) @ up), t))
        v.append(row)
    H_ = np.array([[np.nan if r[1] is None else r[1] for r in q] for q in v]); arch = lambda t: -.16 * (t / hw) ** 2 * hw
    top = H_[:, w // 2].copy(); ok = np.where(~np.isnan(top) & (np.linspace(a, b, n) < end - .0022))[0]; cf = np.polyfit(ok, top[ok], 2); fit = np.polyval(cf, np.arange(n)); fit = np.maximum(fit, fit[ok[-1]] - .0006 - .00025 * np.maximum(0, np.arange(n) - ok[-1]))
    pts = [r[0] + up * (max(fit[i] + arch(r[2]), -9 if np.isnan(H_[i][j]) or i > ok[-1] else H_[i][j]) + .00045) for i, q in enumerate(v) for j, r in enumerate(q)]
    return np.array(pts), [(i * w + j, i * w + j + 1, (i + 1) * w + j + 1, (i + 1) * w + j) for i in range(n - 1) for j in range(w - 1)]


def hand2(H, P_, R, at, m, nail, slim, long):
    v, j, T = pose(H, P_); pt = lambda q: put_(q, R, at, slim); o = add(mesh('hand', pt(v), H['F'], m), (0, 0, 0)); d = o.data; rest = H['V']; uv = d.uv_layers.new(name='u'); co = np.stack(UV(H['V0']), -1); lp = np.empty(len(d.loops), int); d.loops.foreach_get('vertex_index', lp); uv.data.foreach_set('uv', co[lp].ravel())
    tmp = mesh('t', rest, H['F']); tmp.data.update(); nr = np.array([x.normal for x in tmp.data.vertices]); a = d.color_attributes.new('dorsal', 'FLOAT_COLOR', 'POINT'); s = np.clip((nr[:, 0] + .05) / .4, 0, 1); a.data.foreach_set('color', np.c_[s, s, s, s * 0 + 1].ravel()); u = o.modifiers.new('s', 'SUBSURF'); u.levels = u.render_levels = 3
    if 'bvh' not in H: t2 = add(tmp); u = t2.modifiers.new('s', 'SUBSURF'); u.levels = 2; bpy.context.view_layer.update(); H['bvh'] = BVHTree.FromObject(t2, bpy.context.evaluated_depsgraph_get())
    tmp.name in bpy.context.scene.collection.objects and bpy.context.scene.collection.objects.unlink(tmp)
    for f, parts in F.items(): q, fc = nailpatch(H, f, parts, long, H['bvh']); M_ = T[f'{f}-{parts[-2]}']; add(mesh('nail', pt((np.c_[q, np.ones(len(q))] @ M_.T)[:, :3]), fc, nail), (0, 0, 0))
    band(H, pt, T, 'x', long)


def build(i):
    m = move(min(1, i / (N - 1))); H = load(); H1, H2 = HS.finer(H, F, dict(thumb=1.02, index=1.04, middle=1.04, ring=1.04, pinky=1.06), 1, 1.02, 1.06), HS.finer(H, F, dict(thumb=.90, index=.96, middle=.96, ring=.96, pinky=.97), .88, 1.08, 1.03); on('x'); [os.path.exists(f'{OUT}/{w}_b.png') or HS.paint(H['J'], w, f'{OUT}/{w}') for w in ('his', 'her')]; sh, ss_ = paintmat('hs', f'{OUT}/his'), paintmat('ss', f'{OUT}/her')
    hand2(H1, m['his'], m['Rh'], m['ph'], sh, mat('hn', '#F3D2BA', .4), 1, False); hand2(H2, m['hers'], m['Rs'], m['ps'], ss_, mat('sn', '#C9606A', .4), .88, True)
    for w, mt in (('h', skin('ha', '#DDA67F', .5)), ('s', skin('sa', HER, .5))): add(mesh('arm', *limb(m, w), mt), (0, 0, 0)) # wrist and forearm
    R, p = armf(m, 's'); rd, gd, iv = mat('choo', '#AE3346', .3), mat('gl', '#D0A050', .3), mat('iv', '#FFF6E6', .3); z = -.05; jr = np.random.default_rng(5); lag = np.clip((move(min(1, i / (N - 1) + .02))['ps'] - m['ps'])[0] * .3, -.25, .05) # bangles slip a little as she moves
    for j, (kind, r) in enumerate([('g', .105), ('r', .075), ('r', .075), ('i', .07), ('r', .075), ('r', .075), ('i', .07), ('r', .075), ('r', .075), ('g', .105)]):
        z += r * 1.02; w = .80 + .014 * j; tl, ph_ = jr.uniform(.02, .07), jr.uniform(0, 6); c = [(w * cos(a), w * .88 * sin(a) - .05, z + .14 + lag * .4 + tl * cos(a + ph_)) for a in [q / 80 * 2 * pi for q in range(80)]]; tube([Vector(R @ np.array(q) + p) for q in c], r, gd if kind == 'g' else rd if kind == 'r' else iv, True); z += r * 1.02
        if kind == 'g': st_ = sphere(.052, mat('pearl', '#FFFDF5', .3), 12); [add(st_.copy(), Vector(R @ np.array(((w + r * .9) * cos(a), (w + r * .9) * .88 * sin(a) - .05, z - r + .14 + lag * .4 + tl * cos(a + ph_))) + p)) for a in [q / 26 * 2 * pi for q in range(26)]]
    if 'END' in os.environ: return
    D = np.load(f'{OUT}/cloth.npz'); os.path.exists(f'{OUT}/f_d.png') or fabric()
    for nm, tex, a, b in (('slh', 'f_h', 96, 84), ('sls', 'f_s', 96, 70), ('dup', 'f_d', *DU)):
        fc = tubev([(0, 1), (1, 1)], 0, 1, b, a)[1] if nm != 'dup' else dupv()[1]; vv = (D[nm][int(i)] * (1 - i % 1) + D[nm][min(TOT - 1, int(i) + 1)] * (i % 1)).astype(float)
        if nm == 'sls': q = (vv - p) @ R; q[:, :2] *= 1 - .17 * np.clip((2.75 + 9.45 * (np.arange(len(q)) // a) / (b - 1) - 4.2) / .9, 0, 1)[:, None]; vv = q @ R.T + p # tucked in under the dupatta
        o = mesh(nm, vv, fc, tmat('t' + nm, f'{OUT}/{tex}.png')); add(o, (0, 0, 0)); d = o.data; uv = d.uv_layers.new(name='u'); lp = np.empty(len(d.loops), int); d.loops.foreach_get('vertex_index', lp); c = lp % a; r = lp // a; u_ = c / (a if nm != 'dup' else a - 1)
        if nm != 'dup': q = u_.reshape(-1, 4); q[(q.max(1) - q.min(1)) > .5] = np.where(q[(q.max(1) - q.min(1)) > .5] < .5, 1.0, q[(q.max(1) - q.min(1)) > .5]); u_ = q.ravel()
        uv.data.foreach_set('uv', np.stack([u_, 1 - r / (b - 1)], 1).astype(np.float32).ravel()); q = o.modifiers.new('m', 'SMOOTH'); q.factor = .5; q.iterations = 9 if nm == 'dup' else 4; s = o.modifiers.new('s', 'SUBSURF'); s.levels = s.render_levels = 2


def eye():
    area((-9, -13, 12), (0, 0, 0), 2500, '#FFFFFF', 3); setup(SM, '#FFFFFF', .42); S = bpy.context.scene; w, h = SZ; c = bpy.data.cameras.new('cam'); c.sensor_fit = 'VERTICAL'; c.lens = 74; c.sensor_height = 36 * h / 1000; o = bpy.data.objects.new('cam', c); S.collection.objects.link(o); o.location = (0, -22, 12.5); o.rotation_euler = (Vector((0, 0, -.35)) - o.location).to_track_quat('-Z', 'Y').to_euler(); S.camera = o; S.render.resolution_x, S.render.resolution_y = round(w * k), round(h * k)


def passes():
    from hands2d import swap
    for i in [float(x) for x in ARG.split(',')]:
        begin(); rnd.seed(3); build(i); eye(); S = bpy.context.scene; S.view_settings.look = 'None'; S.view_settings.view_transform = 'Raw'; S.render.film_transparent = True; S.render.image_settings.file_format = 'OPEN_EXR'; S.render.image_settings.color_depth = '32'; data = {}
        for kind in ('col', 'nor', 'dep', 'part', 'lit'):
            swap(kind); lit = kind == 'lit'; S.cycles.samples = 32 if lit else 12 if kind == 'col' else 1; S.cycles.use_denoising = lit; S.cycles.filter_width = 1.0 if lit or kind == 'col' else .01; p = f'{OUT}/_{i}{kind}.exr'; S.render.filepath = os.path.abspath(p); bpy.ops.render.render(write_still=True); im = bpy.data.images.load(os.path.abspath(p)); im.colorspace_settings.name = 'Non-Color'; a = np.empty(len(im.pixels), np.float32); im.pixels.foreach_get(a); a = a.reshape(im.size[1], im.size[0], 4)[::-1]; data[kind] = a[..., :3] if kind in ('col', 'nor', 'lit') else a[..., 0]
            if kind == 'col': data['col'] = data['col'] / np.maximum(a[..., 3:], .05)
            if kind == 'nor': data['al'] = a[..., 3]
            bpy.data.images.remove(im); os.remove(p)
        np.savez(f'{OUT}/d{round(i * 2):03d}.npz', **{q: v.astype(np.float32 if q in ('dep', 'part') else np.float16) for q, v in data.items()})


if __name__ == '__main__': globals()[sys.argv[2]]()
