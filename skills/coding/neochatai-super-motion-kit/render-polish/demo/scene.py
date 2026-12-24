"""Demo: a little house on a country road, with the in-scene passes switched on one by one.

    blender -b --factory-startup --python scene.py -- --upto 15 --out after.png
    blender -b --factory-startup --python scene.py -- --upto 0  --out before.png
    blender -b --factory-startup --python scene.py -- --upto 15 --anim frames/ --frames 90

--upto N applies passes 1..N (11-13, 16, 17 are lens passes: see finish_lens.py).
Everything is built in code; nothing is downloaded.
"""
import argparse
import json
import math
import os
import random
import sys

import bpy
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
import polish as P  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument('--upto', type=int, default=17)
ap.add_argument('--out')
ap.add_argument('--anim')
ap.add_argument('--frames', type=int, default=90)
ap.add_argument('--res', default='1080x1920')
ap.add_argument('--samples', type=int, default=48)
ap.add_argument('--blend')
args = ap.parse_args(sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else [])
ON = lambda n: args.upto >= n
rng = random.Random(21)

bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.render.engine = 'BLENDER_EEVEE'
scene.eevee.taa_render_samples = args.samples
W, H = (int(v) for v in args.res.split('x'))
scene.render.resolution_x, scene.render.resolution_y = W, H
scene.render.fps = 30
scene.frame_start, scene.frame_end = 1, args.frames


def material(name, rgb, rough=0.85):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*rgb, 1)
    b.inputs['Roughness'].default_value = rough
    return m


def mesh(name, verts, faces, mat, smooth=False):
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], faces)
    me.materials.append(mat)
    for p in me.polygons:
        p.use_smooth = smooth
    o = bpy.data.objects.new(name, me)
    scene.collection.objects.link(o)
    return o


def box(name, size, loc, mat, turn=0.0, bevel=0.015):
    x, y, z = (s / 2 for s in size)
    v = [(a * x, b * y, c * z) for c in (-1, 1) for b in (-1, 1) for a in (-1, 1)]
    f = [(0, 2, 3, 1), (4, 5, 7, 6), (0, 1, 5, 4), (2, 6, 7, 3), (0, 4, 6, 2), (1, 3, 7, 5)]
    o = mesh(name, v, f, mat)
    o.location, o.rotation_euler.z = loc, turn
    if bevel and min(size) > bevel * 3:
        b = o.modifiers.new('bevel', 'BEVEL')
        b.width, b.segments = bevel, 2
    return o


def rod(name, a, b, radius, mat, seg=10):
    a, b = Vector(a), Vector(b)
    d = b - a
    u = d.orthogonal().normalized()
    w = d.normalized().cross(u)
    ring = [u * math.cos(t) * radius + w * math.sin(t) * radius for t in (i * math.tau / seg for i in range(seg))]
    v = [a + r for r in ring] + [b + r * 0.8 for r in ring]
    f = [(i, (i + 1) % seg, (i + 1) % seg + seg, i + seg) for i in range(seg)]
    return mesh(name, v, f, mat)


# ------------------------------------------------------------ colours
soil = material('soil', (0.12, 0.17, 0.025))
asphalt = material('asphalt', (0.055, 0.055, 0.06), 0.8)
paint = material('paint', (0.72, 0.48, 0.02), 0.6)
verge = material('verge', (0.19, 0.13, 0.065))
wall = material('wall', (0.78, 0.72, 0.6), 0.8)
roof = material('roof', (0.30, 0.045, 0.025), 0.6)
trim = material('trim', (0.86, 0.84, 0.78), 0.5)
door = material('door', (0.02, 0.09, 0.16), 0.45)
pane = material('pane', (0.25, 0.37, 0.42), 0.35)
room = material('room', (0.16, 0.09, 0.05))
lamp = material('lamp', (1.0, 0.62, 0.25))
wood = material('wood', (0.13, 0.065, 0.025))
sign = material('sign', (0.82, 0.8, 0.74), 0.45)
red = material('red', (0.45, 0.012, 0.008), 0.4)
hill = material('hill', (0.035, 0.11, 0.02))
cone_green = material('cone', (0.17, 0.27, 0.025))
lb = lamp.node_tree.nodes['Principled BSDF']
lb.inputs['Emission Color'].default_value = (1.0, 0.55, 0.2, 1)
lb.inputs['Emission Strength'].default_value = 2.2

