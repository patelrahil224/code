"""Photo studio for the wall pieces (clocks and FLUX panels): Cycles + OIDN.

Runs with the `bpy` pip module or inside the Blender binary (4.2 or newer):
  python tools/studio.py scene.json
  blender -b --factory-startup -P tools/studio.py -- scene.json

scene.json
  parts     [{file, color, finish, rot, loc:[x,y,z]}]  STL millimetres
  shots     [{kind: "hero"|"detail"|"room", out, res:[w,h], samples, ...}]
  wall      wall paint colour
  standoff  mm between the back of the piece (z = 0) and the wall
  decor     0..3, which objects stand on the sideboard in the room shot

Axes: x right, y up, z out of the wall towards the camera. Colours are shown
through the "Khronos PBR Neutral" transform, which keeps filament colours true
(AgX turned signal red into pink and black into grey).
"""
import json
import math
import random
import sys

import bpy
from mathutils import Matrix, Vector

MM = 0.001


def srgb(h):
    h = h.lstrip("#")
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c) + (1.0,)


# ------------------------------------------------------------- materials
FINISH = {          # roughness, metallic, coat, transmission
    "matte": (0.66, 0.0, 0.0, 0.0),
    "satin": (0.42, 0.0, 0.10, 0.0),
    "silk": (0.30, 0.50, 0.25, 0.0),
    "metal": (0.30, 0.68, 0.20, 0.0),
    "gloss": (0.16, 0.0, 0.50, 0.0),
    "glass": (0.14, 0.0, 0.50, 0.35),
}


def principled(name, color, rough=0.5, metal=0.0, coat=0.0, trans=0.0):
    m = bpy.data.materials.new(name)
    if m.node_tree is None:
        m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = srgb(color)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    b.inputs["Coat Weight"].default_value = coat
    b.inputs["Coat Roughness"].default_value = 0.2
    b.inputs["Transmission Weight"].default_value = trans
    return m, b


def filament(name, color, finish, soft_edge=0.22):
    """Printed plastic: softened arrises (bevel shader), faint sheen variation."""
    rough, metal, coat, trans = FINISH.get(finish, FINISH["matte"])
    m, b = principled(name, color, rough, metal, coat, trans)
    nt, lk = m.node_tree.nodes, m.node_tree.links
    bev = nt.new("ShaderNodeBevel")
    bev.samples = 2
    bev.inputs["Radius"].default_value = soft_edge * MM
    lk.new(bev.outputs["Normal"], b.inputs["Normal"])
    if finish in ("matte", "satin"):
        b.inputs["Specular IOR Level"].default_value = 0.35
    return m


def paint(color, scale=1.0):
    """Hand-trowelled wall paint: soft clouding in tone, shallow relief."""
    m, b = principled("wall", color, 0.88)
    nt, lk = m.node_tree.nodes, m.node_tree.links
    co = nt.new("ShaderNodeTexCoord").outputs["Object"]
    cloud = nt.new("ShaderNodeTexNoise")
    cloud.inputs["Scale"].default_value = 2.6 * scale
    cloud.inputs["Detail"].default_value = 7
    cloud.inputs["Distortion"].default_value = 0.8
    lk.new(co, cloud.inputs["Vector"])
    ramp = nt.new("ShaderNodeValToRGB")
    c = srgb(color)
    ramp.color_ramp.elements[0].position = 0.32
    ramp.color_ramp.elements[0].color = (*[x * 0.88 for x in c[:3]], 1)
    ramp.color_ramp.elements[1].position = 0.68
    ramp.color_ramp.elements[1].color = (*[min(1, x * 1.07) for x in c[:3]], 1)
    lk.new(cloud.outputs["Fac"], ramp.inputs["Fac"])
    lk.new(ramp.outputs["Color"], b.inputs["Base Color"])
    fine = nt.new("ShaderNodeTexNoise")
    fine.inputs["Scale"].default_value = 30 * scale
    fine.inputs["Detail"].default_value = 9
    lk.new(co, fine.inputs["Vector"])
    bump = nt.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.22
    bump.inputs["Distance"].default_value = 0.002
    lk.new(fine.outputs["Fac"], bump.inputs["Height"])
    lk.new(bump.outputs["Normal"], b.inputs["Normal"])
    return m


