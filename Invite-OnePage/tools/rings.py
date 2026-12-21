"""Run with Blender 5 in background mode. See cocktail-art.md for the render options."""
import sys
from pathlib import Path
from math import sin, cos, pi, tau

import bpy
from mathutils import Matrix, Vector

out, view, width, samples = sys.argv[sys.argv.index('--') + 1:]
date = view == 'date'
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.render.engine = 'CYCLES'
scene.cycles.samples = int(samples)
scene.cycles.max_bounces = 20
scene.cycles.transmission_bounces = 16
scene.cycles.glossy_bounces = 10
scene.cycles.blur_glossy = 0
scene.cycles.use_denoising = True
scene.render.film_transparent = True
scene.render.resolution_x = int(width)
scene.render.resolution_y = int(width) * (7 if date else 1) // (6 if date else 1)
scene.render.resolution_percentage = 100
scene.view_settings.view_transform = 'AgX'
scene.view_settings.look = 'AgX - Medium High Contrast'
scene.world = bpy.data.worlds.new('Midnight')
scene.world.color = (.04, .065, .15)


def material(name, color, roughness, metal=1):
    mat = bpy.data.materials.new(name)
    bsdf = mat.node_tree.nodes.get('Principled BSDF')
    bsdf.inputs['Base Color'].default_value = (*color, 1)
    bsdf.inputs['Roughness'].default_value = roughness
    bsdf.inputs['Metallic'].default_value = metal
    if not metal:
        bsdf.inputs['IOR'].default_value = 2.417
        bsdf.inputs['Transmission Weight'].default_value = 1
    elif name != 'Pavilion':
        # Cool the metal seen through the stones, like a white rhodium seat.
        nodes = mat.node_tree.nodes
        mix = nodes.new('ShaderNodeMixRGB')
        mix.inputs[1].default_value = (*color, 1)
        mix.inputs[2].default_value = (.54, .72, 1, 1)
        mat.node_tree.links.new(nodes.new('ShaderNodeLightPath').outputs['Is Transmission Ray'], mix.inputs[0])
        mat.node_tree.links.new(mix.outputs[0], bsdf.inputs['Base Color'])
    return mat


gold = material('18k gold', (1, .60, .245), .115)
satin = material('Brushed gold', (.94, .55, .20), .24)
white = material('Platinum', (.85, .88, .96), .09)
diamond = material('Diamond', (.96, .985, 1), .005, 0)
# A slightly frosted inner reflection makes the facet boundaries legible
# when the entire centre stone occupies only a few dozen screen pixels.
nodes = diamond.node_tree.nodes
links = diamond.node_tree.links
tone = nodes.new('ShaderNodeValToRGB')
tone.color_ramp.elements[0].position = .505
tone.color_ramp.elements[0].color = (.004, .015, .08, 1)
tone.color_ramp.elements[1].position = .625
tone.color_ramp.elements[1].color = (4, 5, 6, 1)
noise = nodes.new('ShaderNodeTexNoise')
noise.inputs['Scale'].default_value = 11.3
noise.inputs['Detail'].default_value = 0
links.new(nodes.new('ShaderNodeNewGeometry').outputs['True Normal'], noise.inputs['Vector'])
links.new(noise.outputs[0], tone.inputs[0])
glow = nodes.new('ShaderNodeEmission')
links.new(tone.outputs[0], glow.inputs[0])
mix = nodes.new('ShaderNodeMixShader')
mix.inputs[0].default_value = .08
links.new(nodes['Principled BSDF'].outputs[0], mix.inputs[1])
links.new(glow.outputs[0], mix.inputs[2])
links.new(mix.outputs[0], nodes['Material Output'].inputs[0])


def mesh(name, verts, faces, mat, smooth=False):
    data = bpy.data.meshes.new(name)
    data.from_pydata(verts, [], faces)
    data.materials.append(mat)
    for poly in data.polygons:
        poly.use_smooth = smooth
    return data


def place(name, data=None, parent=None, pos=(0, 0, 0)):
    obj = bpy.data.objects.new(name, data)
    scene.collection.objects.link(obj)
    obj.parent = parent
    obj.location = pos
    return obj


