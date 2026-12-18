# python hands.py <out> <what> [samples] : two hands meeting, for the home page. what: test, frames (the loader), still
# The bare hand is the "generic-hand" model of @webxr-input-profiles/assets (MIT, hand_model/LICENSE.md). Pose, skin, mehndi, bangles and cuffs are made here.
from series import *
import numpy as np
from mathutils import Quaternion, Matrix
from PIL import Image, ImageDraw
K = 30 # 1 metre of hand becomes 30 units
F = {'thumb': ['metacarpal', 'phalanx-proximal', 'phalanx-distal', 'tip'], **{f'{f}-finger': ['metacarpal', 'phalanx-proximal', 'phalanx-intermediate', 'phalanx-distal', 'tip'] for f in ('index', 'middle', 'ring', 'pinky')}}


def load():
    before = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=os.path.join(os.path.dirname(os.path.abspath(__file__)), 'hand_model/right.glb')); new = [o for o in bpy.data.objects if o not in before]
    arm = next(o for o in new if o.type == 'ARMATURE'); me = next(o for o in new if o.type == 'MESH' and 'hand' in o.name); J = {b.name: np.array(arm.matrix_world @ b.head_local) for b in arm.data.bones}; names = [g.name for g in me.vertex_groups]
    V0 = np.array([me.matrix_world @ v.co for v in me.data.vertices]); W = np.zeros((len(V0), len(names)))
    for i, v in enumerate(me.data.vertices):
        for g in v.groups: W[i, g.group] = g.weight
    faces = [tuple(p.vertices) for p in me.data.polygons]
    # the file splits vertices along texture seams: weld them so the skin is one smooth surface
    key, idx, keep = {}, [], []
    for i, v in enumerate(V0):
        q = tuple(np.round(v, 5)); idx.append(key.setdefault(q, len(key))); len(keep) < len(key) and keep.append(i)
    faces = [f for f in (tuple(dict.fromkeys(idx[a] for a in f)) for f in faces) if len(f) > 2]; W = W[keep]; W /= W.sum(1, keepdims=True)
    for o in new: bpy.data.objects.remove(o)
    return dict(V=V0[keep], W=W, F=faces, J=J, N=names)


def pose(H, P_):
    """P_: joint name -> rotation vector in degrees, applied about that joint, carried down the finger. Returns moved vertices and joints."""
    T = {'wrist': np.eye(4)}; J = H['J']
    for f, parts in F.items():
        m = np.eye(4)
        for p in parts:
            n = f'{f}-{p}'; r = np.radians(np.array(P_.get(n, (0, 0, 0)), float)); a = np.linalg.norm(r); R = np.eye(4)
            if a > 1e-6: R[:3, :3] = np.array(Quaternion(r / a, a).to_matrix()); R[:3, 3] = J[n] - R[:3, :3] @ J[n]
            m = m @ R; T[n] = m
    h = np.c_[H['V'], np.ones(len(H['V']))]; out = sum(H['W'][:, i:i + 1] * (h @ T.get(n, np.eye(4)).T)[:, :3] for i, n in enumerate(H['N'])); return out, {n: (T.get(n, np.eye(4)) @ np.append(J[n], 1))[:3] for n in J}, T


def curls(i=0, m=0, r=0, p=0, spread=0, thumb=(0, 0, 0), tip=(0, 0, 0), base=.5, end=.8):
    """how far each finger bends toward the palm, in degrees at the knuckle"""
    q = {}
    for k_, (f, c) in enumerate((('index', i), ('middle', m), ('ring', r), ('pinky', p))):
        q[f'{f}-finger-phalanx-proximal'] = ((k_ - 1.5) * -spread, c * base * 2, 0); q[f'{f}-finger-phalanx-intermediate'] = (0, c * 1.1, 0); q[f'{f}-finger-phalanx-distal'] = (0, c * end, 0)
    q['thumb-metacarpal'] = thumb; q['thumb-phalanx-proximal'] = tuple(x * .5 for x in tip); q['thumb-phalanx-distal'] = tip; return q