# ------------------------------------------------------------ ground and road
mesh('ground', [(-90, -20, 0), (90, -20, 0), (90, 140, 0), (-90, 140, 0)], [(0, 1, 2, 3)], soil)
ROAD_X, ROAD_W = -1.9, 3.3
road = mesh('road', [(ROAD_X - ROAD_W / 2, -12, 0.012), (ROAD_X + ROAD_W / 2, -12, 0.012),
                     (ROAD_X + ROAD_W / 2, 14, 0.012), (ROAD_X - ROAD_W / 2, 14, 0.012)], [(0, 1, 2, 3)], asphalt)
mesh('road_far', [(ROAD_X - ROAD_W / 2, 14, 0.012), (ROAD_X + ROAD_W / 2, 14, 0.012),
                  (ROAD_X + ROAD_W / 2, 130, 0.012), (ROAD_X - ROAD_W / 2, 130, 0.012)], [(0, 1, 2, 3)], asphalt)
for side in (-0.07, 0.07):
    box(f'line{side}', (0.055, 142, 0.004), (ROAD_X + side, 59, 0.019), paint, bevel=0)
for x0, x1 in ((ROAD_X - ROAD_W / 2 - 0.35, ROAD_X - ROAD_W / 2), (ROAD_X + ROAD_W / 2, ROAD_X + ROAD_W / 2 + 0.35)):
    mesh('verge', [(x0, -12, 0.006), (x1, -12, 0.006), (x1, 130, 0.006), (x0, 130, 0.006)], [(0, 1, 2, 3)], verge)
mesh('path', [(0.15, -0.9, 0.009), (0.95, -1.1, 0.009), (2.85, 4.3, 0.009), (2.05, 4.45, 0.009)], [(0, 1, 2, 3)], verge)

# ------------------------------------------------------------ the house
HX, HY, TURN = 2.55, 5.2, math.radians(-16)


def at(x, y, z):
    c, s = math.cos(TURN), math.sin(TURN)
    return (HX + x * c - y * s, HY + x * s + y * c, z)


WW, DD, HH, T = 2.5, 2.2, 2.0, 0.1
front = -DD / 2
for part, size, loc in (
        ('back', (WW, T, HH), (0, DD / 2, HH / 2)),
        ('left', (T, DD, HH), (-WW / 2, 0, HH / 2)),
        ('right', (T, DD, HH), (WW / 2, 0, HH / 2)),
        ('sill', (WW, T, 0.75), (0, front, 0.375)),
        ('head', (WW, T, 0.45), (0, front, HH - 0.225)),
        ('pier_l', (0.2, T, 0.8), (-WW / 2 + 0.1, front, 1.15)),
        ('pier_m', (0.52, T, 0.8), (0.04, front, 1.15)),
        ('pier_r', (0.2, T, 0.8), (WW / 2 - 0.1, front, 1.15)),
        ('floor', (WW, DD, 0.08), (0, 0, 0.04))):
    box(part, size, at(*loc), wall, TURN, bevel=0.008)
box('inside_back', (WW - 0.2, 0.04, HH - 0.2), at(0, DD / 2 - 0.12, HH / 2), room, TURN)
windows = ((-0.63, 0.82), (0.68, 0.72))
for wx, ww in windows:
    box('glass', (ww - 0.04, 0.02, 0.76), at(wx, front, 1.15), pane, TURN, bevel=0)
    for bar, size, dx, dz in (('t', (ww + 0.08, 0.14, 0.06), 0, 0.42), ('b', (ww + 0.14, 0.18, 0.07), 0, -0.42),
                              ('l', (0.06, 0.14, 0.9), -ww / 2, 0), ('r', (0.06, 0.14, 0.9), ww / 2, 0),
                              ('c', (0.035, 0.12, 0.82), 0, 0), ('h', (ww, 0.12, 0.035), 0, 0.08)):
        box('frame_' + bar, size, at(wx + dx, front - 0.02, 1.15 + dz), trim, TURN)
    box('table', (0.45, 0.4, 0.62), at(wx, -0.2, 0.39), room, TURN)
    box('lampshade', (0.16, 0.16, 0.2), at(wx + 0.05, -0.2, 0.84), lamp, TURN)
    box('picture', (0.45, 0.03, 0.32), at(wx - 0.1, DD / 2 - 0.16, 1.35), red, TURN)