def brilliant():
    # Eight crown mains, eight stars, sixteen upper and sixteen lower girdle
    # facets, eight pavilion mains and the table. Keep each facet optically flat.
    verts, faces = [], []

    def row(n, radius, z, offset=0):
        start = len(verts)
        for i in range(n):
            a = (i + offset) * tau / n
            verts.append((radius * cos(a), radius * sin(a), z))
        return [start + i % n for i in range(n + 2)]

    table = row(8, .54, .33)
    star = row(8, .79, .215, .5)
    upper = row(16, 1, .03)
    lower = row(16, 1, -.03)
    base = row(8, .235, -.67, .5)
    tip = len(verts)
    verts.append((0, 0, -.87))
    faces.append(table[:8])
    for i in range(8):
        k = 2 * i
        faces.extend([
            (table[i], star[i], table[i+1]),
            (table[i], star[(i-1) % 8], upper[k], star[i]),
            (star[i], upper[k], upper[k+1]),
            (star[i], upper[k+1], upper[k+2]),
            (base[i], lower[k+1], lower[k]),
            (base[i], lower[k+2], lower[k+1]),
            (tip, base[i], lower[k], base[(i-1) % 8]),
        ])
    for i in range(16):
        faces.append((upper[i], lower[i], lower[i+1], upper[i+1]))
    data = mesh('Round brilliant', verts, faces, diamond)
    # Reflect the studio strips on the pavilion facets below the girdle.
    for color in [(3.2, 3.6, 4), (.012, .05, .09), (.35, .49, .7)]:
        mat = material('Pavilion', (.04, .06, .09), .035)
        bsdf = mat.node_tree.nodes['Principled BSDF']
        bsdf.inputs['Emission Color'].default_value = (*color, 1)
        bsdf.inputs['Emission Strength'].default_value = .86
        data.materials.append(mat)
    for i in range(8):
        for j in range(3):
            data.polygons[5 + 7*i + j].material_index = 1 + (i+j) % 3
    return data


cut = brilliant()


def lathe(name, parent, profile, mat=gold, axis='Y', steps=192):
    # Revolve the band cross section or a setting around its local axis.
    verts, faces = [], []
    n = len(profile)
    for j in range(steps):
        a = j * tau / steps
        for i, (r, h) in enumerate(profile):
            x, z = r * sin(a), r * cos(a)
            verts.append((x, h, z) if axis == 'Y' else (x, -z, h))
            k, l = n*j+i, n*j+(i+1) % n
            faces.append((k, (k+n) % (steps*n), (l+n) % (steps*n), l))
    return place(name, mesh(name, verts, faces, mat, True), parent)


def wire(parent, r, offset, tube, mat, axis='Y'):
    lathe('Bead wire', parent, [(r+tube*cos(i*tau/12), offset+tube*sin(i*tau/12))
                                for i in range(12)], mat, axis)


def bead(parent, pos, radius, mat=gold, height=1):
    key = mat.name + ' bead'
    data = bpy.data.meshes.get(key)
    if not data:
        bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=10)
        sphere = bpy.context.object
        data = sphere.data
        data.name = key
        data.materials.append(mat)
        for poly in data.polygons:
            poly.use_smooth = True
        bpy.data.objects.remove(sphere, do_unlink=True)
    obj = place(key, data, parent, pos)
    obj.scale = (radius, radius, radius * height)
    return obj


def setting(parent, pos, r, angle=0, main=False):
    mount = place('Claw setting', None, parent, pos)
    mount.rotation_euler.y = angle
    mount.scale = (r,) * 3
    stone = place('Brilliant', cut, mount)
    stone.rotation_euler.z = angle * 3 + .435
    if main:
        wire(mount, .95, -.13, .04, white, 'Z')
        wire(mount, .67, -.51, .042, white, 'Z')
    for i in range(6 if main else 4):
        a = i * tau / (6 if main else 4) + pi/4
        radius = .813 if main else .98
        claw = bead(mount, (radius*cos(a), radius*sin(a), -.36 if main else -.24),
                    .104 if main else .155, white, 5.75 if main else 2.6)
        claw.rotation_euler = (0, .43 if main else 0, a)
        if main:
            bead(mount, (.97*cos(a), .97*sin(a), .085), .113, white)


pair = place('Rings')
solitaire = place('Solitaire', None, pair)
lathe('Comfort fit', solitaire, [(.86,-.056), (.87,-.083), (.9,-.096), (.966,-.096),
                                (.999,-.065), (1,.055), (.97,.093), (.89,.096),
                                (.87,.078), (.86,.04)])
for side in (-1, 1):
    wire(solitaire, .949, side*.09, .012, gold)
    for j in range(10):
        angle = side * (.286 + .153*j)
        setting(solitaire, (1.012*sin(angle), 0, 1.012*cos(angle)), .077, angle)
lathe('Basket', solitaire, [(.12,-.06), (.18,-.05), (.24,.135), (.22,.14), (.127,.01)],
      white, 'Z').location.z = .99