def frame(f, n): f, n = Vector(f).normalized(), Vector(n).normalized(); n = (n - f * n.dot(f)).normalized(); t = f.cross(n); return np.array([list(-n), list(t), list(-f)]).T # rest: fingers -z, palm -x, thumb +y


# ---------- mehndi: drawn flat over the back of the hand as it lies in the model file, so it follows the fingers when they bend
UV = lambda v: ((v[..., 2] + .135) / .25, (v[..., 1] + .125) / .25) # along the hand, across it
def mehndi(H, path, n=2048):
    J = H['J']; im = Image.new('L', (n, n), 0); d = ImageDraw.Draw(im); at = lambda z, y: ((z + .135) / .25 * n, (1 - (y + .125) / .25) * n); px = n / .25
    def ringf(c, r, k_, rad, fill=255, w=0, off=0):
        for i in range(k_): a = (i + off) / k_ * 2 * pi; x, y = c[0] + cos(a) * r, c[1] + sin(a) * r; d.ellipse([x - rad, y - rad, x + rad, y + rad], fill=None if w else fill, outline=fill if w else None, width=w)
    def petals_(c, r0, r1, k_, wd, w=7):
        for i in range(k_): a = i / k_ * 2 * pi; q = [(r0 + (r1 - r0) * t, wd * sin(pi * t ** .8) * s) for s in (1, -1) for t in ([j / 14 for j in range(15)] if s > 0 else [j / 14 for j in range(14, -1, -1)])]; d.line([(c[0] + x * cos(a) - y * sin(a), c[1] + x * sin(a) + y * cos(a)) for x, y in q], fill=255, width=w, joint='curve')
    circ = lambda c, r, w: d.ellipse([c[0] - r, c[1] - r, c[0] + r, c[1] + r], outline=255, width=w)
    c = at(.002, -.012); d.ellipse([c[0] - 34, c[1] - 34, c[0] + 34, c[1] + 34], fill=255); circ(c, 52, 8); petals_(c, 54, 118, 10, 17, 8); ringf(c, 92, 10, 8); circ(c, 126, 7); ringf(c, 142, 30, 7); circ(c, 158, 9); petals_(c, 160, 214, 16, 19, 8); ringf(c, 226, 16, 9); ringf(c, 205, 16, 7, off=.5)
    for f in ('index', 'middle', 'ring', 'pinky'): # a vine down every finger, and a dipped fingertip
        A = [at(J[f'{f}-finger-{p}'][2], J[f'{f}-finger-{p}'][1]) for p in F[f'{f}-finger'][1:]]; L_ = [((1 - t) * a[0] + t * b[0], (1 - t) * a[1] + t * b[1]) for a, b in zip(A, A[1:]) for t in [i / 10 for i in range(10)]]
        x0, y0 = A[2]; tip = A[-1]; e = (tip[0] - (x0 - tip[0]) * .3, tip[1]); d.rectangle([0, tip[1] - 85, x0 + 4, tip[1] + 85], fill=255) if 0 else None
        for j, w in ((8, 10), (11, 5), (19, 10), (22, 5)): x, y = L_[j]; d.line([(x, y - 78), (x - 8, y), (x, y + 78)], fill=255, width=w, joint='curve')
        for j in range(0, 8, 2): x, y = L_[j]; petals_((x, y), 4, 30, 6, 8, 5); d.ellipse([x - 6, y - 6, x + 6, y + 6], fill=255)
        for j in (15,): x, y = L_[j]; petals_((x, y), 6, 40, 7, 10, 6)
        x, y = L_[22]; d.polygon([(x - 8, y - 78), (x - 16, y), (x - 8, y + 78), (-10, y + 70), (-10, y - 70)], fill=255) if f != 'pinky' else d.polygon([(x - 8, y - 62), (x - 16, y), (x - 8, y + 62), (x - 190, y + 50), (x - 190, y - 50)], fill=255)
    for z, w in ((.044, 10), (.05, 22), (.058, 10)): a = at(z, 0); d.line([(a[0], 0), (a[0], n)], fill=255, width=w) # bands at the wrist
    for i in range(34): a = at(.0365, -.1 + i * .006); d.pieslice([a[0] - 24, a[1] - 24, a[0] + 24, a[1] + 24], 90, 270, outline=255, width=8)
    im.save(path); return path


