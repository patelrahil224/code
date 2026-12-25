"""Blender studio render for one clock.

blender -b --factory-startup -P tools/render_blender.py -- scene.json
scene.json: {parts:[{file,color,finish,rot,z}], wall, standoff, size, samples, out}
Units: STL millimetres are imported at 0.001 (metres).
"""
import json
import math
import sys

import bpy
from mathutils import Vector

scene_file = sys.argv[sys.argv.index("--") + 1]
S = json.load(open(scene_file))
MM = 0.001


def hex_rgba(h):
    h = h.lstrip("#")
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    c = [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return (*c, 1.0)


FINISH = {
    "matte": dict(rough=0.75, metal=0.0, coat=0.0),
    "satin": dict(rough=0.45, metal=0.0, coat=0.0),
    "silk": dict(rough=0.28, metal=0.55, coat=0.2),
    "metal": dict(rough=0.30, metal=1.0, coat=0.0),
    "gloss": dict(rough=0.18, metal=0.0, coat=0.5),
    "clear": dict(rough=0.08, metal=0.0, coat=0.0, trans=1.0),
}


def material(name, color, finish):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    f = FINISH.get(finish, FINISH["matte"])
    b.inputs["Base Color"].default_value = hex_rgba(color)
    b.inputs["Roughness"].default_value = f["rough"]
    b.inputs["Metallic"].default_value = f["metal"]
    for key in ("Coat Weight", "Clearcoat"):
        if key in b.inputs:
            b.inputs[key].default_value = f["coat"]
            break
    if f.get("trans"):
        for key in ("Transmission Weight", "Transmission"):
            if key in b.inputs:
                b.inputs[key].default_value = 0.95
                break
        b.inputs["IOR"].default_value = 1.5
    return m


def import_stl(path):
    before = set(bpy.data.objects)
    try:
        bpy.ops.wm.stl_import(filepath=path)
    except Exception:
        bpy.ops.import_mesh.stl(filepath=path)
    obj = [o for o in bpy.data.objects if o not in before][0]
    return obj


bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene

for i, p in enumerate(S["parts"]):
    o = import_stl(p["file"])
    o.scale = (MM, MM, MM)
    o.rotation_euler = (0, 0, -math.radians(p["rot"]))
    o.location = (0, 0, p["z"] * MM)
    o.data.materials.clear()
    o.data.materials.append(material(f"m{i}", p["color"], p["finish"]))
    if hasattr(o.data, "use_auto_smooth"):
        o.data.use_auto_smooth = True
        o.data.auto_smooth_angle = math.radians(15)   # keep folds/facets crisp
        for poly in o.data.polygons:
            poly.use_smooth = True

size = S["size"] * MM
standoff = S["standoff"] * MM

# wall
bpy.ops.mesh.primitive_plane_add(size=size * 6, location=(0, 0, -standoff))
wall = bpy.context.active_object
wall.data.materials.append(material("wall", S["wall"], "matte"))

# camera: slightly below/left, long lens for a product look
cam_data = bpy.data.cameras.new("cam")
cam_data.lens = 85
cam = bpy.data.objects.new("cam", cam_data)
sc.collection.objects.link(cam)
dist = size * 3.05
cam.location = Vector((-dist * 0.10, -dist * 0.16, dist))


def look_at(obj, target, up=Vector((0, 1, 0))):
    """Aim obj's -Z at target with image-up = world +Y (no roll)."""
    from mathutils import Matrix
    f = (target - obj.location).normalized()
    r = f.cross(up).normalized()
    u = r.cross(f)
    obj.rotation_euler = Matrix((r, u, -f)).transposed().to_euler()


look_at(cam, Vector((0, 0, 0)))
sc.camera = cam

# key light: large area raking from upper-left (shows relief + shadows)
key_d = bpy.data.lights.new("key", "AREA")
key_d.energy = 38 * (size / 0.25) ** 2
key_d.size = size * 1.4
key = bpy.data.objects.new("key", key_d)
sc.collection.objects.link(key)
key.location = Vector((-size * 1.7, size * 1.9, size * 1.05))
key.rotation_euler = (Vector((0, 0, 0)) - key.location).to_track_quat("-Z", "Y").to_euler()

fill_d = bpy.data.lights.new("fill", "AREA")
fill_d.energy = 7 * (size / 0.25) ** 2
fill_d.size = size * 3
fill = bpy.data.objects.new("fill", fill_d)
sc.collection.objects.link(fill)
fill.location = Vector((size * 1.5, -size * 1.2, size * 2.5))
fill.rotation_euler = (Vector((0, 0, 0)) - fill.location).to_track_quat("-Z", "Y").to_euler()

world = bpy.data.worlds.new("w")
world.use_nodes = True
world.node_tree.nodes["Background"].inputs["Color"].default_value = (0.55, 0.55, 0.56, 1)
world.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.22
sc.world = world

sc.render.engine = "CYCLES"
sc.cycles.device = "CPU"
sc.cycles.samples = S["samples"]
# Ubuntu's Blender is built without OpenImageDenoise: use adaptive sampling,
# clamping and few bounces instead (relief objects need little GI).
sc.cycles.use_denoising = False
sc.cycles.use_adaptive_sampling = True
sc.cycles.adaptive_threshold = 0.02
sc.cycles.sample_clamp_indirect = 3.0
sc.cycles.max_bounces = 4
sc.cycles.diffuse_bounces = 2
sc.cycles.glossy_bounces = 2
sc.cycles.transmission_bounces = 4
sc.cycles.use_auto_tile = True
sc.render.threads_mode = "AUTO"
sc.view_settings.view_transform = "AgX" if "AgX" in [
    t.identifier for t in type(sc.view_settings).bl_rna.properties["view_transform"].enum_items] else "Filmic"
sc.view_settings.look = "AgX - Medium High Contrast" if sc.view_settings.view_transform == "AgX" else "Medium High Contrast"
sc.render.resolution_x = 1200
sc.render.resolution_y = 1200
sc.render.film_transparent = False
sc.render.filepath = S["out"]
sc.render.image_settings.file_format = "PNG"
bpy.ops.render.render(write_still=True)