box('door', (0.46, 0.08, 1.35), at(0.04, front - 0.05, 0.68), door, TURN)
box('knob', (0.045, 0.05, 0.045), at(0.18, front - 0.11, 0.68), paint, TURN)
rz, ov = 1.05, 0.22
ridge = [at(x, 0, HH + rz) for x in (-WW / 2 - ov, WW / 2 + ov)]
eave_f = [at(x, front - ov, HH - 0.08) for x in (-WW / 2 - ov, WW / 2 + ov)]
eave_b = [at(x, -front + ov, HH - 0.08) for x in (-WW / 2 - ov, WW / 2 + ov)]
mesh('roof_front', [eave_f[0], eave_f[1], ridge[1], ridge[0]], [(0, 1, 2, 3)], roof)
mesh('roof_back', [ridge[0], ridge[1], eave_b[1], eave_b[0]], [(0, 1, 2, 3)], roof)
for x in (-WW / 2, WW / 2):
    mesh('gable', [at(x, front, HH), at(x, -front, HH), at(x, 0, HH + rz - 0.03)], [(0, 1, 2)], wall)
for i in range(1, 7):  # roof courses
    t = i / 7
    a = Vector(eave_f[0]).lerp(Vector(ridge[0]), t)
    b = Vector(eave_f[1]).lerp(Vector(ridge[1]), t)
    rod('course', a + Vector((0, 0, 0.012)), b + Vector((0, 0, 0.012)), 0.016, roof, 6)
box('chimney', (0.28, 0.28, 0.8), at(0.75, 0.35, HH + rz - 0.15), roof, TURN)

# ------------------------------------------------------------ sign, mailbox, fence, poles
SIGN = Vector((0.68, 0.55, 0))
rod('sign_post', SIGN + Vector((-0.34, 0, 0)), SIGN + Vector((-0.34, 0, 1.28)), 0.03, wood)
rod('sign_arm', SIGN + Vector((-0.38, 0, 1.22)), SIGN + Vector((0.36, 0, 1.22)), 0.022, wood)
plate = box('sign_plate', (0.62, 0.035, 0.44), SIGN + Vector((0.02, 0, 0.93)), sign)
box('sign_band', (0.62, 0.04, 0.09), SIGN + Vector((0.02, 0, 1.105)), red)
curve = bpy.data.curves.new('forsale', 'FONT')
curve.body, curve.align_x, curve.align_y, curve.size = 'FOR\nSALE', 'CENTER', 'CENTER', 0.15
curve.space_line, curve.offset = 0.92, 0.0028
curve.materials.append(red)
txt = bpy.data.objects.new('forsale', curve)
txt.location, txt.rotation_euler = SIGN + Vector((0.02, -0.024, 0.90)), (math.pi / 2, 0, 0)
scene.collection.objects.link(txt)
MAIL = Vector((0.12, -1.2, 0))
rod('mail_post', MAIL, MAIL + Vector((0, 0, 0.72)), 0.035, wood)
box('mail_box', (0.2, 0.34, 0.18), MAIL + Vector((0, 0, 0.81)), red, bevel=0.055)
box('mail_flag', (0.015, 0.1, 0.06), MAIL + Vector((0.115, 0.06, 0.9)), paint, bevel=0)
for i in range(16):
    y = 1.0 + i * 1.15
    rod('fence_post', (4.7, y, 0), (4.7, y, 0.75), 0.04, wood, 6)
    if i:
        for z in (0.38, 0.62):
            rod('rail', (4.7, y - 1.15, z), (4.7, y, z), 0.022, wood, 6)
for i in range(9):
    y = 6 + i * 9.0
    rod('pole', (-4.6, y, 0), (-4.6, y, 4.6), 0.085, wood)
    rod('cross', (-5.15, y, 4.3), (-4.05, y, 4.3), 0.045, wood, 6)
    if i:
        for x in (-5.05, -4.15):
            rod('wire', (x, y - 9, 4.34), (x, y, 4.34), 0.008, asphalt, 4)