def skin(name, col, rough, img=None, ink='#6E2412'):
    m = mat(name, col, rough, sss=.12, coat=.04, bump=.06, bscale=26)
    if img:
        n, l = m.node_tree.nodes, m.node_tree.links; t = n.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(os.path.abspath(img)); t.image.colorspace_settings.name = 'Non-Color'; a = n.new('ShaderNodeVertexColor'); a.layer_name = 'dorsal'; x = n.new('ShaderNodeMath'); x.operation = 'MULTIPLY'; l.new(t.outputs[0], x.inputs[0]); l.new(a.outputs[0], x.inputs[1]); y = n.new('ShaderNodeMath'); y.operation = 'MULTIPLY'; y.inputs[1].default_value = .92; l.new(x.outputs[0], y.inputs[0])
        q = n.new('ShaderNodeMix'); q.data_type = 'RGBA'; q.inputs[6].default_value = rgb(col); q.inputs[7].default_value = rgb(ink); l.new(y.outputs[0], q.inputs[0]); l.new(q.outputs[2], n['Principled BSDF'].inputs['Base Color'])
    return m


def hand(H, tag, P_, R, at, m, nails, slim=1):
    """put one posed hand in the scene. at: where the middle of its palm goes."""
    on(tag); v, j, T = pose(H, P_); c = np.array([.034, -.012, .0]); put = lambda q: (np.asarray(q) - c) * [1, slim, 1] * K @ R.T + np.array(at); o = add(mesh('hand', put(v), H['F'], m), (0, 0, 0)); d = o.data
    N0 = np.zeros(3); rest = H['V']; uv = d.uv_layers.new(name='u'); co = np.stack(UV(rest), -1); loops = np.empty(len(d.loops), int); d.loops.foreach_get('vertex_index', loops); uv.data.foreach_set('uv', co[loops].ravel())
    tmp = mesh('t', rest, H['F']); tmp.data.update(); nr = np.array([x.normal for x in tmp.data.vertices]); a = d.color_attributes.new('dorsal', 'FLOAT_COLOR', 'POINT'); s = np.clip((nr[:, 0] + .05) / .4, 0, 1); a.data.foreach_set('color', np.c_[s, s, s, s * 0 + 1].ravel())
    u = o.modifiers.new('s', 'SUBSURF'); u.levels = u.render_levels = 2
    for f, parts in F.items(): # nails ride on the last bone
        p1, p2 = H['J'][f'{f}-{parts[-2]}'], H['J'][f'{f}-{parts[-1]}']; ax = (p2 - p1) / np.linalg.norm(p2 - p1); up = np.array([1, 0, 0]) if f != 'thumb' else np.array([.62, .55, .2]); up = up - ax * up.dot(ax); up /= np.linalg.norm(up); sd = np.cross(ax, up); near = rest - (p2 + ax * .001); near = near[(np.linalg.norm(near - ax * (near @ ax)[:, None], axis=1) < .012) & (abs(near @ ax) < .009)]; hgt = (near @ up).max(); wd = (.0062 if f != 'pinky' else .005) * (1.25 if f == 'thumb' else 1); e = p2 - ax * .001 + up * (hgt - (.0026 if f != 'thumb' else .0003))
        sp = sphere(1, None, 24); B = np.stack([ax * .0082, sd * wd, up * .0034], 1); q = np.array([x.co for x in sp.data.vertices]); w = e + q @ B.T; M_ = T[f'{f}-{parts[-2]}']; w = (np.c_[w, np.ones(len(w))] @ M_.T)[:, :3]; add(mesh('nail', put(w), [tuple(p.vertices) for p in sp.data.polygons], nails), (0, 0, 0))
    return put, j, T


