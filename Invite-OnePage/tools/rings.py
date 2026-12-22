"""The two solitaires, for Blender 5.3 in background mode. See cocktail-art.md for how to run it.

One Blender unit is 10 mm. Both stones are 2 carat round brilliants: 8.1 mm across, cut to ideal proportions.
"""
import sys
from math import acos, cos, pi, radians, sin, sqrt, tan, tau
from pathlib import Path
from random import Random

import bmesh
import bpy
import numpy as np
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree

out, view, width, samples, *rest = sys.argv[sys.argv.index('--') + 1:]
out, width, samples = Path(out).resolve(), int(width), int(samples)
ROOT = Path(__file__).resolve().parent.parent
STONE = .405  # radius of a 2 ct round brilliant
FRAMES, COLS = 36, 6  # the turn on the table, first to last picture

bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.render.engine = 'CYCLES'
prefs = bpy.context.preferences.addons['cycles'].preferences
prefs.compute_device_type = 'METAL'
prefs.refresh_devices()
for device in prefs.devices:
    device.use = device.type == 'METAL'
cycles = scene.cycles
cycles.device = 'GPU'
cycles.samples = samples
cycles.adaptive_threshold = .008
cycles.max_bounces = cycles.transmission_bounces = 32
cycles.glossy_bounces = 12
cycles.blur_glossy = 0
cycles.sample_clamp_indirect = 30
cycles.use_denoising = True
cycles.denoising_prefilter = 'ACCURATE'
scene.render.film_transparent = True
scene.render.image_settings.color_mode = 'RGBA'
scene.render.image_settings.color_depth = '16'
# AgX turns 18k gold pink; the neutral product transform keeps it yellow.
scene.view_settings.view_transform = 'Khronos PBR Neutral'
scene.view_settings.exposure = .04


# ---------------------------------------------------------------- materials

def material(name, color, roughness, metal=1.0):
    mat = bpy.data.materials.new(name)
    nodes, links = mat.node_tree.nodes, mat.node_tree.links
    bsdf = nodes['Principled BSDF']
    bsdf.inputs['Base Color'].default_value = (*color, 1)
    bsdf.inputs['Roughness'].default_value = roughness
    bsdf.inputs['Metallic'].default_value = metal
    return mat, nodes, links, bsdf


def polished(name, color, roughness):
    # A hand-polished surface is never a perfect mirror: it waves very slightly and the sheen varies.
    mat, nodes, links, bsdf = material(name, color, roughness)
    coord = nodes.new('ShaderNodeTexCoord')
    noise = nodes.new('ShaderNodeTexNoise')
    noise.inputs['Scale'].default_value = 7
    noise.inputs['Detail'].default_value = 3
    links.new(coord.outputs['Object'], noise.inputs['Vector'])
    sheen = nodes.new('ShaderNodeMapRange')
    sheen.inputs['To Min'].default_value = roughness * .6
    sheen.inputs['To Max'].default_value = roughness * 1.5
    links.new(noise.outputs[0], sheen.inputs[0])
    links.new(sheen.outputs[0], bsdf.inputs['Roughness'])
    bump = nodes.new('ShaderNodeBump')
    bump.inputs['Strength'].default_value = .05
    bump.inputs['Distance'].default_value = .02
    links.new(noise.outputs[0], bump.inputs['Height'])
    links.new(bump.outputs[0], bsdf.inputs['Normal'])
    return mat


GOLD = (1, .765, .365)
gold = polished('18k gold, polished', GOLD, .07)
platinum = polished('Platinum', (.86, .86, .87), .06)

# Fine brushing runs round the ring: noise stretched along the angle, tight across the width.
satin, nodes, links, bsdf = material('18k gold, brushed', GOLD, .27)
attr = nodes.new('ShaderNodeAttribute')
attr.attribute_name = 'around'
noise = nodes.new('ShaderNodeTexNoise')
noise.inputs['Detail'].default_value = 4
links.new(attr.outputs['Vector'], noise.inputs['Vector'])
bump = nodes.new('ShaderNodeBump')
bump.inputs['Strength'].default_value = .22
bump.inputs['Distance'].default_value = .004
links.new(noise.outputs[0], bump.inputs['Height'])
links.new(bump.outputs[0], bsdf.inputs['Normal'])