# ------------------------------------------------------------ hills
for k, (cx, cy, rx, rz_) in enumerate(((-38, 105, 42, 11), (22, 118, 46, 14), (-4, 135, 60, 9), (55, 90, 30, 9))):
    seg, rings = 26, 7
    v = [(cx + math.cos(a * math.tau / seg) * rx * math.cos(r / rings * math.pi / 2),
          cy + math.sin(a * math.tau / seg) * rx * 0.45 * math.cos(r / rings * math.pi / 2),
          rz_ * math.sin(r / rings * math.pi / 2) - 0.2) for r in range(rings + 1) for a in range(seg)]
    f = [(r * seg + a, r * seg + (a + 1) % seg, (r + 1) * seg + (a + 1) % seg, (r + 1) * seg + a)
         for r in range(rings) for a in range(seg)]
    mesh(f'hill{k}', v, f, hill, smooth=True)

# ------------------------------------------------------------ 3 + 4: trees
TREES = (((4.5, 8.4, 0), 1.3), ((-6.4, 19.0, 0), 1.3), ((8.5, 26.0, 0), 1.4))
leaf_mats = []
for n, ((tx, ty, _), s) in enumerate(TREES):
    rod('trunk', (tx, ty, 0), (tx, ty, 2.3 * s), 0.19 * s, wood)
    if ON(3):
        _, mats = P.leaf_crown((tx, ty, 3.0 * s), (1.7 * s, 1.7 * s, 1.5 * s), count=6500, size=0.11 * s, seed=11 + n)
        leaf_mats += mats
    else:
        import bmesh
        for dx, dz, r in ((0, 0, 1.3), (-0.9, -0.35, 0.95), (0.85, -0.2, 1.0), (0.1, 0.85, 0.85)):
            bm = bmesh.new()
            bmesh.ops.create_icosphere(bm, subdivisions=1, radius=r * s)
            me = bpy.data.meshes.new('blob')
            bm.to_mesh(me)
            bm.free()
            me.materials.append(cone_green)
            o = bpy.data.objects.new('blob', me)
            o.location = (tx + dx * s, ty, (3.0 + dz) * s)
            scene.collection.objects.link(o)


# ------------------------------------------------------------ 2 + 4: grass
def clear(x, y):
    if abs(x - ROAD_X) < ROAD_W / 2 + 0.3:
        return False
    lx, ly = x - HX, y - HY
    c, s = math.cos(-TURN), math.sin(-TURN)
    if abs(lx * c - ly * s) < WW / 2 + 0.12 and abs(lx * s + ly * c) < DD / 2 + 0.12:
        return False
    if -1.1 < y < 4.4:  # the dirt path
        px = 0.55 + (y + 1.0) / 5.4 * 1.9
        if abs(x - px) < 0.34:
            return False
    return True


def points(n, x0, x1, y0, y1):
    out = []
    while len(out) < n:
        x, y = rng.uniform(x0, x1), rng.uniform(y0, y1)
        if clear(x, y):
            out.append((x, y, 0))
    return out


grass_mat = None
if ON(2):
    clumps, grass_mat = P.grass_clumps()
    near = points(4200, -0.3, 6.0, -5.5, 3.0) + points(2200, -7.0, -3.5, -5.5, 6.0)
    P.scatter(clumps, near, scale=(0.45, 1.05), name='grass_near')
    mid = points(5200, -16, 16, 3.0, 20)
    P.scatter(clumps, mid, scale=(0.6, 1.25), seed=17, name='grass_mid')
    P.scatter(clumps, points(5000, -30, 30, 20, 55), scale=(1.0, 2.0), seed=27, name='grass_far')
else:
    for x, y, _ in points(420, -9, 9, -4.5, 16):
        rod('cone', (x, y, 0), (x, y, 0.001), 0.001, cone_green)
        r, h = rng.uniform(0.09, 0.2), rng.uniform(0.2, 0.55)
        v = [(x + r * math.cos(a), y + r * math.sin(a), 0) for a in (0, 1.57, 3.14, 4.71)] + [(x, y, h)]
        mesh('cone', v, [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)], cone_green)
if ON(4):
    for m in leaf_mats:
        P.translucency(m, amount=0.55, tint=(0.45, 0.62, 0.05))
    if grass_mat:
        P.translucency(grass_mat, amount=0.4, tint=(0.62, 0.45, 0.09))

# ------------------------------------------------------------ 1, 5, 6
if ON(1):
    P.crack(road, cuts=300, depth=0.009)
if ON(5):
    for m, amt in ((red, 0.4), (sign, 0.1), (trim, 0.24), (door, 0.2), (wall, 0.18), (roof, 0.3), (wood, 0.2)):
        P.weather(m, amount=amt, climb=1.1)
