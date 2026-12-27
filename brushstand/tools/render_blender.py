"""Blender studio scene for one brushstand variant.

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

FINISH = {"matte": (0.62, 0.0), "satin": (0.42, 0.1), "gloss": (0.18, 0.4), "metal": (0.26, 0.0)}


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
    b.inputs["Metallic"].default_value = 1.0 if finish == "metal" else 0.0
    for key in ("Coat Weight", "Clearcoat"):
        if key in b.inputs:
            b.inputs[key].default_value = coat
            break
    return m

def add_stone(m):
    """Speckle like stone-fill filament: dark and light flecks, soft clouding.
    Object coordinates are STL millimetres."""
    nt, lk = m.node_tree.nodes, m.node_tree.links
    b = nt["Principled BSDF"]
    base = tuple(b.inputs["Base Color"].default_value)
    co = nt.new("ShaderNodeTexCoord").outputs["Object"]
    vor = nt.new("ShaderNodeTexVoronoi")
    vor.inputs["Scale"].default_value = 1.6
    lk.new(co, vor.inputs["Vector"])
    flecks = nt.new("ShaderNodeValToRGB")
    flecks.color_ramp.elements[0].position = 0.0
    flecks.color_ramp.elements[0].color = (0.32, 0.29, 0.26, 1)
    flecks.color_ramp.elements[1].position = 0.07
    flecks.color_ramp.elements[1].color = base
    lk.new(vor.outputs["Distance"], flecks.inputs["Fac"])
    cloud = nt.new("ShaderNodeTexNoise")
    cloud.inputs["Scale"].default_value = 0.035
    cloud.inputs["Detail"].default_value = 6
    lk.new(co, cloud.inputs["Vector"])
    mix = nt.new("ShaderNodeMix")
    mix.data_type = "RGBA"
    mix.blend_type = "MULTIPLY"
    mix.inputs["Factor"].default_value = 0.12
    lk.new(flecks.outputs["Color"], mix.inputs["A"])
    lk.new(cloud.outputs["Color"], mix.inputs["B"])
    lk.new(mix.outputs["Result"], b.inputs["Base Color"])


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
    mat = material(f"m{i}", p["color"], p["finish"])
    if p.get("texture") == "stone":
        add_stone(mat)
    o.data.materials.append(mat)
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
size = max(hi.x - lo.x, hi.z - lo.z, 0.2)

# seamless floor + backdrop: plane bent upward behind the object
bpy.ops.mesh.primitive_plane_add(size=1)
bd = bpy.context.active_object
bd.scale = (4, 4, 1)
bpy.ops.object.mode_set(mode="EDIT")
bpy.ops.mesh.subdivide(number_cuts=40)
bpy.ops.object.mode_set(mode="OBJECT")
for v in bd.data.vertices:
    y = v.co.y * 4
    if y > 0.25:
        d = y - 0.25
        v.co.z = (d * d) * 1.6 if d < 0.4 else 0.256 + (d - 0.4) * 1.28
for poly in bd.data.polygons:
    poly.use_smooth = True
bd.data.materials.append(material("backdrop", "#E9E6E1", "matte"))

cam_d = bpy.data.cameras.new("cam")
cam_d.lens = 70
cam = bpy.data.objects.new("cam", cam_d)
sc.collection.objects.link(cam)
dist = size * S.get("dist_k", 2.75)
az, el = math.radians(S.get("az", -32)), math.radians(S.get("el", 22))
target = Vector((centre.x, centre.y, centre.z * 0.92))
cam.location = target + Vector((math.sin(az) * math.cos(el), -math.cos(az) * math.cos(el), math.sin(el))) * dist


def look_at(obj, tgt):
    f = (tgt - obj.location).normalized()
    r = f.cross(Vector((0, 0, 1))).normalized()
    u = r.cross(f)
    obj.rotation_euler = Matrix((r, u, -f)).transposed().to_euler()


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