def along(R, put, z): # the middle of the wrist, z metres back from the palm
    return Vector(put(np.array([.036, -.008, z])))


def ringat(o, c, ax, s=1): return add(o, c, Vector(ax).to_track_quat('Z', 'Y').to_euler(), s)


def butis(at0, q, S, prof, m, z0, n=9, dz=.95):
    """small gold flowers woven over a sleeve in staggered rows"""
    fl = flowerlet(m, 6, .2); Rq = q.to_matrix()
    for j in range(11):
        z = z0 + j * dz; r = float(np.interp(z, [p[1] for p in prof], [p[0] for p in prof]))
        for i in range(n): a = (i + (j % 2) * .5) / n * 2 * pi; nv = Rq @ V((cos(a) / S[0], sin(a) / S[1], 0)); copy(fl, at0 + Rq @ V((cos(a) * (r + .012) * S[0], sin(a) * (r + .012) * S[1], z)), nv.to_track_quat('-Y', 'Z').to_euler(), .9)


def arm(put, R, sk, his):
    """forearm, then what is worn on it"""
    c = lambda z: along(R, put, z); ax = c(.2) - c(.05); q = Vector(ax).to_track_quat('Z', 'Y').to_euler(); at0 = c(.052); L = lambda z: (z - .052) * K; S = (1.0, .82, 1)
    lathe('arm', [(.4, -.75), (.68, -.2), (.78, .3), (.86, 1.4), (1.0, 3.5), (1.1, 9)], sk, 48, loc=at0, rot=q, s=S)
    if his:
        cr, gd = mat('silk', '#F4E3C0', .5, sheen=.6, bump=.05, bscale=60), gold(); pr = [(1.0, .35), (1.12, .28), (1.2, .45), (1.2, 1.7), (1.22, 1.8), (1.3, 5), (1.45, 12)]; butis(at0, q, S, pr[4:], gd, 2.5); lathe('cuff', pr, cr, 64, loc=at0, rot=q, s=S)
        for z, r in ((.42, .07), (.62, .035), (1.56, .05), (1.7, .03)): tube([at0 + q.to_matrix() @ V((cos(i / 64 * 2 * pi) * 1.215 * S[0], sin(i / 64 * 2 * pi) * 1.215 * S[1], z)) for i in range(64)], r, gd, True)
        pe = add(sphere(.075, mat('pearl', '#FFF4E0', .18, coat=.6)), (0, 99, 0)); [copy(pe, at0 + q.to_matrix() @ V((cos(i / 26 * 2 * pi) * 1.23, sin(i / 26 * 2 * pi) * 1.23 * S[1], 1.08)), s=1.5) for i in range(26)]; [copy(pe, at0 + q.to_matrix() @ V((cos((i + .5) / 26 * 2 * pi) * 1.23, sin((i + .5) / 26 * 2 * pi) * 1.23 * S[1], 1.08 + d)), s=.8, m=gd) for i in range(26) for d in (-.22, .22)]
    else:
        rd, gd, iv = mat('choo', '#B30F26', .18, coat=1), gold(), mat('ivory', '#FFF0D8', .25, coat=.8); z = -.36
        for i in range(17):
            g = i in (0, 6, 12, 16); r = .13 if g else .095; m = gd if g else iv if i in (1, 5, 7, 11, 13) else rd; z += r * .95; w = .93 + .012 * i; jig = rnd.uniform(-.04, .04); ring_ = [at0 + q.to_matrix() @ V((cos(t / 72 * 2 * pi) * w, sin(t / 72 * 2 * pi) * w * .9, z + jig * cos(t / 72 * 2 * pi))) for t in range(72)]; tube(ring_, r, m, True); z += r * .95
            if g: st = add(sphere(.06, mat('ruby', '#E0163A', .08, coat=1, emit=.15)), (0, 99, 0)); [copy(st, at0 + q.to_matrix() @ V((cos(t / 22 * 2 * pi) * (w + r), sin(t / 22 * 2 * pi) * (w + r) * .9, z - r * .95)), s=1.1) for t in range(22)]
        pr = [(1.2, z + .25), (1.3, z + .2), (1.36, z + .5), (1.5, z + 3), (1.7, z + 9)]; butis(at0, q, S, pr[2:], gd, z + 1.35, 10); lathe('slv', pr, mat('zari', '#8E0F26', .6, sheen=.15, bump=.05, bscale=60), 64, loc=at0, rot=q, s=S); [tube([at0 + q.to_matrix() @ V((cos(i / 64 * 2 * pi) * r, sin(i / 64 * 2 * pi) * r * S[1], z + dz)) for i in range(64)], rr, gd, True) for dz, r, rr in ((.28, 1.31, .08), (.55, 1.4, .04), (.72, 1.42, .04))]


