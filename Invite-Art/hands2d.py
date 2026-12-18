# K=3 python hands2d.py <out> passes [t,t,...] : flat data pictures of the two hands (colour, normal, depth, part, light). ink.py draws them as a 2D illustration.
import os, sys
TS = [float(x) for x in (sys.argv[3] if len(sys.argv) > 3 else '1').split(',')]; sys.argv = sys.argv[:3] + ['8']
from hands import *
import hands as HN
k = float(os.environ.get('K', 3)); MINE = __name__ == '__main__'


def butis(at0, q, S, prof, m, z0, n=9, dz=.95): # finer woven flowers than the 3D version, lying flat on the cloth
    fl = flowerlet(m, 6, .2); Rq = q.to_matrix()
    for j in range(16):
        z = z0 + j * .78; r = float(np.interp(z, [p[1] for p in prof], [p[0] for p in prof]))
        for i in range(12): a = (i + (j % 2) * .5) / 12 * 2 * pi; nv = Rq @ V((cos(a) / S[0], sin(a) / S[1], 0)); copy(fl, at0 + Rq @ V((cos(a) * (r + .03) * S[0], sin(a) * (r + .03) * S[1], z)), nv.to_track_quat('-Y', 'Z').to_euler(), (.6, .3, .6))
if MINE: HN.butis = butis
_curls = HN.curls; TH = float(os.environ.get('TH', -42))
def curls(i=0, m=0, r=0, p=0, spread=0, thumb=(0, 0, 0), tip=(0, 0, 0), **q): # her thumb lies along her hand instead of hanging down
    return _curls(i, m, r, p, spread, (thumb[0] * TH / -20, thumb[1], thumb[2]) if thumb[0] else thumb, tip, **q)
if MINE: HN.curls = curls


def swap(kind):
    """every material gives off one flat value instead of being lit"""
    for m in bpy.data.materials:
        if not m.node_tree or 'Principled BSDF' not in m.node_tree.nodes: continue
        n, l = m.node_tree.nodes, m.node_tree.links; b = n['Principled BSDF']; e = n.get('EM') or n.new('ShaderNodeEmission'); e.name = 'EM'; o = next(x for x in n if x.type == 'OUTPUT_MATERIAL'); [l.remove(q) for q in list(e.inputs[0].links)]
        if kind == 'col': s = b.inputs['Base Color']; l.new(s.links[0].from_socket, e.inputs[0]) if s.links else setattr(e.inputs[0], 'default_value', s.default_value)
        if kind == 'nor': g = n.new('ShaderNodeNewGeometry'); v = n.new('ShaderNodeVectorMath'); v.operation = 'MULTIPLY_ADD'; v.inputs[1].default_value = v.inputs[2].default_value = (.5, .5, .5); l.new(g.outputs['Normal'], v.inputs[0]); l.new(v.outputs[0], e.inputs[0])
        if kind == 'dep': c = n.new('ShaderNodeCameraData'); v = n.new('ShaderNodeMath'); v.operation = 'DIVIDE'; v.inputs[1].default_value = 60; l.new(c.outputs['View Z Depth'], v.inputs[0]); l.new(v.outputs[0], e.inputs[0])
        if kind == 'part': c = n.new('ShaderNodeObjectInfo'); l.new(c.outputs['Random'], e.inputs[0])
        if kind == 'lit': b.inputs['Base Color'].links and l.remove(b.inputs['Base Color'].links[0]); b.inputs['Base Color'].default_value = (.8, .8, .8, 1); b.inputs['Roughness'].default_value = 1; b.inputs['Metallic'].default_value = 0; l.new(b.outputs[0], o.inputs[0])
        else: l.new(e.outputs[0], o.inputs[0])


def passes():
    for i, t in enumerate(TS):
        begin(); rnd.seed(3); scene(t, load(), HN.MH()); view(k=k); S = bpy.context.scene; S.view_settings.look = 'None'; S.view_settings.view_transform = 'Raw'; S.render.film_transparent = True; S.render.image_settings.file_format = 'OPEN_EXR'; S.render.image_settings.color_depth = '32'; S.cycles.use_denoising = False; data = {}
        for kind in ('col', 'nor', 'dep', 'part', 'lit'):
            swap(kind); lit = kind == 'lit'; S.cycles.samples = 32 if lit else 1; S.cycles.use_denoising = lit; S.render.filter_size = 1.0 if lit else .01; S.cycles.filter_width = 1.0 if lit else .01
            p = f'{OUT}/_{kind}.exr'; S.render.filepath = os.path.abspath(p); bpy.ops.render.render(write_still=True); im = bpy.data.images.load(os.path.abspath(p)); im.colorspace_settings.name = 'Non-Color'; a = np.empty(len(im.pixels), np.float32); im.pixels.foreach_get(a); a = a.reshape(im.size[1], im.size[0], 4)[::-1]; data[kind] = a[..., :3] if kind in ('col', 'nor', 'lit') else a[..., 0]
            if kind == 'col': data['al'] = a[..., 3]
            bpy.data.images.remove(im); os.remove(p)
        np.savez(f'{OUT}/d{i:03d}.npz', **{q: v.astype(np.float32 if q in ('dep', 'part') else np.float16) for q, v in data.items()})


if __name__ == '__main__': passes()
