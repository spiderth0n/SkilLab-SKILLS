"""render-polish: the in-scene passes (Blender 5.x, Eevee).

Import inside Blender:
    import sys; sys.path.insert(0, r"<skill>/scripts"); import polish as P

Each function is one upgrade and can be used on its own. Numbers match SKILL.md.
Lens passes (bloom, halation, flare, grade, grain) live in finish_lens.py.
"""
import math
import random

import bpy
from mathutils import Vector


# ---------------------------------------------------------------- helpers
def _nodes(mat):
    mat.use_nodes = True
    nt = mat.node_tree
    out = next(n for n in nt.nodes if n.type == 'OUTPUT_MATERIAL' and n.is_active_output)
    return nt, nt.nodes.get('Principled BSDF'), out


def _new(nt, kind, **inputs):
    n = nt.nodes.new(kind)
    for k, v in inputs.items():
        n.inputs[k.replace('_', ' ')].default_value = v
    return n


def _math(nt, op, a, b=None, clamp=False):
    n = nt.nodes.new('ShaderNodeMath')
    n.operation, n.use_clamp = op, clamp
    for i, v in enumerate((a, b)):
        if v is None:
            continue
        if isinstance(v, (int, float)):
            n.inputs[i].default_value = v
        else:
            nt.links.new(v, n.inputs[i])
    return n.outputs[0]


def _range(nt, value, a, b, c=0.0, d=1.0):
    n = _new(nt, 'ShaderNodeMapRange', From_Min=a, From_Max=b, To_Min=c, To_Max=d)
    n.interpolation_type = 'SMOOTHSTEP'
    nt.links.new(value, n.inputs['Value'])
    return n.outputs['Result']


def _mix_rgb(nt, fac, a, b, blend='MIX'):
    n = nt.nodes.new('ShaderNodeMix')
    n.data_type, n.blend_type = 'RGBA', blend
    rgba = [i for i in n.inputs if i.type == 'RGBA']
    for sock, v in ((n.inputs[0], fac), (rgba[0], a), (rgba[1], b)):
        if isinstance(v, (int, float, tuple, list)):
            sock.default_value = v
        else:
            nt.links.new(v, sock)
    return next(o for o in n.outputs if o.type == 'RGBA')


def _base_colour(nt, bsdf):
    """Whatever currently feeds Base Color, as a socket or a tuple."""
    s = bsdf.inputs['Base Color']
    return s.links[0].from_socket if s.links else tuple(s.default_value)


# ---------------------------------------------------------------- 1 displacement
def crack(obj, scale=1.1, width=0.022, depth=0.035, coverage=0.55, cuts=260):
    """Cracks that really move the surface. Works on a flat mesh such as a road."""
    mat = obj.active_material
    nt, bsdf, out = _nodes(mat)
    import bmesh
    bm = bmesh.new()
    bm.from_mesh(obj.data)
    bmesh.ops.subdivide_edges(bm, edges=bm.edges[:], cuts=cuts, use_grid_fill=True)
    bm.to_mesh(obj.data)
    bm.free()

    pos = _new(nt, 'ShaderNodeNewGeometry').outputs['Position']
    wob = _new(nt, 'ShaderNodeTexNoise', Scale=2.6, Detail=5.0)
    nt.links.new(pos, wob.inputs['Vector'])
    bend = nt.nodes.new('ShaderNodeVectorMath')
    bend.operation = 'MULTIPLY_ADD'
    nt.links.new(wob.outputs['Color'], bend.inputs[0])
    bend.inputs[1].default_value = (0.55, 0.55, 0.0)
    nt.links.new(pos, bend.inputs[2])
    vor = _new(nt, 'ShaderNodeTexVoronoi', Scale=scale)
    vor.feature = 'DISTANCE_TO_EDGE'
    nt.links.new(bend.outputs[0], vor.inputs['Vector'])
    line = _range(nt, vor.outputs['Distance'], 0.0, width, 1.0, 0.0)
    patch = _new(nt, 'ShaderNodeTexNoise', Scale=0.33, Detail=2.0)
    nt.links.new(pos, patch.inputs['Vector'])
    gate = _range(nt, patch.outputs['Fac'], 1.0 - coverage - 0.05, 1.0 - coverage + 0.1)
    mask = _math(nt, 'MULTIPLY', line, gate, clamp=True)

    col = _mix_rgb(nt, mask, _base_colour(nt, bsdf), (0.008, 0.007, 0.006, 1.0))
    nt.links.new(col, bsdf.inputs['Base Color'])
    disp = _new(nt, 'ShaderNodeDisplacement', Midlevel=0.0, Scale=depth)
    nt.links.new(_math(nt, 'MULTIPLY', mask, -1.0), disp.inputs['Height'])
    nt.links.new(disp.outputs['Displacement'], out.inputs['Displacement'])
    mat.displacement_method = 'BOTH'