def wood(light, dark, axis="X"):
    m, b = principled("wood", light, 0.42, coat=0.12)
    nt, lk = m.node_tree.nodes, m.node_tree.links
    mp = nt.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (1.3, 18, 18) if axis == "X" else (18, 1.3, 18)
    lk.new(nt.new("ShaderNodeTexCoord").outputs["Object"], mp.inputs["Vector"])
    n = nt.new("ShaderNodeTexNoise")
    n.inputs["Scale"].default_value = 3.2
    n.inputs["Detail"].default_value = 10
    n.inputs["Distortion"].default_value = 0.7
    lk.new(mp.outputs[0], n.inputs["Vector"])
    r = nt.new("ShaderNodeValToRGB")
    r.color_ramp.elements[0].position, r.color_ramp.elements[0].color = 0.30, srgb(dark)
    r.color_ramp.elements[1].position, r.color_ramp.elements[1].color = 0.66, srgb(light)
    lk.new(n.outputs["Fac"], r.inputs["Fac"])
    lk.new(r.outputs["Color"], b.inputs["Base Color"])
    return m


# ------------------------------------------------------------- geometry
def smooth(o, deg):
    o.data.shade_smooth()
    o.data.set_sharp_from_angle(angle=math.radians(deg))


def import_part(p, i):
    before = set(bpy.data.objects)
    bpy.ops.wm.stl_import(filepath=p["file"])
    o = next(o for o in bpy.data.objects if o not in before)
    o.scale = (MM, MM, MM)
    o.rotation_euler = (0, 0, -math.radians(p.get("rot", 0.0)))
    o.location = Vector(p.get("loc", (0, 0, 0))) * MM
    smooth(o, p.get("smooth", 24))
    o.data.materials.clear()
    o.data.materials.append(filament(f"m{i}", p["color"], p.get("finish", "matte"), p.get("edge", 0.22)))
    return o


def box(size, loc, mat, bevel=0.002):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc)
    o = bpy.context.active_object
    o.scale = size
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if bevel:
        mod = o.modifiers.new("b", "BEVEL")
        mod.width, mod.segments = bevel, 3
    o.data.materials.append(mat)
    return o


def lathe(profile, loc, mat, n=96):
    """Turned object, axis = world y. profile: [(radius, height), ...]"""
    verts, faces = [], []
    for r, h in profile:
        for k in range(n):
            a = 2 * math.pi * k / n
            verts.append((r * math.cos(a), h, r * math.sin(a)))
    for j in range(len(profile) - 1):
        for k in range(n):
            a, b = j * n + k, j * n + (k + 1) % n
            faces.append((a, a + n, b + n, b))
    me = bpy.data.meshes.new("lathe")
    me.from_pydata(verts, [], faces)
    me.update()
    o = bpy.data.objects.new("lathe", me)
    bpy.context.scene.collection.objects.link(o)
    o.location = loc
    smooth(o, 50)
    me.materials.append(mat)
    return o