diamond, nodes, links, bsdf = material('Diamond', (1, 1, 1), 0, 0)
bsdf.inputs['IOR'].default_value = 2.417
bsdf.inputs['Transmission Weight'].default_value = 1
bsdf.inputs['Transmission Dispersion Scale'].default_value = 1
bsdf.inputs['Transmission Dispersion Abbe Number'].default_value = 55


# ---------------------------------------------------------------- geometry

def place(name, data=None, parent=None):
    obj = bpy.data.objects.new(name, data)
    scene.collection.objects.link(obj)
    obj.parent = parent
    return obj


def mesh(name, verts, faces, mats, smooth=True):
    data = bpy.data.meshes.new(name)
    data.from_pydata(verts, [], faces)
    for mat in mats:
        data.materials.append(mat)
    data.shade_smooth() if smooth else data.shade_flat()
    return data


def brilliant():
    # Grind the stone the way a cutter does: start from a round blank and take off one flat at a time.
    # Every facet stays truly flat and the girdle gets its natural scallops.
    crown, pavilion, table, girdle = radians(34.5), radians(40.8), .57, .024
    at = lambda r, k, z: Vector((r * cos(k * tau / 16), r * sin(k * tau / 16), z))
    top = girdle + (1 - table) * tan(crown)
    planes = [(Vector((0, 0, top)), Vector((0, 0, 1)))]

    def flat(a, b, c):
        normal = (b - a).cross(c - a).normalized()
        planes.append((a, normal if normal.dot(a - Vector((0, 0, a.z * .5))) > 0 else -normal))

    star = .5 * (1 + table * cos(pi / 8))
    star_z = girdle + (1 - star * cos(pi / 8)) * tan(crown)
    low = .23
    low_z = -girdle - (1 - low * cos(pi / 8)) * tan(pavilion)
    for i in range(0, 16, 2):
        for angle, sign in ((crown, 1), (pavilion, -1)):
            slope = at(sin(angle), i, 0) + Vector((0, 0, sign * cos(angle)))
            planes.append((at(1, i, sign * girdle), slope))
        flat(at(table, i, top), at(table, i + 2, top), at(star, i + 1, star_z))
        for side in (-1, 1):
            flat(at(1, i, girdle), at(1, i + side, girdle), at(star, i + side, star_z))
            flat(at(1, i, -girdle), at(1, i + side, -girdle), at(low, i + side, low_z))
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=128, radius1=1, radius2=1, depth=2.2)
    for point, normal in planes:
        cut = bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], dist=1e-6,
                                     plane_co=point, plane_no=normal, clear_outer=True)
        edges = [e for e in cut['geom_cut'] if isinstance(e, bmesh.types.BMEdge) and e.is_boundary]
        if edges:
            bmesh.ops.holes_fill(bm, edges=edges)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    data = bpy.data.meshes.new('Round brilliant')
    bm.to_mesh(data)
    bm.free()
    data.materials.append(diamond)
    data.shade_flat()
    return data


def lathe(name, parent, profile, mats, axis='Z', steps=256, pick=None):
    # Revolve a closed (radius, height) outline. A callable outline may change on its way round.
    verts, faces, slots, around = [], [], [], []
    for j in range(steps):
        a = j * tau / steps
        points = profile(a) if callable(profile) else profile
        n = len(points)
        for i, (r, h) in enumerate(points):
            verts.append((r * sin(a), h, r * cos(a)) if axis == 'Y' else (r * cos(a), r * sin(a), h))
            around.append((sin(a) * 1.5, cos(a) * 1.5, h * 260))
            k, l = n * j + i, n * j + (i + 1) % n
            faces.append((k, l, (l + n) % (steps * n), (k + n) % (steps * n)))
            slots.append(pick(i) if pick else 0)
    data = mesh(name, verts, faces, mats)
    data.polygons.foreach_set('material_index', slots)
    data.attributes.new('around', 'FLOAT_VECTOR', 'POINT').data.foreach_set('vector', np.ravel(around))
    bm = bmesh.new()
    bm.from_mesh(data)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    bm.to_mesh(data)
    bm.free()
    return place(name, data, parent)