# ---------------------------------------------------------------- 2 scattering
def grass_clumps(colours=((0.19, 0.11, 0.02), (0.55, 0.36, 0.07)), variants=5,
                 blades=26, height=0.42, seed=3):
    """A hidden collection of blade clumps to scatter. Returns (collection, material)."""
    rng = random.Random(seed)
    mat = bpy.data.materials.new('grass_blades')
    nt, bsdf, _ = _nodes(mat)
    z = nt.nodes.new('ShaderNodeSeparateXYZ')
    nt.links.new(_new(nt, 'ShaderNodeTexCoord').outputs['Object'], z.inputs[0])
    up = _range(nt, z.outputs['Z'], 0.0, height * 0.9)
    nt.links.new(_mix_rgb(nt, up, (*colours[0], 1), (*colours[1], 1)), bsdf.inputs['Base Color'])
    bsdf.inputs['Roughness'].default_value = 0.75
    coll = bpy.data.collections.new('grass_clumps')
    for v in range(variants):
        verts, faces = [], []
        for _ in range(blades):
            a, r = rng.uniform(0, math.tau), rng.uniform(0, 0.11)
            base = Vector((math.cos(a) * r, math.sin(a) * r, 0))
            lean = Vector((math.cos(a), math.sin(a), 0)) * rng.uniform(0.03, 0.2)
            h, w = height * rng.uniform(0.55, 1.25), rng.uniform(0.003, 0.007)
            side = Vector((-math.sin(a), math.cos(a), 0)) * w
            i = len(verts)
            for step, t in enumerate((0.0, 0.4, 0.75)):
                mid = base + lean * (t * t) + Vector((0, 0, h * t))
                k = 1.0 - t * 0.75
                verts += [mid - side * k, mid + side * k]
                if step:
                    faces.append((i + step * 2 - 2, i + step * 2 - 1, i + step * 2 + 1, i + step * 2))
            verts.append(base + lean + Vector((0, 0, h * 0.97)))
            faces.append((i + 4, i + 5, i + 6))
        me = bpy.data.meshes.new(f'clump{v}')
        me.from_pydata(verts, [], faces)
        me.materials.append(mat)
        coll.objects.link(bpy.data.objects.new(f'clump{v}', me))
    return coll, mat


def scatter(collection, points, scale=(0.6, 1.35), tilt=0.16, seed=7, name='scatter'):
    """Instance a random member of `collection` on every point, at a random turn, lean and size."""
    me = bpy.data.meshes.new(name)
    me.from_pydata([tuple(p) for p in points], [], [])
    obj = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(obj)
    g = bpy.data.node_groups.new(name, 'GeometryNodeTree')
    g.interface.new_socket('Geometry', in_out='INPUT', socket_type='NodeSocketGeometry')
    g.interface.new_socket('Geometry', in_out='OUTPUT', socket_type='NodeSocketGeometry')
    n = g.nodes
    gin, gout = n.new('NodeGroupInput'), n.new('NodeGroupOutput')
    info = n.new('GeometryNodeCollectionInfo')
    info.inputs['Collection'].default_value = collection
    info.inputs['Separate Children'].default_value = True
    info.inputs['Reset Children'].default_value = True
    inst = n.new('GeometryNodeInstanceOnPoints')
    inst.inputs['Pick Instance'].default_value = True

    def rand(kind, lo, hi, s):
        r = n.new('FunctionNodeRandomValue')
        r.data_type = kind
        ins = [i for i in r.inputs if i.enabled]
        ins[0].default_value, ins[1].default_value = lo, hi
        r.inputs['Seed'].default_value = s
        return next(o for o in r.outputs if o.enabled)

    g.links.new(gin.outputs[0], inst.inputs['Points'])
    g.links.new(info.outputs[0], inst.inputs['Instance'])
    rot = n.new('FunctionNodeEulerToRotation')
    g.links.new(rand('FLOAT_VECTOR', (-tilt, -tilt, 0.0), (tilt, tilt, math.tau), seed), rot.inputs[0])
    g.links.new(rot.outputs[0], inst.inputs['Rotation'])
    size = rand('FLOAT', scale[0], scale[1], seed + 1)
    g.links.new(size, inst.inputs['Scale'])
    g.links.new(inst.outputs[0], gout.inputs[0])
    mod = obj.modifiers.new('scatter', 'NODES')
    mod.node_group = g
    return obj