def spline_profile(pts, n=40):
    """Catmull-Rom through (r, h) control points, for soft pottery shapes."""
    P = [pts[0]] + pts + [pts[-1]]
    out = []
    for i in range(1, len(P) - 2):
        for s in range(n // (len(pts) - 1) + 1):
            t = s / (n // (len(pts) - 1) + 1)
            out.append(tuple(0.5 * ((2 * P[i][k]) + (-P[i - 1][k] + P[i + 1][k]) * t
                                    + (2 * P[i - 1][k] - 5 * P[i][k] + 4 * P[i + 1][k] - P[i + 2][k]) * t * t
                                    + (-P[i - 1][k] + 3 * P[i][k] - 3 * P[i + 1][k] + P[i + 2][k]) * t ** 3)
                             for k in (0, 1)))
    return [(max(r, 0.0), h) for r, h in out] + [pts[-1]]


def tube(points, r0, r1, mat):
    cu = bpy.data.curves.new("stem", "CURVE")
    cu.dimensions = "3D"
    cu.bevel_depth, cu.bevel_resolution = 1.0, 3
    sp = cu.splines.new("POLY")
    sp.points.add(len(points) - 1)
    for i, p in enumerate(points):
        sp.points[i].co = (*p, 1)
        sp.points[i].radius = r0 + (r1 - r0) * i / (len(points) - 1)
    o = bpy.data.objects.new("stem", cu)
    bpy.context.scene.collection.objects.link(o)
    cu.materials.append(mat)
    return o


def leaf_mesh(w, l, fold=0.25, n=8):
    v, f = [], []
    for i in range(n + 1):
        t = i / n
        half = w * math.sin(math.pi * t ** 0.8) * 0.5
        z = -0.18 * l * t * t
        v += [(-half, l * t, z + fold * half), (0, l * t, z), (half, l * t, z + fold * half)]
    for i in range(n):
        a = i * 3
        f += [(a, a + 1, a + 4, a + 3), (a + 1, a + 2, a + 5, a + 4)]
    me = bpy.data.meshes.new("leaf")
    me.from_pydata(v, [], f)
    me.update()
    me.shade_smooth()
    return me


# ------------------------------------------------------------- lighting
def area(name, energy, size, loc, target, color=(1, 1, 1), size_y=None):
    d = bpy.data.lights.new(name, "AREA")
    d.energy, d.size, d.color = energy, size, color
    if size_y:
        d.shape, d.size_y = "RECTANGLE", size_y
    o = bpy.data.objects.new(name, d)
    bpy.context.scene.collection.objects.link(o)
    o.location = loc
    o.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    return o


def sun(direction, strength, softness_deg, color=(1.0, 0.93, 0.83)):
    d = bpy.data.lights.new("sun", "SUN")
    d.energy, d.angle, d.color = strength, math.radians(softness_deg), color
    o = bpy.data.objects.new("sun", d)
    bpy.context.scene.collection.objects.link(o)
    o.rotation_euler = Vector(direction).to_track_quat("-Z", "Y").to_euler()
    return o


def world(top, side, strength):
    """Soft vertical gradient: gives silk and metal filament something to reflect."""
    w = bpy.data.worlds.new("w")
    if w.node_tree is None:
        w.use_nodes = True
    nt, lk = w.node_tree.nodes, w.node_tree.links
    sep = nt.new("ShaderNodeSeparateXYZ")
    lk.new(nt.new("ShaderNodeTexCoord").outputs["Generated"], sep.inputs[0])
    add = nt.new("ShaderNodeMath")
    add.operation = "MULTIPLY_ADD"
    add.inputs[1].default_value, add.inputs[2].default_value = -0.6, 0.0
    lk.new(sep.outputs["X"], add.inputs[0])
    add2 = nt.new("ShaderNodeMath")
    add2.operation = "ADD"
    lk.new(add.outputs[0], add2.inputs[0])
    lk.new(sep.outputs["Y"], add2.inputs[1])
    r = nt.new("ShaderNodeValToRGB")
    r.color_ramp.elements[0].position, r.color_ramp.elements[0].color = 0.0, (*side, 1)
    r.color_ramp.elements[1].position, r.color_ramp.elements[1].color = 0.9, (*top, 1)
    lk.new(add2.outputs[0], r.inputs["Fac"])
    bg = nt["Background"]
    lk.new(r.outputs["Color"], bg.inputs["Color"])
    bg.inputs["Strength"].default_value = strength
    bpy.context.scene.world = w


def window_gobo(direction, centre, half_w, half_h, dist, bars=(1, 2), bar=0.05):
    """A window frame between sun and wall. Everything outside the glass is
    blocked, so light falls as a patch with soft mullion shadows."""
    d = Vector(direction).normalized()
    c = Vector(centre) - d * dist
    r = d.cross(Vector((0, 1, 0))).normalized()
    u = r.cross(d).normalized()
    m, _ = principled("gobo", "#101010", 1.0)

    def slab(x0, x1, y0, y1):
        v = [c + r * x + u * y for x, y in ((x0, y0), (x1, y0), (x1, y1), (x0, y1))]
        me = bpy.data.meshes.new("gobo")
        me.from_pydata(v, [], [(0, 1, 2, 3)])
        o = bpy.data.objects.new("gobo", me)
        bpy.context.scene.collection.objects.link(o)
        me.materials.append(m)
        o.visible_camera = o.visible_glossy = o.visible_diffuse = False
    B = 8.0
    slab(-B, -half_w, -B, B)
    slab(half_w, B, -B, B)
    slab(-half_w, half_w, half_h, B)
    slab(-half_w, half_w, -B, -half_h)
    nx, ny = bars
    for i in range(1, nx + 1):
        x = -half_w + 2 * half_w * i / (nx + 1)
        slab(x - bar / 2, x + bar / 2, -half_h, half_h)
    for i in range(1, ny + 1):
        y = -half_h + 2 * half_h * i / (ny + 1)
        slab(-half_w, half_w, y - bar / 2, y + bar / 2)


# ------------------------------------------------------------- camera
def camera(loc, target, lens, fstop=None, focus=None):
    cd = bpy.data.cameras.new("cam")
    cd.lens, cd.sensor_width, cd.clip_start = lens, 36, 0.005
    o = bpy.data.objects.new("cam", cd)
    bpy.context.scene.collection.objects.link(o)
    o.location = loc
    f = (Vector(target) - Vector(loc)).normalized()
    r = f.cross(Vector((0, 1, 0))).normalized()
    u = r.cross(f)
    o.rotation_euler = Matrix((r, u, -f)).transposed().to_euler()
    if fstop:
        cd.dof.use_dof = True
        cd.dof.aperture_fstop = fstop
        cd.dof.focus_distance = (Vector(focus or target) - Vector(loc)).length
    bpy.context.scene.camera = o
    return o


def bounds(objs):
    bpy.context.view_layer.update()
    lo, hi = Vector((1e9,) * 3), Vector((-1e9,) * 3)
    for o in objs:
        for v in o.bound_box:
            w = o.matrix_world @ Vector(v)
            lo = Vector(map(min, lo, w))
            hi = Vector(map(max, hi, w))
    return lo, hi


def orbit(target, yaw, pitch, dist):
    y, p = math.radians(yaw), math.radians(pitch)
    return Vector(target) + Vector((math.sin(y) * math.cos(p), math.sin(p), math.cos(y) * math.cos(p))) * dist


# ------------------------------------------------------------- room set
def sideboard(y_top, width, tone):
    light, dark = {"walnut": ("#8A5A3A", "#4E2F1D"), "oak": ("#D8B58A", "#B48A5C"),
                   "ebony": ("#3A302A", "#1E1815")}[tone]
    w = wood(light, dark)
    depth, top_t = 0.42, 0.028
    z_mid = WALL + depth / 2 + 0.004
    box((width, top_t, depth), (0, y_top - top_t / 2, z_mid), w, 0.004)
    body_h = 0.62
    wv = wood(light, dark, "Y")
    box((width - 0.03, body_h, depth - 0.03), (0, y_top - top_t - body_h / 2, z_mid - 0.01), wv, 0.002)
    # reeded front: half-round slats
    n = int((width - 0.06) / 0.022)
    bpy.ops.mesh.primitive_cylinder_add(radius=0.0108, depth=body_h - 0.03, vertices=28, rotation=(math.pi / 2, 0, 0),
                                        location=(-(n - 1) * 0.011, y_top - top_t - body_h / 2, z_mid + depth / 2 - 0.026))
    s = bpy.context.active_object
    bpy.ops.object.transform_apply(location=False, rotation=True, scale=False)
    smooth(s, 40)
    s.data.materials.append(wv)
    arr = s.modifiers.new("a", "ARRAY")
    arr.count, arr.use_relative_offset, arr.use_constant_offset = n, False, True
    arr.constant_offset_displace = (0.022, 0, 0)
    return z_mid


def vase(loc, s, color, kind, rng):
    m, b = principled("clay", color, 0.55)
    shapes = {
        "round": [(0.0, 0), (0.055, 0), (0.105, 0.06), (0.118, 0.13), (0.075, 0.205), (0.036, 0.235), (0.046, 0.262)],
        "tall": [(0.0, 0), (0.046, 0), (0.060, 0.08), (0.064, 0.20), (0.048, 0.30), (0.030, 0.345), (0.038, 0.375)],
        "bowl": [(0.0, 0), (0.04, 0), (0.052, 0.012), (0.115, 0.06), (0.14, 0.098)],
    }
    prof = [(r * s, h * s) for r, h in spline_profile(shapes[kind], 60)]
    lathe(prof + [(r - 0.004 * s, h) for r, h in reversed(prof) if h > 0.02 * s], loc, m)
    return prof[-1][1]


def branches(base, height, rng, n, leafy, color, away=0):
    bark, _ = principled("bark", "#6B4F3A", 0.8)
    lm, lb = principled("leaf", color, 0.6)
    lb.inputs["Subsurface Weight"].default_value = 0.0
    lm.use_backface_culling = False
    for k in range(n):
        az = 2 * math.pi * k / n + rng.uniform(-0.4, 0.4)
        lean = rng.uniform(0.15, 0.42)
        if away and math.cos(az) * away < 0:      # never lean over the piece
            lean *= 0.25
        pts, p = [], Vector(base)
        d = Vector((math.cos(az) * lean, 1, math.sin(az) * lean * 0.45)).normalized()
        steps = 18
        for i in range(steps + 1):
            pts.append(tuple(p))
            d = (d + Vector((math.cos(az) * 0.035 + rng.uniform(-.05, .05), -0.012, rng.uniform(-.03, .03)))).normalized()
            p = p + d * height * rng.uniform(0.9, 1.1) / steps
            if p.z < WALL + 0.02:
                p.z = WALL + 0.02
        tube(pts, 0.0024, 0.0008, bark)
        if not leafy:
            continue
        for i in range(5, steps + 1):
            for side in (-1, 1):
                if rng.random() < 0.18:
                    continue
                me = leaf_mesh(0.026 * rng.uniform(.8, 1.3), 0.062 * rng.uniform(.8, 1.3))
                o = bpy.data.objects.new("leaf", me)
                bpy.context.scene.collection.objects.link(o)
                me.materials.append(lm)
                o.location = pts[i]
                o.rotation_euler = (rng.uniform(-.5, .9), rng.uniform(-.6, .6), -az * 0 + side * rng.uniform(0.7, 1.35))


def books(loc, rng, palette):
    y = loc[1]
    for c in palette:
        h, w, d = rng.uniform(0.018, 0.032), rng.uniform(0.20, 0.25), rng.uniform(0.15, 0.18)
        m, _ = principled("cover", c, 0.6)
        pg, _ = principled("pages", "#EFE8D8", 0.9)
        rot = rng.uniform(-0.10, 0.10)
        for size, dy, mat in (((w, 0.0025, d), 0.00125, m), ((w - 0.006, h - 0.005, d - 0.006), h / 2, pg),
                              ((w, 0.0025, d), h - 0.00125, m), ((w, h, 0.003), h / 2, m)):
            o = box(size, (loc[0], y + dy, loc[2] + (d / 2 if size[2] == 0.003 else 0)), mat, 0.0006)
            o.rotation_euler = (0, 0, 0)
        y += h
    return y


def lamp(loc):
    m, _ = principled("brass", "#B98A45", 0.28, metal=1.0)
    g, b = principled("globe", "#FFF3DF", 0.4)
    b.inputs["Emission Color"].default_value = srgb("#FFD9A0")
    b.inputs["Emission Strength"].default_value = 2.6
    x, y, z = loc
    lathe([(0, 0), (0.055, 0), (0.055, 0.012), (0.008, 0.016), (0.008, 0.11), (0.03, 0.12)], loc, m)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.075, location=(x, y + 0.188, z), segments=64, ring_count=32)
    o = bpy.context.active_object
    smooth(o, 180)
    o.data.materials.append(g)


# ------------------------------------------------------------- shots
def render_settings(shot):
    sc = bpy.context.scene
    sc.render.engine = "CYCLES"
    c = sc.cycles
    c.device = "CPU"
    c.samples = shot.get("samples", 72)
    c.use_adaptive_sampling, c.adaptive_threshold = True, 0.05
    c.use_denoising, c.denoiser = True, "OPENIMAGEDENOISE"
    c.sample_clamp_indirect = 4.0
    c.max_bounces, c.diffuse_bounces, c.glossy_bounces = 5, 3, 3
    c.transmission_bounces, c.transparent_max_bounces = 4, 4
    c.caustics_reflective = c.caustics_refractive = False
    sc.view_settings.view_transform = "Khronos PBR Neutral"
    sc.view_settings.look = "None"
    sc.view_settings.exposure = shot.get("exposure", 0.0 if shot["kind"] == "room" else -0.62)
    sc.render.resolution_x, sc.render.resolution_y = shot["res"]
    sc.render.resolution_percentage = 100
    out = shot["out"]
    sc.render.filepath = out
    im = sc.render.image_settings
    if out.endswith(".jpg"):
        im.file_format, im.quality = "JPEG", 92
    else:
        im.file_format, im.compression = "PNG", 90


def shoot(S, shot):
    global WALL
    bpy.ops.wm.read_factory_settings(use_empty=True)
    objs = [import_part(p, i) for i, p in enumerate(S["parts"])]
    lo, hi = bounds(objs)
    WALL = -S.get("standoff", 0) * MM - 0.0002
    c = Vector(((lo.x + hi.x) / 2, (lo.y + hi.y) / 2, 0))
    size = max(hi.x - lo.x, hi.y - lo.y)
    k = size / 0.24
    kind = shot["kind"]
    bpy.ops.mesh.primitive_plane_add(size=max(7, size * 9), location=(c.x, c.y, WALL))
    bpy.context.active_object.data.materials.append(paint(S.get("wall", "#d9d5cc"), 1 / max(k, 1) ** 0.5))
    L = S.get("light", {})
    w, h = shot["res"]

    if kind in ("hero", "detail"):
        world((0.95, 0.97, 1.0), (0.22, 0.23, 0.27), 0.30 * L.get("sky", 1.0))
        rake = L.get("rake", 0.78)                      # lower = more raking light
        d = Vector((1.0, -0.90, -rake)).normalized()
        sun(d, 4.6 * L.get("key", 1.0), L.get("soft", 2.2))
        window_gobo(d, c + Vector((size * 0.03, 0, 0)), size * 1.02, size * 1.10, size * 5.5, (1, 1), size * 0.05)
        area("sheen", 5 * k * k * L.get("sheen", 1.0), size * 1.4, c + Vector((-size * 0.5, size * 1.5, size * 2.2)), c)
        area("fill", 2.2 * k * k, size * 2.4, c + Vector((size * 1.7, -size * 0.5, size * 2.2)), c, (0.86, 0.92, 1.0))
    if kind == "hero":
        t = c + Vector((0, 0, hi.z * 0.4))
        lens = 85
        fill = shot.get("fill", 0.70)
        span_w, span_h = (hi.x - lo.x) / fill, (hi.y - lo.y) / fill
        dist = max(span_w, span_h * w / h) * lens / 36
        cam = orbit(t, shot.get("yaw", -13), shot.get("pitch", -9), dist)
        camera(cam, t, lens)
    elif kind == "detail":
        fx, fy = shot.get("at", (0.20, 0.21))
        t = Vector((c.x + fx * (hi.x - lo.x), c.y + fy * (hi.y - lo.y), hi.z * 0.5))
        span = shot.get("span", 0.42) * min(size, 0.5)
        dist = span * 100 / 36 * 1.05
        cam = orbit(t, shot.get("yaw", -34), shot.get("pitch", -24), dist)
        camera(cam, t, 100, shot.get("fstop", 5.6))
    else:
        rng = random.Random(S.get("seed", 1) * 97 + S.get("decor", 0))
        world((0.95, 0.97, 1.0), (0.34, 0.34, 0.37), 0.34)
        d = Vector((1.0, -0.62, -0.80)).normalized()
        sun(d, 4.3 * L.get("key", 1.0), 1.3, (1.0, 0.92, 0.80))
        gap = 0.20 + 0.12 * min(k, 4) ** 0.6
        y_top = lo.y - gap
        width = max(1.5, (hi.x - lo.x) * 1.55)
        frame_h = (hi.y - y_top) * 1.64 if k < 2 else (hi.y - y_top) * 1.42
        ctr = Vector((c.x, y_top + (hi.y - y_top) * 0.50, 0))
        pane = max(size * 0.78, frame_h * 0.30)
        window_gobo(d, (c.x + pane * 0.98, c.y - pane * 0.95, WALL), pane * 2, pane * 2, 3.2, (1, 1), pane * 0.13)
        far = max(1.0, frame_h / 1.05)      # big pieces: move the light back too, or they wash out
        fill = area("bounce", 20 * (frame_h / 0.8) ** 2, 1.6 * far, ctr + Vector((0.8, 0.5, 2.4)) * far, ctr,
                    (0.92, 0.95, 1.0))
        fin = {p.get("finish") for p in S["parts"]}
        # silk and metal filament needs this light to shine; on gloss and glass it is only grey glare
        fill.visible_glossy = bool(fin & {"metal", "silk"}) and not fin & {"gloss", "glass"}
        tone = S.get("furniture", ("walnut", "oak", "ebony")[S.get("seed", 1) % 3])
        zc = sideboard(y_top, width, tone)
        lens = 60
        dist = frame_h * (w / h) * lens / 36             # frame_h metres of wall, top to bottom
        yaw = shot.get("yaw", -10)
        # half the visible width, and the sideways parallax, in the plane of the objects
        half = frame_h * w / h / 2 * (dist - zc) / dist
        par = math.tan(math.radians(yaw)) * zc
        pal = S.get("props", ["#EDE6D8", "#A65B3C", "#3F4F46", "#C9A45C"])
        dec = S.get("decor", 0) % 4
        sc_p = 1.0 if k < 2 else 1.28
        side = -1 if dec % 2 == 0 else 1
        vx = c.x + par + side * min(half * (0.72 if k < 2 else 0.74), width / 2 - 0.14)
        bx = c.x + par - side * min(half * 0.62, width / 2 - 0.18)
        kindv = ("round", "tall", "round", "tall")[dec]
        vh = vase((vx, y_top, zc + 0.02), sc_p * (0.78 if k < 2 else 1.0), pal[0], kindv, rng)
        bh = min(hi.y - y_top - vh, 0.62) * ((0.55 if dec % 2 else 0.40) if k < 2 else 0.72)
        branches((vx, y_top + vh * 0.9, zc + 0.02), bh, rng, 5 if dec != 2 else 7, dec != 1, pal[2], side)
        y = books((bx, y_top, zc + 0.03), rng, [pal[1], pal[2], pal[3]][: 2 + dec % 2])
        if dec == 1:
            lamp((bx, y, zc + 0.03))
        else:
            vase((bx, y, zc + 0.03), 0.55 * sc_p, pal[3] if dec == 3 else pal[1], "bowl", rng)
        t = Vector((c.x, ctr.y, 0))
        camera(orbit(t, yaw, 3, dist), t, lens, 5.6, c)
    render_settings(shot)
    bpy.ops.render.render(write_still=True)


if __name__ == "__main__":
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
    S = json.load(open(argv[0]))
    for shot in S["shots"]:
        shoot(S, shot)
        print("rendered", shot["out"], flush=True)