def rounded(corners, segments=7):
    # Fillet each (radius, height, fillet) corner, keeping the flats between them flat.
    points = []
    for i, (x, y, fillet) in enumerate(corners):
        p = Vector((x, y))
        a = (Vector(corners[i - 1][:2]) - p).normalized()
        b = (Vector(corners[(i + 1) % len(corners)][:2]) - p).normalized()
        half = acos(max(-1, min(1, a.dot(b)))) / 2
        reach = fillet / tan(half)
        centre = p + (a + b).normalized() * (fillet / sin(half))
        first, last = p + a * reach - centre, p + b * reach - centre
        turn = first.angle_signed(last)
        points.append(tuple(centre + first + a * .002))
        for k in range(segments + 1):
            c, s = cos(-turn * k / segments), sin(-turn * k / segments)
            points.append(tuple(centre + Vector((c * first.x - s * first.y, s * first.x + c * first.y))))
        points.append(tuple(centre + last + b * .002))
    return points


def rod(name, parent, path, radii, mat, wide=1.0, sides=20, steps=40):
    # A tapered rod with a rounded end, along a smooth path in the X-Z plane.
    pts = [Vector((x, 0, z)) for x, z in path]
    ext = [pts[0] * 2 - pts[1], *pts, pts[-1] * 2 - pts[-2]]
    line = []
    for s in range(steps + 1):
        t = s / steps * (len(pts) - 1)
        i = min(int(t), len(pts) - 2)
        t -= i
        p0, p1, p2, p3 = ext[i:i + 4]
        line.append((.5 * (2*p1 + (p2-p0)*t + (2*p0-5*p1+4*p2-p3)*t*t + (3*p1-p0-3*p2+p3)*t**3),
                     radii[i] + (radii[i+1] - radii[i]) * t))
    tip, r = line[-1]
    ahead = (tip - line[-2][0]).normalized()
    line += [(tip + ahead * r * sin(k * pi / 16), max(r * cos(k * pi / 16), 1e-4)) for k in range(1, 9)]
    verts, faces = [], []
    for s, (p, r) in enumerate(line):
        t = (line[min(s + 1, len(line) - 1)][0] - line[max(s - 1, 0)][0]).normalized()
        side = Vector((0, 1, 0))
        up = t.cross(side)
        for k in range(sides):
            a = k * tau / sides
            verts.append(p + side * cos(a) * r * wide + up * sin(a) * r)
            if s:
                b, c = (s - 1) * sides, (k + 1) % sides
                faces.append((b + k, b + c, b + sides + c, b + sides + k))
    faces.append(tuple(range(len(verts) - sides, len(verts))))
    return place(name, mesh(name, verts, faces, [mat]), parent)


cut = brilliant()


def stone(parent, height):
    head = place('Head', None, parent)
    head.location.z = height
    gem = place('2 ct round brilliant', cut, head)
    gem.scale = (STONE,) * 3
    gem.rotation_euler.z = .11
    return head