# ---------------------------------------------------------------- 3 leaf cards
def leaf_crown(centre, radius=(1.6, 1.6, 1.4), count=5200, size=0.11,
               colours=((0.045, 0.12, 0.012), (0.09, 0.21, 0.02), (0.2, 0.3, 0.035)), seed=11):
    """A tree crown made of thousands of small flat leaves. Returns (object, materials)."""
    rng = random.Random(seed)
    verts, faces, slot = [], [], []
    shape = ((0, -1.0), (0.42, -0.35), (0.36, 0.45), (0, 1.0), (-0.36, 0.45), (-0.42, -0.35))
    lumps = [(Vector((rng.uniform(-.55, .55), rng.uniform(-.55, .55), rng.uniform(-.45, .55))),
              rng.uniform(.45, .7)) for _ in range(11)]
    for _ in range(count):
        off, r = rng.choice(lumps)
        d = Vector((rng.gauss(0, 1), rng.gauss(0, 1), rng.gauss(0, 1))).normalized()
        p = off + d * r * rng.uniform(0.72, 1.05)
        p = Vector((p.x * radius[0], p.y * radius[1], p.z * radius[2])) + Vector(centre)
        u = Vector((rng.gauss(0, 1), rng.gauss(0, 1), rng.gauss(0, 1))).normalized()
        v = u.orthogonal().normalized()
        s = size * rng.uniform(0.7, 1.3)
        i = len(verts)
        verts += [p + v * x * s * 0.8 + u * y * s for x, y in shape]
        faces.append(tuple(range(i, i + len(shape))))
        slot.append(rng.randrange(len(colours)))
    me = bpy.data.meshes.new('leaves')
    me.from_pydata(verts, [], faces)
    mats = []
    for k, c in enumerate(colours):
        m = bpy.data.materials.new(f'leaf{k}')
        _, bsdf, _ = _nodes(m)
        bsdf.inputs['Base Color'].default_value = (*c, 1)
        bsdf.inputs['Roughness'].default_value = 0.6
        me.materials.append(m)
        mats.append(m)
    me.polygons.foreach_set('material_index', slot)
    obj = bpy.data.objects.new('crown', me)
    bpy.context.scene.collection.objects.link(obj)
    return obj, mats


# ---------------------------------------------------------------- 4 translucency
def translucency(mat, amount=0.45, tint=(0.55, 0.62, 0.08)):
    """Sunlight passes through thin things (leaves, grass, petals, paper)."""
    nt, bsdf, out = _nodes(mat)
    surf = out.inputs['Surface'].links[0].from_socket
    tr = _new(nt, 'ShaderNodeBsdfTranslucent')
    tr.inputs['Color'].default_value = (*tint, 1)
    add = nt.nodes.new('ShaderNodeAddShader')
    scale = _new(nt, 'ShaderNodeMixShader')
    scale.inputs[0].default_value = amount
    black = nt.nodes.new('ShaderNodeBsdfTransparent')
    black.inputs['Color'].default_value = (0, 0, 0, 1)
    nt.links.new(black.outputs[0], scale.inputs[1])
    nt.links.new(tr.outputs[0], scale.inputs[2])
    nt.links.new(surf, add.inputs[0])
    nt.links.new(scale.outputs[0], add.inputs[1])
    nt.links.new(add.outputs[0], out.inputs['Surface'])


# ---------------------------------------------------------------- 5 weathering
def weather(mat, amount=0.5, rust=(0.085, 0.032, 0.008), base_z=0.0, climb=0.9, scale=8.0):
    """Wear that starts where paint fails first: low down, in crevices, in patches."""
    nt, bsdf, _ = _nodes(mat)
    geo = _new(nt, 'ShaderNodeNewGeometry')
    z = nt.nodes.new('ShaderNodeSeparateXYZ')
    nt.links.new(geo.outputs['Position'], z.inputs[0])
    low = _range(nt, z.outputs['Z'], base_z, base_z + climb, 1.0, 0.0)
    ao = _new(nt, 'ShaderNodeAmbientOcclusion', Distance=0.25)
    crevice = _math(nt, 'SUBTRACT', 1.0, ao.outputs['AO'])
    where = _math(nt, 'ADD', _math(nt, 'MULTIPLY', low, 0.75), _math(nt, 'MULTIPLY', crevice, 1.4), clamp=True)
    spots = _new(nt, 'ShaderNodeTexNoise', Scale=scale, Detail=9.0, Roughness=0.72)
    nt.links.new(geo.outputs['Position'], spots.inputs['Vector'])
    patch = _range(nt, spots.outputs['Fac'], 0.49, 0.55)
    mask = _math(nt, 'MULTIPLY', _math(nt, 'MULTIPLY', patch, _math(nt, 'ADD', where, 0.4)), amount * 2.4, clamp=True)
    grime = _range(nt, spots.outputs['Fac'], 0.3, 0.7, 0.78, 1.08)
    worn = _mix_rgb(nt, 1.0, _base_colour(nt, bsdf), grime, blend='MULTIPLY')
    nt.links.new(_mix_rgb(nt, mask, worn, (*rust, 1)), bsdf.inputs['Base Color'])
    nt.links.new(_math(nt, 'ADD', mask, bsdf.inputs['Roughness'].default_value, clamp=True), bsdf.inputs['Roughness'])