if ON(6):
    P.real_glass(pane)

# ------------------------------------------------------------ light and sky
AZ, EL = math.radians(-2.0), math.radians(19.0)  # where the sun sits, seen from the camera
sun_dir = Vector((math.sin(AZ) * math.cos(EL), math.cos(AZ) * math.cos(EL), math.sin(EL)))


def sun_light(name, direction, energy, colour, shadow=True):
    l = bpy.data.lights.new(name, 'SUN')
    l.energy, l.color, l.angle, l.use_shadow = energy, colour, 0.0, shadow
    o = bpy.data.objects.new(name, l)
    o.rotation_euler = direction.to_track_quat('Z', 'Y').to_euler()
    scene.collection.objects.link(o)
    return o


key = sun_light('sun', Vector((-0.62, 0.30, 0.50)).normalized(), 3.6, (1.0, 0.82, 0.58))
sun_light('fill', Vector((0.25, -1.0, 0.45)).normalized(), 1.1, (0.82, 0.88, 1.0), shadow=False)
if ON(7):
    P.soft_shadows(key, angle_deg=4.0)

TOP, HORIZON = (0.11, 0.27, 0.6), (0.66, 0.68, 0.7)
if ON(8):
    P.sky(TOP, (0.82, 0.72, 0.58), cover=0.55, strength=0.9, sun=sun_dir)
else:
    P.sky(TOP, HORIZON)

# ------------------------------------------------------------ camera
cam = bpy.data.cameras.new('cam')
cam.sensor_fit, cam.sensor_height, cam.lens = 'VERTICAL', 36, 36
co = bpy.data.objects.new('cam', cam)
scene.collection.objects.link(co)
scene.camera = co
aim = bpy.data.objects.new('aim', None)
scene.collection.objects.link(aim)
tc = co.constraints.new('TRACK_TO')
tc.target, tc.track_axis, tc.up_axis = aim, 'TRACK_NEGATIVE_Z', 'UP_Y'
for f, pos, look in ((1, (-0.55, -7.4, 1.55), (0.85, 3.0, 1.75)),
                     (args.frames, (-0.15, -5.6, 1.45), (1.05, 3.2, 1.62))):
    co.location, aim.location = pos, look
    co.keyframe_insert('location', frame=f)
    aim.keyframe_insert('location', frame=f)

if ON(9):
    P.haze((0.62, 0.55, 0.45), start=14.0, end=140.0, most=0.68)
if ON(10):
    focus = bpy.data.objects.new('focus', None)
    focus.location = SIGN + Vector((0, 0, 0.95))
    scene.collection.objects.link(focus)
    P.depth_of_field(co, focus, fstop=0.7)
if ON(14):
    P.motion_blur(0.5)
if ON(15):
    P.pollen((-1.6, -5.0, 0.25), (2.8, 2.5, 2.4), count=110, size=0.004, frames=(1, args.frames))

scene.view_settings.view_transform = 'AgX' if args.upto > 0 else 'Standard'
if args.upto > 0:
    scene.view_settings.look = 'AgX - Medium High Contrast'
    scene.view_settings.exposure = 0.25


# ------------------------------------------------------------ render
def sun_in_frame():
    p = co.matrix_world.translation + sun_dir * 1000
    v = world_to_camera_view(scene, co, p)
    return [round(v.x, 4), round(1 - v.y, 4)]


if args.blend:
    bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(args.blend))
scene.render.image_settings.file_format = 'PNG'
if args.anim:
    folder = os.path.abspath(args.anim)
    os.makedirs(folder, exist_ok=True)
    track = {}
    for f in range(1, args.frames + 1):
        scene.frame_set(f)
        bpy.context.view_layer.update()
        track[f'{f:04d}'] = sun_in_frame()
        scene.render.filepath = os.path.join(folder, f'{f:04d}.png')
        bpy.ops.render.render(write_still=True)
    with open(os.path.join(folder, 'sun.json'), 'w') as fh:
        json.dump(track, fh)
else:
    scene.frame_set(args.frames // 2)
    bpy.context.view_layer.update()
    scene.render.filepath = os.path.abspath(args.out or 'still.png')
    bpy.ops.render.render(write_still=True)
    print('SUN', *sun_in_frame())
