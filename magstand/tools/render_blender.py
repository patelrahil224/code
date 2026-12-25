"""Blender studio scene for one MAGSTAND design (shared camera, light and backdrop).

blender -b --factory-startup -P render_blender.py -- scene.json
scene.json: {parts:[{file,color,finish}], samples, out, view, res}
STL millimetres are imported at 0.001 (metres).
"""
import json
import math
import sys

import bpy
from mathutils import Matrix, Vector

S = json.load(open(sys.argv[sys.argv.index("--") + 1]))
MM = 0.001

FINISH = {"matte": (0.62, 0.0), "satin": (0.42, 0.1), "gloss": (0.18, 0.4)}


def hex_rgba(h):
    h = h.lstrip("#")
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    c = [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return (*c, 1.0)


def material(name, color, finish):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    rough, coat = FINISH.get(finish, FINISH["matte"])
    b.inputs["Base Color"].default_value = hex_rgba(color)
    b.inputs["Roughness"].default_value = rough
    for key in ("Coat Weight", "Clearcoat"):
        if key in b.inputs:
            b.inputs[key].default_value = coat
            break
    return m


def import_stl(path):
    before = set(bpy.data.objects)
    try:
        bpy.ops.wm.stl_import(filepath=path)
    except Exception:
        bpy.ops.import_mesh.stl(filepath=path)
    return [o for o in bpy.data.objects if o not in before][0]


bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
lo, hi = Vector((1e9, 1e9, 1e9)), Vector((-1e9, -1e9, -1e9))
for i, p in enumerate(S["parts"]):
    o = import_stl(p["file"])
    o.scale = (MM, MM, MM)
    o.data.materials.clear()
    o.data.materials.append(material(f"m{i}", p["color"], p["finish"]))
    if hasattr(o.data, "use_auto_smooth"):
        o.data.use_auto_smooth = True
        o.data.auto_smooth_angle = math.radians(32)
    for poly in o.data.polygons:
        poly.use_smooth = True
    for v in o.data.vertices:
        w = v.co * MM
        lo = Vector(map(min, lo, w))
        hi = Vector(map(max, hi, w))

centre = (lo + hi) / 2
size = max(hi.x - lo.x, hi.y - lo.y, hi.z - lo.z, 0.2)

# seamless floor + backdrop: plane bent upward behind the object
bpy.ops.mesh.primitive_plane_add(size=1)
bd = bpy.context.active_object
bd.scale = (4, 4, 1)
bpy.ops.object.mode_set(mode="EDIT")
bpy.ops.mesh.subdivide(number_cuts=40)
bpy.ops.object.mode_set(mode="OBJECT")
for v in bd.data.vertices:
    y = v.co.y * 4
    if y > 0.35:
        d = y - 0.35
        v.co.z = (d * d) * 1.6 if d < 0.4 else 0.256 + (d - 0.4) * 1.28
for poly in bd.data.polygons:
    poly.use_smooth = True
bd.data.materials.append(material("backdrop", "#E9E6E1", "matte"))
bd.location = (centre.x, centre.y, 0)
bd.rotation_euler = (0, 0, math.radians(S.get("az", -30)))

cam_d = bpy.data.cameras.new("cam")
cam_d.lens = 70
cam = bpy.data.objects.new("cam", cam_d)
sc.collection.objects.link(cam)
az, el = math.radians(S.get("az", -30)), math.radians(S.get("el", 14))
target = Vector((centre.x, centre.y, centre.z * 0.95))
fwd = Vector((math.sin(az) * math.cos(el), -math.cos(az) * math.cos(el), math.sin(el)))


def look_at(obj, tgt):
    f = (tgt - obj.location).normalized()
    r = f.cross(Vector((0, 0, 1))).normalized()
    u = r.cross(f)
    obj.rotation_euler = Matrix((r, u, -f)).transposed().to_euler()


# fit: distance so every bbox corner sits inside 82 % of the frame
half = math.atan(18 / 70)            # 36 mm sensor, square frame
corners = [Vector((x, y, z)) for x in (lo.x, hi.x) for y in (lo.y, hi.y) for z in (lo.z, hi.z)]
f = -fwd
r = f.cross(Vector((0, 0, 1))).normalized()
u = r.cross(f)
need = 0.0
for c in corners:
    d = c - target
    lat = max(abs(d.dot(r)), abs(d.dot(u)))
    need = max(need, lat / (math.tan(half) * 0.82) - d.dot(f))
dist = max(need, size * 1.2)
cam.location = target + fwd * dist
look_at(cam, target)
sc.camera = cam


def area(name, energy, sz, loc):
    d = bpy.data.lights.new(name, "AREA")
    d.energy = energy
    d.size = sz
    o = bpy.data.objects.new(name, d)
    sc.collection.objects.link(o)
    o.location = loc
    o.rotation_euler = (centre - o.location).to_track_quat("-Z", "Y").to_euler()


area("key", 32, 0.9, centre + Vector((-0.75, -0.55, 0.95)))
area("fill", 9, 1.6, centre + Vector((0.95, -0.85, 0.35)))
area("rim", 14, 0.6, centre + Vector((0.35, 0.75, 0.8)))

world = bpy.data.worlds.new("w")
world.use_nodes = True
world.node_tree.nodes["Background"].inputs["Color"].default_value = (0.8, 0.8, 0.8, 1)
world.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.12
sc.world = world

sc.render.engine = "CYCLES"
sc.cycles.device = "CPU"
sc.cycles.samples = S["samples"]
sc.cycles.use_denoising = False
try:
    sc.cycles.use_denoising = True
    sc.cycles.denoiser = "OPENIMAGEDENOISE"
except Exception:
    sc.cycles.use_denoising = False
sc.cycles.use_adaptive_sampling = True
sc.cycles.sample_clamp_indirect = 3.0
sc.cycles.max_bounces = 4
sc.view_settings.view_transform = "AgX" if "AgX" in [
    t.identifier for t in type(sc.view_settings).bl_rna.properties["view_transform"].enum_items] else "Filmic"
sc.render.resolution_x = S["res"]
sc.render.resolution_y = S["res"]
sc.render.filepath = S["out"]
sc.render.image_settings.file_format = "PNG"
bpy.ops.render.render(write_still=True)