def her_ring():
    # 16.5 mm inside, a slim rounded shank that narrows to a six-claw platinum head.
    ring = place('Her solitaire')

    def shank(a):
        near = max(0, cos(a)) ** 6  # 1 beside the stone, 0 round the back
        w, t = .112 - .026 * near, .088 - .006 * near
        curve = lambda v: abs(v) ** (2 / 2.5) * (1 if v > 0 else -1)
        return [(.825 + t + t * curve(sin(i * tau / 56)), w * curve(cos(i * tau / 56))) for i in range(56)]
    lathe('Shank', ring, shank, [gold], 'Y', 320)
    head = stone(ring, 1.365)
    lathe('Collar', head, rounded([(.02, -.43, .005), (.125, -.43, .01), (.105, -.355, .016), (.02, -.345, .005)]),
          [platinum], steps=96)
    lathe('Gallery rail', head, [(.262 + .02 * cos(i * tau / 16), -.168 + .024 * sin(i * tau / 16)) for i in range(16)],
          [platinum], steps=128)
    for i in range(6):
        claw = rod('Claw', head, [(.085, -.40), (.135, -.325), (.262, -.17), (.395, -.045), (.428, .008), (.408, .05),
                                  (.352, .074)], [.04, .034, .03, .031, .034, .034, .027], platinum, 1.12)
        claw.rotation_euler.z = i * tau / 6 + tau / 12
    return ring