setting(solitaire, (0, 0, 1.349), .38, main=True)

if date:
    solitaire.rotation_euler.x = .26
else:
    solitaire.rotation_euler = (Matrix.Rotation(.54, 4, 'Z') @ Matrix.Rotation(.275, 4, 'X')
                               @ Matrix.Rotation(-.30, 4, 'Y')).to_euler()
    solitaire.location = (-.64, 0, .976)
    band = place('Wedding band', None, pair, (.65, -.04, 1.05))
    band.rotation_euler = (-.26, 0, -.67)
    lathe('Domed band', band, [(.89,-.15), (.90,-.185), (.94,-.204), (.99,-.204),
                               (1.027,-.19), (1.04,-.167), (1.04,.167), (1.027,.19),
                               (.99,.204), (.94,.204), (.9,.185), (.89,.15)])
    lathe('Satin inlay', band, [(1.032,-.112), (1.05,-.112), (1.058,-.095),
                                (1.058,.095), (1.05,.112), (1.032,.112)], satin)
    for side in (-1, 1):
        wire(band, 1.038, side*.168, .016, gold)
        wire(band, .986, side*.202, .009, gold)
        for i in range(200):
            a = i*tau/200
            bead(band, (1.04*sin(a), side*.134, 1.04*cos(a)), .016)
    for j in range(9):
        a = (j-4)*.161 + 1.22
        setting(band, (1.062*sin(a), 0, 1.062*cos(a)), .078, a)


def aim(obj, target):
    obj.rotation_euler = (Vector(target) - obj.location).to_track_quat('-Z', 'Y').to_euler()


target = (0, 0, .215 if date else .85)
camera = place('Jeweller camera', bpy.data.cameras.new('Orthographic'), pos=(0, -10, .215 if date else 2.38))
camera.data.type = 'ORTHO'
camera.data.ortho_scale = 2.68 if date else 3.5
aim(camera, target)
scene.camera = camera


def light(pos, w, h, power, color=(1, 1, 1)):
    data = bpy.data.lights.new('Softbox', 'AREA')
    data.shape = 'RECTANGLE'
    data.size = w
    data.size_y = h
    data.energy = power
    data.color = color
    aim(place('Softbox', data, pos=pos), target)


light((-3, -4, 5), 2, 4, 280)
light((4, -2, 3), 1.5, 6, 280, (.77, .87, 1))
light((0, 3, 5), 5, 1.6, 550)
light((4, 3, 1), 2, 4, 320, (1, .67, .33))
light((-4, 2, .6), 1.4, 5, 300, (.65, .82, 1))
light((0, -5, .3), 5, .75, 180)
light((0, -2, -3), 4, 2, 110, (.65, .8, 1))
light((1, 4, -2), 5, 1, 140)
if not date:
    # The lacquered tabletop reflects the underside at the camera angle.
    floor = material('Lacquer', (.12, .16, .27), .095)
    nodes = floor.node_tree.nodes
    links = floor.node_tree.links
    pos = nodes.new('ShaderNodeNewGeometry').outputs['Position']
    scale = nodes.new('ShaderNodeVectorMath')
    scale.operation = 'MULTIPLY'
    scale.inputs[1].default_value = (.60, .247, 0)
    links.new(pos, scale.inputs[0])
    distance = nodes.new('ShaderNodeVectorMath')
    distance.operation = 'LENGTH'
    links.new(scale.outputs[0], distance.inputs[0])
    fade = nodes.new('ShaderNodeMapRange')
    fade.interpolation_type = 'SMOOTHERSTEP'
    fade.inputs['From Min'].default_value = .37
    fade.inputs['From Max'].default_value = .97
    fade.inputs['To Min'].default_value = .55
    fade.inputs['To Max'].default_value = 0
    links.new(distance.outputs['Value'], fade.inputs[0])
    mix = nodes.new('ShaderNodeMixShader')
    links.new(fade.outputs[0], mix.inputs[0])
    links.new(nodes.new('ShaderNodeBsdfTransparent').outputs[0], mix.inputs[1])
    links.new(nodes['Principled BSDF'].outputs[0], mix.inputs[2])
    links.new(mix.outputs[0], nodes['Material Output'].inputs[0])
    bpy.ops.mesh.primitive_plane_add(size=8)
    bpy.context.object.data.materials.append(floor)

scene.render.filepath = str(Path(out).resolve() / (view + '.png'))
if not date:
    bpy.ops.wm.save_as_mainfile(filepath=str(Path(out).resolve() / 'rings.blend'), compress=True)
bpy.ops.render.render(write_still=True)