EZ = lambda q, a, b: (lambda t: t * t * t * (t * (t * 6 - 15) + 10))(min(1, max(0, (q - a) / (b - a))))
def scene(t, H, MH):
    """t: 0 both hands out of sight, 1 holding. Fingers follow the wrist a little late and close one after another; at the end the two hands sink and settle"""
    e = min(1, t / .8); far = 1.95 * (1 - e) ** 2 * (1 + .35 * e); on_ = lambda a, b: EZ(t, a, b); mix = lambda a, b, k: a + (b - a) * k; live = sin(t * 5.2) * (1 - on_(.4, .8)) # a little life in the open fingers
    f = [on_(.48 + d, .86 + d) for d in (0, .035, .07, .105)]; th, hold = on_(.60, .97), on_(.46, .86); dip = -.15 * sin(pi * on_(.58, 1))
    his = curls(mix(13 + live * 3, 7, f[0]), mix(15 + live * 4, 7, f[1]), mix(19 + live * 5, 9, f[2]), mix(25 + live * 6, 12, f[3]), mix(4, -6, hold), (0, 0, mix(-8, 40, th)), (0, mix(0, 6, th), mix(0, 26, th)))
    hers = curls(mix(3 - live * 2, -5, f[0]), mix(7 - live * 3, -5, f[1]), mix(12 - live * 4, -4, f[2]), mix(18 - live * 5, -2, f[3]), mix(5, -2, hold), (mix(-8, -20, hold), 0, mix(-5, 4, hold)), (mix(0, -8, hold), 0, 0))
    up = sin(pi * min(1, far / 1.95)); Rh, Rs = frame((1, .08, .03 + .10 * min(1, far)), (-.1 - .12 * far, -.40, 1)), frame((-1, .04, -.06 - .13 * min(1, far)), (.1 + .10 * far, .42, -1)); sh, ss_ = skin('hs', '#A87455', .5), skin('ss', '#DCAE8E', .46, MH)
    a = hand(H, 'his', his, Rh, (-1.75 - 7 * far, .12, -.5 - .9 * min(1.2, far) + dip), sh, mat('hn', '#D9A183', .3, coat=.4)); arm(a[0], Rh, sh, True); b = hand(H, 'hers', hers, Rs, (1.75 + 7 * far, -.12, .68 + .3 * (1 - hold) + .95 * min(1.3, far) + .35 * up + dip), ss_, mat('sn', '#A80F28', .34, coat=.12), .9); arm(b[0], Rs, skin('sa', '#DCAE8E', .46), False)
    on('his'); return a, b


