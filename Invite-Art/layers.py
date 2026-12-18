# Splits a 3D scene into depth layers for the interactive invite. Everything still lights, shades and reflects everything else;
# each layer is simply the only part the camera can see. Writes png + a list of where each layer and each flame sits.
import sys, os, json
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
import kit, bpy, math
from PIL import Image
CUR = ['x']; FL = []; _add, _flame = kit.add, kit.flame
R0 = (-180, -610, 1440, 3140) # what is rendered, in design px: wider than the screen so tall phones and camera moves never see an edge


def add(o, *a, **k): o = _add(o, *a, **k); o['L'] = CUR[0]; return o
def flame(loc, s=1, power=14, col='#FF9A3A'):
    c = CUR[0]; CUR[0] = 'flame'; n = len(bpy.context.scene.collection.objects); a = _flame(loc, s, power, col); CUR[0] = c
    y = loc[1]; FL.append([round(540 + loc[0] * 100 / kit.k(y), 1), round(960 - loc[2] * 100 / kit.k(y), 1), round(92 * s / kit.k(y), 1), c]); return a
kit.add, kit.flame = add, flame
def on(name): CUR[0] = name


def setup(samples, world, wstr):
    S = bpy.context.scene; S.render.engine = 'CYCLES'; p = bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type = 'OPTIX'; p.get_devices()
    for d in p.devices: d.use = d.type == 'OPTIX'
    S.cycles.device = 'GPU'; S.cycles.samples = samples; S.cycles.use_denoising = True; S.cycles.denoiser = 'OPENIMAGEDENOISE'; S.cycles.max_bounces = 8; S.cycles.sample_clamp_indirect = 6; S.cycles.caustics_reflective = S.cycles.caustics_refractive = False
    S.render.film_transparent = True; S.view_settings.view_transform = 'Khronos PBR Neutral'; S.render.image_settings.file_format = 'PNG'; S.render.image_settings.color_mode = 'RGBA'; S.render.use_persistent_data = True
    w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True; b = w.node_tree.nodes['Background'].inputs; b[0].default_value = kit.rgb(world); b[1].default_value = wstr
    c = bpy.data.cameras.new('c'); c.sensor_fit = 'HORIZONTAL'; c.angle = 2 * math.atan(R0[2] / 200 / kit.CAM); o = bpy.data.objects.new('c', c); S.collection.objects.link(o); o.location = (0, -kit.CAM, 0); o.rotation_euler = (kit.pi / 2, 0, 0); S.camera = o
    for o in S.collection.objects: o['cam'] = int(o.visible_camera and o.type not in ('LIGHT', 'CAMERA') and abs(o.location.y - 99) > .01 and o.get('L') != 'flame')


def shoot(out, meta, name, tags, d, k=.75, solid=False, **extra):
    """render the objects carrying these tags, trim the empty edges, note where the picture belongs"""
    S = bpy.context.scene; S.render.resolution_x, S.render.resolution_y = round(R0[2] * k), round(R0[3] * k); tags = tags.split()
    for o in S.collection.objects: o.visible_camera = bool(o.get('cam')) and o.get('L') in tags
    f = os.path.abspath(f'{out}/{name}.png'); S.render.filepath = f; bpy.ops.render.render(write_still=True); im = Image.open(f).convert('RGBA'); x0, y0, x1, y1 = 0, 0, *im.size
    if solid: im = im.convert('RGB')
    else:
        b = im.getchannel('A').point(lambda v: 255 if v > 5 else 0).getbbox(); assert b, name; x0, y0, x1, y1 = max(0, b[0] - 3), max(0, b[1] - 3), min(im.width, b[2] + 3), min(im.height, b[3] + 3); im = im.crop((x0, y0, x1, y1))
    im.save(f); meta['layers'][name] = dict(r=[round(v, 1) for v in (R0[0] + x0 / k, R0[1] + y0 / k, (x1 - x0) / k, (y1 - y0) / k)], d=d, **extra); print(name, im.size, flush=True)


def flames(meta, scene): meta['flames'] += [[*f, scene] for f in FL]; FL.clear()


def atlas(out, cells, samples=96, px=256):
    """small flat objects drawn from above, 4 x 3 cells, for petals in the air and the turning rings"""
    S = bpy.context.scene
    for i, f in enumerate(cells): on('x'); f((i % 4 - 1.5) * 2, (1 - i // 4) * 2)
    setup(samples, '#FFF4E8', .8); c = S.camera; c.data.type = 'ORTHO'; c.data.ortho_scale = 8; S.render.resolution_x, S.render.resolution_y = px * 4, px * 3
    for o in S.collection.objects: o.visible_camera = bool(o.get('cam'))
    S.render.filepath = os.path.abspath(f'{out}/petals.png'); bpy.ops.render.render(write_still=True); print('petals', flush=True)