# ---------------------------------------------------------------- 6 real glass
def real_glass(mat, tint=(0.82, 0.92, 0.95), roughness=0.03):
    """Window glass you can see through, reflecting more at a glancing angle."""
    nt, bsdf, out = _nodes(mat)
    for s in ('Base Color', 'Roughness'):
        for l in list(bsdf.inputs[s].links):
            nt.links.remove(l)
    bsdf.inputs['Base Color'].default_value = (*tint, 1)
    bsdf.inputs['Roughness'].default_value = roughness
    bsdf.inputs['Transmission Weight'].default_value = 1.0
    bsdf.inputs['IOR'].default_value = 1.5
    if 'Thin Wall' in bsdf.inputs:
        bsdf.inputs['Thin Wall'].default_value = True
    mat.use_raytrace_refraction = True
    mat.use_transparent_shadow = True
    ee = bpy.context.scene.eevee
    ee.use_raytracing = True


# ---------------------------------------------------------------- 7 soft shadows
def soft_shadows(sun_obj, angle_deg=3.5):
    """A real sun has a size, so shadow edges blur with distance and objects sit on the ground."""
    sun = sun_obj.data
    sun.angle = math.radians(angle_deg)
    sun.use_shadow_jitter = True
    ee = bpy.context.scene.eevee
    ee.use_shadows = True
    ee.shadow_ray_count = 3
    ee.shadow_step_count = 10
    ee.use_raytracing = True


# ---------------------------------------------------------------- 8 clouds
def sky(top, horizon, cover=0.0, strength=1.0, seed=2.0, cloud=(1.0, 0.95, 0.88), sun=None):
    """Gradient sky; cover > 0 adds wispy clouds; sun=(x, y, z) draws the sun and its halo,
    which is what bloom, halation and flare react to."""
    w = bpy.context.scene.world or bpy.data.worlds.new('w')
    bpy.context.scene.world = w
    w.use_nodes = True
    nt = w.node_tree
    nt.nodes.clear()
    out, bg = nt.nodes.new('ShaderNodeOutputWorld'), nt.nodes.new('ShaderNodeBackground')
    d = nt.nodes.new('ShaderNodeTexCoord').outputs['Generated']
    xyz = nt.nodes.new('ShaderNodeSeparateXYZ')
    nt.links.new(d, xyz.inputs[0])
    col = _mix_rgb(nt, _range(nt, xyz.outputs['Z'], 0.0, 0.45), (*horizon, 1), (*top, 1))
    if cover > 0:
        denom = _math(nt, 'ADD', xyz.outputs['Z'], 0.12)
        plane = nt.nodes.new('ShaderNodeCombineXYZ')
        nt.links.new(_math(nt, 'MULTIPLY', _math(nt, 'DIVIDE', xyz.outputs['X'], denom), 0.55), plane.inputs['X'])
        nt.links.new(_math(nt, 'DIVIDE', xyz.outputs['Y'], denom), plane.inputs['Y'])
        plane.inputs['Z'].default_value = seed
        no = _new(nt, 'ShaderNodeTexNoise', Scale=1.15, Detail=9.0, Roughness=0.66, Distortion=0.35)
        nt.links.new(plane.outputs[0], no.inputs['Vector'])
        puff = _range(nt, no.outputs['Fac'], 0.66 - cover * 0.3, 0.74)
        puff = _math(nt, 'MULTIPLY', puff, _range(nt, xyz.outputs['Z'], 0.02, 0.22), clamp=True)
        col = _mix_rgb(nt, puff, col, (*cloud, 1))
    if sun is not None:
        v = Vector(sun).normalized()
        dot = nt.nodes.new('ShaderNodeVectorMath')
        dot.operation = 'DOT_PRODUCT'
        nt.links.new(d, dot.inputs[0])
        dot.inputs[1].default_value = v
        c = _math(nt, 'MAXIMUM', dot.outputs['Value'], 0.0)
        light = _math(nt, 'ADD', _math(nt, 'MULTIPLY', _math(nt, 'POWER', c, 30000.0), 30.0),
                      _math(nt, 'MULTIPLY', _math(nt, 'POWER', c, 260.0), 1.1))
        tone = nt.nodes.new('ShaderNodeVectorMath')
        tone.operation = 'SCALE'
        tone.inputs[0].default_value = (1.0, 0.82, 0.55)
        nt.links.new(light, tone.inputs['Scale'])
        add = nt.nodes.new('ShaderNodeVectorMath')
        nt.links.new(col, add.inputs[0])
        nt.links.new(tone.outputs[0], add.inputs[1])
        col = add.outputs[0]
    nt.links.new(col, bg.inputs['Color'])
    bg.inputs['Strength'].default_value = strength
    nt.links.new(bg.outputs[0], out.inputs['Surface'])
    return w