def test():
    m = begin(); H = load(); MH = mehndi(H, f'{OUT}/mehndi.png'); globals()['H_'] = H; q = float(os.environ.get('Q', 1)); scene(q, H, MH); view(); bpy.context.scene.render.filepath = os.path.abspath(f'{OUT}/test.png'); bpy.ops.render.render(write_still=True)


def view(w=1680, h=560, k=1):
    on('x'); area((-9, -13, 12), (0, 0, 0), 2500, '#FFF3E4', 4); area((11, -9, 4), (0, 0, 0), 800, '#FFE0E6', 7); area((0, 12, 8), (0, 0, 0), 1300, '#FFE0BC', 8); studio(WARM, 3, 3); setup(SM, '#FFF0E6', .3)
    S = bpy.context.scene; c = bpy.data.cameras.new('cam'); c.sensor_fit = 'VERTICAL'; c.lens = 74; c.sensor_height = 36 * h / 1000; o = bpy.data.objects.new('cam', c); S.collection.objects.link(o); o.location = (0, -22, 12.5); o.rotation_euler = (Vector((0, 0, 0)) - o.location).to_track_quat('-Z', 'Y').to_euler(); S.camera = o; S.render.resolution_x, S.render.resolution_y = round(w * k), round(h * k)


N = 150 # 2.5 seconds at 60 frames a second
def shot(q, name, k):
    begin(); rnd.seed(3); scene(q, load(), MH()); view(k=k); bpy.context.scene.render.filepath = os.path.abspath(f'{OUT}/{name}.png'); bpy.ops.render.render(write_still=True)
def MH(): p = f'{OUT}/mehndi.png'; return p if os.path.exists(p) else mehndi(load(), p)
def frames(): # skips what is already there, so it can be stopped and started again, or shared: F=first,step
    a, n = [int(x) for x in os.environ.get('F', '0,1').split(',')]
    for i in range(a, N, n): p = f'{OUT}/v/{i:03d}'; os.path.exists(p + '.png') or shot(i / (N - 1), f'v/{i:03d}', 1.35)
def still(): shot(1, 'still', 1.35)
def ends(): [shot(i / 11, f'e{i:02d}', .5) for i in range(12)]


# ---------- the world round them
def lantern():
    """a paper sky lantern with its little fire"""
    m = begin(); on('l'); pa = mat('paper', '#FFB052', .9, emit=1.15); n, l = pa.node_tree.nodes, pa.node_tree.links; c = n.new('ShaderNodeTexCoord'); s = n.new('ShaderNodeSeparateXYZ'); r = n.new('ShaderNodeValToRGB'); l.new(c.outputs['Generated'], s.inputs[0]); l.new(s.outputs['Z'], r.inputs['Fac']); r.color_ramp.elements[0].color = rgb('#FFE3A0'); r.color_ramp.elements[1].color = rgb('#D9531E'); r.color_ramp.elements[1].position = .95; e = r.color_ramp.elements.new(.4); e.color = rgb('#FFA83E'); l.new(r.outputs[0], n['Principled BSDF'].inputs['Emission Color'])
    o = P(540, 960, 0); prof = [(1.02, -1.9), (1.3, -1.2), (1.62, .2), (1.6, 1.1), (1.2, 1.75), (.5, 2.02), (0, 2.06)]; lathe('lan', prof, pa, 12, loc=o); gd = mat('rib', '#C2571A', .8, emit=.25); tube([o + V((cos(i / 48 * 2 * pi) * 1.04, sin(i / 48 * 2 * pi) * 1.04, -1.9)) for i in range(48)], .05, gold(), True)
    for i in range(12): a = i / 12 * 2 * pi; tube([o + V((cos(a) * x * 1.004, sin(a) * x * 1.004, z)) for x, z in prof[:-1]], .022, gd)
    from wedding_site import lit
    on('x'); lit(); setup(SM, '#FFE0C0', .25); shoot(OUT, m, 'lantern', 'l', 26.4, .5)
