"""Blender studio render for one FLUX wall-art design.

blender -b --factory-startup -P tools/flux/render_blender.py -- scene.json
scene.json: {parts:[{file,color,finish,place:[x,y,z]}], wall, samples, out, light:{}}

Same camera family and light for every design: a wall at z = 0, camera in front
and slightly to the left/below (so relief and depth read), a large raking key
light from the upper left, soft fill. A standard 86 x 86 mm light switch on the
wall to the right is the scale cue.
"""
import json
import math
import sys

import bpy
from mathutils import Matrix, Vector

S = json.load(open(sys.argv[sys.argv.index("--") + 1]))
MM = 0.001


def lin(h):
    h = h.lstrip("#")
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c] + [1.0]


FINISH = {
    "matte": dict(rough=0.72, metal=0.0, coat=0.0, sheen=0.0),
    "satin": dict(rough=0.45, metal=0.0, coat=0.0, sheen=0.0),
    "silk": dict(rough=0.30, metal=0.45, coat=0.2, sheen=0.0),
    "gloss": dict(rough=0.2, metal=0.0, coat=0.4, sheen=0.0),
}


def material(name, color, finish):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    f = FINISH.get(finish, FINISH["matte"])
    b.inputs["Base Color"].default_value = lin(color)
    b.inputs["Roughness"].default_value = f["rough"]
    b.inputs["Metallic"].default_value = f["metal"]
    for key in ("Coat Weight", "Clearcoat"):
        if key in b.inputs:
            b.inputs[key].default_value = f["coat"]
            break
    return m


def import_stl(path):
    before = set(bpy.data.objects)
    try:
        bpy.ops.wm.stl_import(filepath=path)
    except Exception:  # noqa: BLE001
        bpy.ops.import_mesh.stl(filepath=path)
    return [o for o in bpy.data.objects if o not in before][0]


bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene

lo = Vector((1e9, 1e9, 0)); hi = Vector((-1e9, -1e9, 0))
for i, p in enumerate(S["parts"]):
    o = import_stl(p["file"])
    o.scale = (MM, MM, MM)
    o.location = Vector(p["place"]) * MM
    o.data.materials.clear()
    o.data.materials.append(material(f"m{i}", p["color"], p["finish"]))
    bpy.context.view_layer.update()
    for v in o.bound_box:
        w = o.matrix_world @ Vector(v)
        lo.x, lo.y = min(lo.x, w.x), min(lo.y, w.y)
        hi.x, hi.y = max(hi.x, w.x), max(hi.y, w.y)
    if hasattr(o.data, "use_auto_smooth"):
        o.data.use_auto_smooth = True
        o.data.auto_smooth_angle = math.radians(25)
        for poly in o.data.polygons:
            poly.use_smooth = True

w_art, h_art = hi.x - lo.x, hi.y - lo.y

# --- scale cue: 86 x 86 mm rocker light switch, right of the art, bottom-aligned
sw = 0.086
sx, sy = hi.x + 0.055 + sw / 2, lo.y + sw / 2
bpy.ops.mesh.primitive_cube_add(size=1, location=(sx, sy, 0.0045))
plate = bpy.context.active_object
plate.scale = (sw, sw, 0.009)
bev = plate.modifiers.new("b", "BEVEL"); bev.width = 0.003; bev.segments = 4
plate.data.materials.append(material("switch", "#F2F1EC", "satin"))
bpy.ops.mesh.primitive_cube_add(size=1, location=(sx, sy, 0.0105))
rocker = bpy.context.active_object
rocker.scale = (0.036, 0.036, 0.004)
rocker.rotation_euler = (math.radians(4), 0, 0)
b2 = rocker.modifiers.new("b", "BEVEL"); b2.width = 0.0015; b2.segments = 3
rocker.data.materials.append(material("rocker", "#FAFAF7", "satin"))

# --- wall
bpy.ops.mesh.primitive_plane_add(size=6, location=(0, 0, -0.0002))
wall = bpy.context.active_object
wall.data.materials.append(material("wall", S["wall"], "matte"))

# --- frame: art + switch
fx0, fx1 = lo.x, sx + sw / 2
fy0, fy1 = lo.y, hi.y
cx, cy = (fx0 + fx1) / 2, (fy0 + fy1) / 2
span = max(fx1 - fx0, fy1 - fy0) * 1.18
if S.get("detail"):          # close-up of a seam crossing (same camera family, same light)
    cx, cy, span = S["detail"][0] * MM, S["detail"][1] * MM, S["detail"][2] * MM
cam_d = bpy.data.cameras.new("cam")
cam_d.lens = 70
cam_d.sensor_width = 36
cam = bpy.data.objects.new("cam", cam_d)
sc.collection.objects.link(cam)
dist = (span / 2) / math.tan(math.atan(18 / 70))
yaw, pitch = math.radians(S.get("yaw", -9)), math.radians(-7)
off = Vector((math.sin(yaw) * math.cos(pitch), math.sin(pitch), math.cos(yaw) * math.cos(pitch))) * dist
target = Vector((cx, cy, 0.005))
cam.location = target + off
f = (target - cam.location).normalized()
r = f.cross(Vector((0, 1, 0))).normalized()
u = r.cross(f)
cam.rotation_euler = Matrix((r, u, -f)).transposed().to_euler()
sc.camera = cam

# --- light: raking key from upper left, soft fill from the front
L = S.get("light", {})
size = max(w_art, h_art)
key_d = bpy.data.lights.new("key", "AREA")
key_d.energy = L.get("key", 20) * (size / 0.25) ** 2
key_d.size = size * 0.9
key = bpy.data.objects.new("key", key_d)
sc.collection.objects.link(key)
key.location = Vector((cx - size * 1.6, cy + size * 1.25, size * L.get("key_height", 0.75)))
key.rotation_euler = (target - key.location).to_track_quat("-Z", "Y").to_euler()

fill_d = bpy.data.lights.new("fill", "AREA")
fill_d.energy = L.get("fill", 3.5) * (size / 0.25) ** 2
fill_d.size = size * 3
fill = bpy.data.objects.new("fill", fill_d)
sc.collection.objects.link(fill)
fill.location = Vector((cx + size * 0.8, cy - size * 0.6, size * 2.6))
fill.rotation_euler = (target - fill.location).to_track_quat("-Z", "Y").to_euler()

world = bpy.data.worlds.new("w")
world.use_nodes = True
world.node_tree.nodes["Background"].inputs["Color"].default_value = (0.6, 0.6, 0.6, 1)
world.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.12
sc.world = world

sc.render.engine = "CYCLES"
sc.cycles.device = "CPU"
sc.cycles.samples = S["samples"]
sc.cycles.use_denoising = False
sc.cycles.use_adaptive_sampling = True
sc.cycles.adaptive_threshold = 0.02
sc.cycles.sample_clamp_indirect = 3.0
sc.cycles.max_bounces = 4
sc.cycles.diffuse_bounces = 2
sc.cycles.glossy_bounces = 2
# "Standard" keeps filament colours true (AgX/Filmic lift and desaturate them);
# light levels are set so a white matte surface under the key lands just below 1.0
sc.view_settings.view_transform = "Standard"
sc.view_settings.look = "None"
sc.view_settings.exposure = L.get("exposure", -1.25)
sc.render.resolution_x = S.get("res", 1200)
sc.render.resolution_y = S.get("res", 1200)
sc.render.filepath = S["out"]
sc.render.image_settings.file_format = "PNG"
bpy.ops.render.render(write_still=True)