# ---------------------------------------------------------------- 9 haze
def haze(colour, start=8.0, end=120.0, most=0.82, skip=()):
    """Distance fades every surface toward the air colour. Run after all materials exist."""
    for mat in bpy.data.materials:
        if not mat.use_nodes or mat in skip:
            continue
        nt = mat.node_tree
        out = next((n for n in nt.nodes if n.type == 'OUTPUT_MATERIAL' and n.is_active_output), None)
        if out is None or not out.inputs['Surface'].links:
            continue
        surf = out.inputs['Surface'].links[0].from_socket
        dist = nt.nodes.new('ShaderNodeCameraData').outputs['View Distance']
        fac = _math(nt, 'POWER', _range(nt, dist, start, end), 0.6)
        fac = _math(nt, 'MULTIPLY', fac, most)
        air = nt.nodes.new('ShaderNodeEmission')
        air.inputs['Color'].default_value = (*colour, 1)
        mix = nt.nodes.new('ShaderNodeMixShader')
        nt.links.new(fac, mix.inputs[0])
        nt.links.new(surf, mix.inputs[1])
        nt.links.new(air.outputs[0], mix.inputs[2])
        nt.links.new(mix.outputs[0], out.inputs['Surface'])


# ---------------------------------------------------------------- 10 depth of field
def depth_of_field(cam_obj, focus, fstop=1.4):
    """focus: a distance in metres, or an object to keep sharp."""
    dof = cam_obj.data.dof
    dof.use_dof = True
    if isinstance(focus, (int, float)):
        dof.focus_distance = focus
    else:
        dof.focus_object = focus
    dof.aperture_fstop = fstop


# ---------------------------------------------------------------- 14 motion blur
def motion_blur(shutter=0.5):
    """0.5 is a 180-degree shutter, what a film camera does."""
    r = bpy.context.scene.render
    r.use_motion_blur = True
    r.motion_blur_shutter = shutter


# ---------------------------------------------------------------- 15 air particles
def pollen(low, high, count=120, size=0.005, frames=(1, 90), drift=(0.35, 0.0, 0.12),
           colour=(1.0, 0.82, 0.45), seed=5):
    """Specks floating in the light between the lens and the subject."""
    import bmesh
    rng = random.Random(seed)
    mat = bpy.data.materials.new('pollen')
    _, bsdf, _ = _nodes(mat)
    bsdf.inputs['Base Color'].default_value = (*colour, 1)
    bsdf.inputs['Emission Color'].default_value = (*colour, 1)
    bsdf.inputs['Emission Strength'].default_value = 1.4
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=1, radius=1.0)
    me = bpy.data.meshes.new('speck')
    bm.to_mesh(me)
    bm.free()
    me.materials.append(mat)
    specks = []
    for i in range(count):
        o = bpy.data.objects.new(f'speck{i}', me)
        p = Vector([rng.uniform(a, b) for a, b in zip(low, high)])
        o.scale = (size * rng.uniform(0.35, 1.3),) * 3
        move = Vector(drift) * rng.uniform(0.4, 1.6) + Vector((0, 0, rng.uniform(-0.08, 0.08)))
        for f, at in ((frames[0], p), (frames[1], p + move)):
            o.location = at
            o.keyframe_insert('location', frame=f)
        bpy.context.scene.collection.objects.link(o)
        specks.append(o)
    return specks, mat