def his_ring():
    # 19.6 mm inside, a 5 mm brushed band with polished edges and the stone held low by four broad claws.
    ring = place('His solitaire')
    corners = [(.98, -.13, .3), (1.01, -.225, .05), (1.085, -.25, .06), (1.14, -.235, .02), (1.18, -.186, .006),
               (1.18, .186, .006), (1.14, .235, .02), (1.085, .25, .06), (1.01, .225, .05), (.98, .13, .3)]
    lathe('Band', ring, rounded(corners), [gold, satin], 'Y', 384, lambda i: int(i // 10 == 4 and i % 10 > 7 or i == 50))
    head = stone(ring, 1.545)
    lathe('Collar', head, rounded([(.02, -.40, .005), (.2, -.40, .01), (.2, -.352, .012), (.17, -.325, .01), (.02, -.325, .005)]),
          [platinum], steps=128)
    lathe('Gallery rail', head, [(.272 + .026 * cos(i * tau / 16), -.172 + .034 * sin(i * tau / 16)) for i in range(16)],
          [platinum], steps=128)
    for i in range(4):
        claw = rod('Claw', head, [(.15, -.38), (.19, -.30), (.275, -.17), (.40, -.045), (.434, .008), (.412, .054),
                                  (.345, .082)], [.045, .04, .037, .038, .041, .041, .032], platinum, 1.45)
        claw.rotation_euler.z = i * tau / 4 + tau / 8
    return ring


def pose(ring, yaw, pitch, roll, xy=(0, 0)):
    # Turn it, then stand it on the table.
    ring.matrix_world = (Matrix.Rotation(radians(yaw), 4, 'Z') @ Matrix.Rotation(radians(pitch), 4, 'X')
                         @ Matrix.Rotation(radians(roll), 4, 'Y'))
    bpy.context.view_layer.update()
    low = min((o.matrix_world @ v.co).z for o in ring.children for v in (o.data.vertices if o.data else ()))
    ring.matrix_world = Matrix.Translation((*xy, -low)) @ ring.matrix_world
    bpy.context.view_layer.update()


# ---------------------------------------------------------------- light

# In the reflection pass the table must mirror the rings only, not the lamps, so every light can ignore rays that
# come straight off the table.
gates = []


def gate(nodes, links, strength):
    path = nodes.new('ShaderNodeLightPath')
    test = nodes.new('ShaderNodeMath')
    test.operation = 'GREATER_THAN'
    test.inputs[1].default_value = -1
    links.new(path.outputs['Ray Depth'], test.inputs[0])
    times = nodes.new('ShaderNodeMath')
    times.operation = 'MULTIPLY'
    times.inputs[1].default_value = strength
    links.new(test.outputs[0], times.inputs[0])
    gates.append(test)
    return times.outputs[0]


world = scene.world = bpy.data.worlds.new('Palace at night')
nodes, links = world.node_tree.nodes, world.node_tree.links
coord = nodes.new('ShaderNodeTexCoord')
room = nodes.new('ShaderNodeTexEnvironment')
room.image = bpy.data.images.load(str(Path(bpy.utils.system_resource('DATAFILES', path='studiolights/world')) / 'interior.exr'))
turned = nodes.new('ShaderNodeMapping')
turned.inputs['Rotation'].default_value.z = 2.2
links.new(coord.outputs['Generated'], turned.inputs[0])
links.new(turned.outputs[0], room.inputs[0])
# The invitation's own background surrounds the rings, so the gold carries its chandeliers and its navy sky.
palace = nodes.new('ShaderNodeTexEnvironment')
palace.image = bpy.data.images.load(str(ROOT / 'public/art/cocktail/a/palace.webp'))
links.new(coord.outputs['Generated'], palace.inputs[0])
glow = nodes.new('ShaderNodeGamma')
glow.inputs[1].default_value = 1.5
links.new(palace.outputs[0], glow.inputs[0])
grey = nodes.new('ShaderNodeHueSaturation')
grey.inputs['Saturation'].default_value = .35
links.new(room.outputs[0], grey.inputs['Color'])
total = nodes.new('ShaderNodeMixRGB')
total.blend_type = 'ADD'
total.inputs[0].default_value = 1
for source, power, slot in ((grey, .6, 1), (glow, 1.6, 2)):
    scaled = nodes.new('ShaderNodeVectorMath')
    scaled.operation = 'SCALE'
    scaled.inputs['Scale'].default_value = power
    links.new(source.outputs[0], scaled.inputs[0])
    links.new(scaled.outputs[0], total.inputs[slot])
links.new(total.outputs[0], nodes['Background'].inputs[0])
links.new(gate(nodes, links, 1), nodes['Background'].inputs[1])

AIM = Vector((0, 0, 1.1))


def lamp(name, data, pos, strength, color, soft=False):
    mat = bpy.data.materials.new(name)
    nodes, links = mat.node_tree.nodes, mat.node_tree.links
    emit = nodes.new('ShaderNodeEmission')
    emit.inputs[0].default_value = (*color, 1)
    power = gate(nodes, links, strength)
    if soft:  # brightest in the middle, dying away to the edges, like cloth over a flash
        coord = nodes.new('ShaderNodeTexCoord')
        shift = nodes.new('ShaderNodeVectorMath')
        shift.inputs[1].default_value = (-.5, -.5, 0)
        links.new(coord.outputs['Generated'], shift.inputs[0])
        far = nodes.new('ShaderNodeVectorMath')
        far.operation = 'LENGTH'
        links.new(shift.outputs[0], far.inputs[0])
        fall = nodes.new('ShaderNodeMapRange')
        fall.interpolation_type = 'SMOOTHSTEP'
        fall.inputs['From Max'].default_value = .62
        fall.inputs['To Min'].default_value = 1.45
        fall.inputs['To Max'].default_value = .12
        links.new(far.outputs['Value'], fall.inputs[0])
        times = nodes.new('ShaderNodeMath')
        times.operation = 'MULTIPLY'
        links.new(power, times.inputs[0])
        links.new(fall.outputs[0], times.inputs[1])
        power = times.outputs[0]
    links.new(power, emit.inputs[1])
    links.new(emit.outputs[0], nodes['Material Output'].inputs[0])
    data.materials.append(mat)
    obj = place(name, data)
    obj.location = pos
    obj.rotation_euler = (AIM - obj.location).to_track_quat('Z', 'Y').to_euler()
    obj.visible_camera = False
    return obj


def softbox(pos, w, h, strength, color=(1, 1, 1)):
    x, y = w / 2, h / 2
    lamp('Softbox', mesh('Softbox', [(-x, -y, 0), (x, -y, 0), (x, y, 0), (-x, y, 0)], [(0, 1, 2, 3)], []), pos, strength, color, True)


WARM, COOL = (1, .74, .44), (.62, .78, 1)
softbox((-4.5, -4, 6), 2.6, 4, 9)                # key, over the left shoulder
softbox((5.5, -3.5, 3.5), .7, 6, 11, (.9, .95, 1))  # tall strip, right
softbox((-6.5, -.5, 1.6), .45, 6, 13, WARM)      # thin warm strip, left
softbox((0, 4.5, 6), 6, 1, 10)                   # rim from behind
softbox((5, 4.5, 1.8), 1, 4, 9, WARM)
softbox((-5, 4.5, 1.8), .8, 4, 7, COOL)
softbox((.5, -7, 6.5), 5, 2.2, 8)                 # wide bank above the lens whitens the stones
# Fairy lights: small and bright, they give the stones their fire.
random = Random(6)
bulb = bpy.data.meshes.new('Bulb')
bm = bmesh.new()
bmesh.ops.create_icosphere(bm, subdivisions=2, radius=.11)
bm.to_mesh(bulb)
bm.free()
for i in range(26):
    a, z = random.uniform(-pi, 0), random.uniform(.12, .95)
    flat = sqrt(1 - z * z)
    lamp('Fairy light', bulb.copy(), AIM + 8 * Vector((flat * cos(a), flat * sin(a), z)), 110, (1, .86, .68) if i % 3 else (1, 1, 1))


# ---------------------------------------------------------------- camera and render

camera = scene.camera = place('Jeweller camera', bpy.data.cameras.new('100 mm'))
camera.data.lens = 100
camera.data.dof.use_dof = True


def shoot(target, distance, height, ratio, focus, fstop=.9, shift=(0, 0)):
    camera.location = (target[0], -distance * cos(radians(height)), target[2] + distance * sin(radians(height)))
    camera.rotation_euler = (Vector(target) - camera.location).to_track_quat('-Z', 'Y').to_euler()
    camera.data.sensor_fit = 'HORIZONTAL'
    camera.data.shift_x, camera.data.shift_y = shift
    camera.data.dof.focus_distance = (focus - camera.location).length
    camera.data.dof.aperture_fstop = fstop
    # Twice the size, then halved: the denoiser keeps every facet edge.
    scene.render.resolution_x = width * 2
    scene.render.resolution_y = round(width * ratio) * 2
    bpy.context.view_layer.update()


def seen(point):
    x, y, _ = world_to_camera_view(scene, camera, Vector(point))
    return f'{x * 100:.1f}% {100 - y * 100:.1f}%'


def render():
    path = out / 'pass.png'
    scene.render.filepath = str(path)
    bpy.ops.render.render(write_still=True)
    image = bpy.data.images.load(str(path))
    image.colorspace_settings.name = 'Non-Color'
    w, h = image.size
    pixels = np.empty(w * h * 4, np.float32)
    image.pixels.foreach_get(pixels)
    bpy.data.images.remove(image)
    path.unlink()
    pixels = pixels.reshape(h, w, 4)
    pixels[..., :3] *= pixels[..., 3:]
    return pixels.reshape(h // 2, 2, w // 2, 2, 4).mean((1, 3))


def save(pixels, name, quality):
    h, w, _ = pixels.shape
    pixels = pixels.copy()
    pixels[..., :3] /= np.maximum(pixels[..., 3:], 1e-5)
    image = bpy.data.images.new(name, w, h, alpha=True)
    image.colorspace_settings.name = 'Non-Color'
    image.alpha_mode = 'STRAIGHT'
    image.pixels.foreach_set(np.clip(pixels, 0, 1).astype(np.float32).ravel())
    for kind, ext in (('WEBP', 'webp'), ('PNG', 'png')):
        image.file_format = kind
        image.save(filepath=str(out / f'{name}.{ext}'), quality=quality)


her, his = her_ring(), his_ring()

# The turn, from the linked pair to the pair with the date inside his ring. Angles are yaw, pitch and roll; `place` is
# where she stands as seen from his ring, so the two go round together. The two swings lean her out of his way in
# between: they were searched for by computer so that the bands stay linked and never touch.
HIS = Vector((-28.7, 2.9, 33.8)), Vector((-168, 0, 14))
HERS = Vector((6.7, 29.8, -21.2)), Vector((-75.2, 25.5, 18.7))
PLACE = Matrix.Rotation(radians(28.7), 2) @ Vector((-.96, .36)), Vector((-1.058, .522))
SPOT = .52, -.42
SWING = (Vector((.2, 17.7, 0)), Vector((.045, -.015))), (Vector((-1.2, -.1, -7.3)), Vector((-.023, -.032)))


def stand(frame):
    t = frame / (FRAMES - 1)
    t = .4 * t + .6 * t * t * (3 - 2 * t)  # sets off and settles gently
    one, two = sin(pi * t), sin(tau * t)
    angles = HIS[0].lerp(HIS[1], t)
    spot = SPOT[0] + (SPOT[1] - SPOT[0]) * t
    beside = PLACE[0].lerp(PLACE[1], t) + SWING[0][1] * one + SWING[1][1] * two
    beside.rotate(Matrix.Rotation(radians(angles.x), 2))
    pose(his, *angles, (spot, 0))
    pose(her, *(HERS[0].lerp(HERS[1], t) + SWING[0][0] * one + SWING[1][0] * two), (spot + beside.x, beside.y))
    trees = []
    for ring in (her, his):
        bm = bmesh.new()
        for part in ring.children_recursive:
            if part.data:
                piece = part.data.copy()
                piece.transform(part.matrix_world)
                bm.from_mesh(piece)
                bpy.data.meshes.remove(piece)
        trees.append(BVHTree.FromBMesh(bm))
        bm.free()
    print('FRAME', frame, 'RINGS CUT INTO EACH OTHER:', len(trees[0].overlap(trees[1])))
    heads = [next(c for c in ring.children if c.name.startswith('Head')).matrix_world.translation for ring in (her, his)]
    shoot((0, 0, .98), 10.7, 13, 1, heads[0].lerp(heads[1], t), 1.6, (0, .015))
    return heads


table, nodes, links, bsdf = material('Lacquer', (.24, .27, .36), .1)
size = 12
floor = place('Table', mesh('Table', [(-size, -size, 0), (size, -size, 0), (size, size, 0), (-size, size, 0)], [(0, 1, 2, 3)], [table]))


def mirrored(on):
    # The second pass keeps only what the table mirrors, to lie under the rings as light with no dark patch round it.
    floor.visible_camera = on
    for part in (*her.children_recursive, *his.children_recursive):
        part.visible_camera = not on
    for test in gates:
        test.inputs[1].default_value = 2.5 if on else -1
    world.cycles.sampling_method = 'NONE' if on else 'AUTOMATIC'
    for mat in bpy.data.materials:
        mat.cycles.emission_sampling = 'NONE' if on else 'AUTO'


def photograph():
    mirrored(False)
    rings = render()
    mirrored(True)
    mirror = render()
    mirrored(False)
    # The reflection dies away before the edge of the picture.
    down = 1 - np.arange(len(mirror)) / len(mirror)
    mirror *= np.clip((.92 - down) / .15, 0, 1)[:, None, None]
    mirror[..., 3] = mirror[..., :3].max(-1)
    return rings + mirror * (1 - rings[..., 3:])


PAD = 1.25  # the dive is photographed this much wider, so that her ring stays in the picture as they go round


def dive():
    # From the last picture of the turn the linked pair goes round as one piece, edge-on and on until his ring faces
    # the lens squarely, so that the page can go through it. The camera comes down level with the middle of his ring.
    stand(FRAMES - 1)
    start = {r: r.matrix_world.copy() for r in (her, his)}
    centre = his.matrix_world.translation.copy()
    head = next(c for c in his.children if c.name.startswith('Head'))

    def set_up(t):
        e = t * t * (3 - 2 * t)
        turn = (Matrix.Translation(centre) @ Matrix.Rotation(radians(-192 * e), 4, 'Z')
                @ Matrix.Rotation(radians(14 * e), 4, start[his].to_3x3() @ Vector((0, 1, 0))).inverted()
                @ Matrix.Translation(-centre))
        for ring in (her, his):
            ring.matrix_world = turn @ start[ring]
        bpy.context.view_layer.update()
        aim = Vector((0, 0, .98)).lerp(centre, e)
        camera.data.lens = 100 / PAD
        shoot(aim, 10.7, 13 * (1 - e), 1, head.matrix_world.translation.lerp(centre, e), 1.6 + 2 * e, (0, .015 / PAD * (1 - e)))

    def opening():
        # What can be seen through his band: inside both of its rims. Centre and half sizes, % of the picture.
        boxes = []
        for side in (-.2, .2):
            spots = [world_to_camera_view(scene, camera, his.matrix_world @ Vector((.985 * sin(k * tau / 90), side, .985 * cos(k * tau / 90))))
                     for k in range(90)]
            xs, ys = [p.x for p in spots], [1 - p.y for p in spots]
            boxes.append((min(xs), max(xs), min(ys), max(ys)))
        a, b = boxes
        l, r, u, d = max(a[0], b[0]), min(a[1], b[1]), max(a[2], b[2]), min(a[3], b[3])
        return [round(100 * v, 2) for v in ((l + r) / 2, (u + d) / 2, max(r - l, 0) / 2, (d - u) / 2)]
    return set_up, opening


def reflected(t):
    # Lifting off the table, the reflection goes.
    fade = max(0, 1 - 3 * t)
    mirrored(False)
    rings = render()
    if not fade:
        return rings
    mirrored(True)
    mirror = render()
    mirrored(False)
    down = 1 - np.arange(len(mirror)) / len(mirror)
    mirror *= np.clip((.92 - down) / .15, 0, 1)[:, None, None] * fade
    mirror[..., 3] = mirror[..., :3].max(-1)
    return rings + mirror * (1 - rings[..., 3:])


def save_sheet(sheet, name):
    rows = [np.concatenate(sheet[i:i + COLS], 1) for i in range(0, len(sheet), COLS)][::-1]
    sheet = np.concatenate(rows, 0)
    # Fewer steps of transparency make a much smaller file, and nobody sees them while the rings move.
    steps = np.round(sheet[..., 3:] * 24) / 24
    save(np.concatenate((sheet[..., :3] / np.maximum(sheet[..., 3:], 1e-5) * steps, steps), -1), name, 45)


if view in ('dive', 'face'):
    set_up, opening = dive()
    if view == 'face':  # the last picture of the dive, large
        set_up(1)
        print('OPENING', opening())
        save(reflected(1), 'face', 80)
    else:
        frames = [int(f) for f in rest[0].split(',')] if rest else range(FRAMES)
        sheet = []
        for frame in frames:
            set_up(frame / (FRAMES - 1))
            print('OPENING', frame, opening())
            if samples:
                sheet.append(reflected(frame / (FRAMES - 1)))
        if sheet:
            save_sheet(sheet, 'dive')
elif view == 'turn':
    # Some of the pictures only, to try things out: 0,12,35
    frames = [int(f) for f in rest[0].split(',')] if rest else range(FRAMES)
    sheet = []
    for frame in frames:
        stand(frame)
        if samples:
            sheet.append(photograph())
    if sheet:
        save_sheet(sheet, 'turn')
else:
    heads = stand(0 if view == 'pair' else FRAMES - 1)
    print('STONES', [seen(h) for h in heads], 'FEET', seen((0, 0, 0)))
    if view == 'date':
        hole = [his.matrix_world @ Vector((.98 * sin(k * tau / 40), 0, .98 * cos(k * tau / 40))) for k in range(40)]
        spots = [world_to_camera_view(scene, camera, p) for p in hole]
        print('OPENING left/right/top/bottom %', [round(100 * f(v), 1) for f, v in (
            (min, [p.x for p in spots]), (max, [p.x for p in spots]), (min, [1 - p.y for p in spots]), (max, [1 - p.y for p in spots]))])
    if rest:
        mirrored(False)
        bpy.context.preferences.filepaths.save_version = 0
        bpy.ops.wm.save_as_mainfile(filepath=rest[0], compress=True, relative_remap=True)
    save(photograph(), view, 90)