def lamp():
    m = begin(); on('l'); o = P(540, 960, 0); diya(o, 2.2, 0, False); rs = [rose('#C4142F', 'r1'), rose('#F2879B', 'r2'), marigold('#FFB22E', 'y')]; [copy(rs[i % len(rs)], o + V((x, y, .25)), (rnd.uniform(-.3, .3), 0, i), s) for i, (x, y, s) in enumerate(((-2.1, -.5, 1), (2.15, -.4, 1.05), (-1.6, -1.4, .8), (1.5, -1.5, .85), (2.9, .2, .7), (-2.9, .3, .72)))]
    on('x'); area((-7, -14, 10), (0, 0, 0), 1500, '#FFE4C4', 4); area((0, -4, 6), (0, 0, 0), 200, '#FFB45A', 2); studio(WARM, 3, 3); setup(SM, '#FFD9C0', .4); S = bpy.context.scene; shoot_tilt(m, 'lamp', 'l', .45)
def shoot_tilt(m, name, tags, k):
    bpy.context.view_layer.update()
    for o in list(bpy.context.scene.collection.objects):
        if o.get('L') == 'l': o.matrix_world = Matrix.Translation(P(540, 960)) @ Matrix.Rotation(.42, 4, 'X') @ Matrix.Translation(-P(540, 960)) @ o.matrix_world
    bpy.context.view_layer.update(); shoot(OUT, m, name, tags, 26.4, k)
def garland():
    m = begin(); fl = [marigold('#F08A14', 'a'), marigold('#FFC63A', 'y')]; mo = mogra(); on('g'); swag_row(540 - 4 * 290, 540 + 4 * 290, 60, 0, 8, 1.3, [fl[0], fl[1]], mo, .62, 3.0)
    on('x'); area((-9, -14, 12), (0, 0, 4), 3600, '#FFF0DC', 6); area((11, -12, 2), (0, 0, 4), 1500, '#FFDCE0', 8); studio(WARM, 3, 3); setup(SM, '#FFE6D0', .45); k = 1; shoot(OUT, m, 'gar', 'g', 26.4, k); im = Image.open(f'{OUT}/gar.png'); x, y, *_ = m['layers']['gar']['r']; im.crop((round(540 - 290 - x), round(60 - y), round(540 + 290 - x), im.height)).save(f'{OUT}/garland.png')
def far():
    from wedding_site import palace
    m = begin(); on('p'); palace(); on('x'); area((-12, -15, 13), (0, 20, 0), 2600, '#FF9A78', 6); area((14, 0, 10), (0, 28, -2), 1500, '#B05AA0', 9); studio(WARM, 3, 3); setup(SM, '#8A4A86', .3); shoot(OUT, m, 'palace', 'p', 35.4, 1.8)

def silk():
    """one half of the Haldi card's curtain, edged with marigolds"""
    m = begin(); on('s'); drape(-120, 520, 150, 1800, 0, mat('sk', '#F2A81E', .38, sheen=.5, bump=.04, bscale=40), 6, .34); fl = [marigold('#E8730F', 'a'), marigold('#FFD04A', 'y')]; string(P(508, 190, -.75), P(508, 1740, -.75), 0, fl, .4, .68)
    on('x'); area((-12, -15, 12), (0, 0, 0), 3600, '#FFF0DC', 4); area((12, -9, 3), (0, 0, 0), 900, '#FFB07A', 7); studio(WARM, 3, 3); setup(SM, '#FFD9A8', .4); shoot(OUT, m, 'silk', 's', 26.4, .9); im = Image.open(f'{OUT}/silk.png'); x, y, *_ = m['layers']['silk']['r']; f = lambda a, b: (round((a - x) * .9), round((b - y) * .9)); im.crop((*f(-70, 210), *f(548, 1710))).save(f'{OUT}/silk.png')


if __name__ == '__main__':
    for w in PART.split(','): globals()[w]()
