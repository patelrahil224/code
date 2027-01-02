"""Photoreal bathroom scene for one brushstand variant (Cycles + OIDN).

Runs in Blender 4.x, either as the blender binary or as the `bpy` module:
  blender -b --factory-startup -P render_bathroom_scene.py -- scene.json
  python3.11 render_bathroom_scene.py scene.json        (pip package bpy 4.2)
scene.json: {parts:[{file,color,finish,role}], out, samples, res:[w,h]}
STL millimetres become metres. The stand stands centred at x = y = 0 on
the counter top (z = 0); the wall is behind it at +y.
"""
import json
import math
import sys

import bpy  # noqa: I001  (bpy first: the module build provides bmesh after it)
import bmesh
from mathutils import Vector

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
S = json.load(open(argv[0]))
MM = 0.001
WALL_Y = 0.085


# ------------------------------------------------------------ helpers
def srgb(h):
    h = h.lstrip("#")
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c) + (1.0,)


def principled(name, color, rough=0.5, metal=0.0, coat=0.0, trans=0.0, ior=1.45, sss=0.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = srgb(color) if isinstance(color, str) else color
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    b.inputs["Coat Weight"].default_value = coat
    b.inputs["Transmission Weight"].default_value = trans
    b.inputs["IOR"].default_value = ior
    if sss:
        b.inputs["Subsurface Weight"].default_value = sss
        b.inputs["Subsurface Radius"].default_value = (0.004, 0.004, 0.004)
    return m


def nodes(m):
    return m.node_tree.nodes, m.node_tree.links


def obj_coords(m):
    n, _ = nodes(m)
    return n.new("ShaderNodeTexCoord").outputs["Object"]


def smooth(o, angle=35):
    with bpy.context.temp_override(object=o, active_object=o, selected_objects=[o],
                                   selected_editable_objects=[o]):
        try:
            bpy.ops.object.shade_smooth_by_angle(angle=math.radians(angle))
        except Exception:
            bpy.ops.object.shade_smooth()
            if hasattr(o.data, "use_auto_smooth"):
                o.data.use_auto_smooth = True
                o.data.auto_smooth_angle = math.radians(angle)


def import_stl(path):
    before = set(bpy.data.objects)
    try:
        bpy.ops.wm.stl_import(filepath=path)
    except Exception:
        bpy.ops.import_mesh.stl(filepath=path)
    return [o for o in bpy.data.objects if o not in before][0]


def cube(name, size, loc, mat, bevel=0.0):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc)
    o = bpy.context.active_object
    o.name = name
    o.scale = size
    bpy.ops.object.transform_apply(scale=True)
    if bevel:
        mod = o.modifiers.new("bevel", "BEVEL")
        mod.width = bevel
        mod.segments = 4
        smooth(o, 40)
    o.data.materials.append(mat)
    return o


def cyl(name, r, h, loc, mat, rot=(0, 0, 0), verts=96, bevel=0.0):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=h, location=loc, rotation=rot, vertices=verts)
    o = bpy.context.active_object
    o.name = name
    if bevel:
        mod = o.modifiers.new("bevel", "BEVEL")
        mod.width = bevel
        mod.segments = 3
    smooth(o, 40)
    o.data.materials.append(mat)
    return o


# ------------------------------------------------------------ materials
def shade(h, k):
    h = h.lstrip("#")
    return "#" + "".join(f"{max(0, min(255, round(int(h[i:i + 2], 16) * k))):02x}" for i in (0, 2, 4))


def tile_material(color="#EFEBE4"):
    """Hand-glazed finger tiles, 38 x 150 mm, stacked upright, with recessed grout."""
    m = principled("tiles", color, rough=0.12, coat=0.3)
    n, l = nodes(m)
    b = n["Principled BSDF"]
    sep = n.new("ShaderNodeSeparateXYZ")
    l.new(obj_coords(m), sep.inputs[0])
    comb = n.new("ShaderNodeCombineXYZ")
    l.new(sep.outputs["X"], comb.inputs["X"])
    l.new(sep.outputs["Z"], comb.inputs["Y"])
    br = n.new("ShaderNodeTexBrick")
    br.offset = 0.0
    br.inputs["Scale"].default_value = 1.0
    br.inputs["Brick Width"].default_value = 0.038
    br.inputs["Row Height"].default_value = 0.150
    br.inputs["Mortar Size"].default_value = 0.0012
    br.inputs["Mortar Smooth"].default_value = 0.6
    br.inputs["Color1"].default_value = srgb(shade(color, 1.10))
    br.inputs["Color2"].default_value = srgb(shade(color, 0.86))
    br.inputs["Mortar"].default_value = srgb("#DDD5C8")
    l.new(comb.outputs[0], br.inputs["Vector"])
    l.new(br.outputs["Color"], b.inputs["Base Color"])
    rmix = n.new("ShaderNodeMapRange")
    rmix.inputs["To Min"].default_value = 0.10
    rmix.inputs["To Max"].default_value = 0.85
    l.new(br.outputs["Fac"], rmix.inputs["Value"])
    l.new(rmix.outputs["Result"], b.inputs["Roughness"])
    # handmade waviness on the glaze + grout recess
    noise = n.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = 18.0
    l.new(comb.outputs[0], noise.inputs["Vector"])
    add = n.new("ShaderNodeMath")
    add.operation = "MULTIPLY_ADD"
    add.inputs[1].default_value = 0.25
    l.new(noise.outputs["Fac"], add.inputs[0])
    l.new(br.outputs["Fac"], add.inputs[2])
    inv = n.new("ShaderNodeMath")
    inv.operation = "SUBTRACT"
    inv.inputs[0].default_value = 1.0
    l.new(add.outputs[0], inv.inputs[1])
    bump = n.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.35
    bump.inputs["Distance"].default_value = 0.002
    l.new(inv.outputs[0], bump.inputs["Height"])
    l.new(bump.outputs[0], b.inputs["Normal"])
    return m


def quartz_material():
    """Honed white quartz with soft grey veining."""
    m = principled("quartz", "#ECEAE6", rough=0.22, coat=0.15)
    n, l = nodes(m)
    b = n["Principled BSDF"]
    noise = n.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = 2.2
    noise.inputs["Detail"].default_value = 12
    noise.inputs["Distortion"].default_value = 3.5
    l.new(obj_coords(m), noise.inputs["Vector"])
    wave = n.new("ShaderNodeTexWave")
    wave.inputs["Scale"].default_value = 1.4
    wave.inputs["Distortion"].default_value = 9
    wave.inputs["Detail"].default_value = 6
    l.new(noise.outputs["Color"], wave.inputs["Vector"])
    ramp = n.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].position = 0.0
    ramp.color_ramp.elements[0].color = srgb("#B9B5AE")
    ramp.color_ramp.elements[1].position = 0.12
    ramp.color_ramp.elements[1].color = srgb("#EEECE8")
    l.new(wave.outputs["Fac"], ramp.inputs["Fac"])
    l.new(ramp.outputs["Color"], b.inputs["Base Color"])
    speck = n.new("ShaderNodeTexVoronoi")
    speck.inputs["Scale"].default_value = 900
    l.new(obj_coords(m), speck.inputs["Vector"])
    bump = n.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.03
    l.new(speck.outputs["Distance"], bump.inputs["Height"])
    l.new(bump.outputs[0], b.inputs["Normal"])
    return m


def oak_material():
    """Oiled light oak, grain along x."""
    m = principled("oak", "#C9A27A", rough=0.42, coat=0.25)
    n, l = nodes(m)
    b = n["Principled BSDF"]
    mapping = n.new("ShaderNodeMapping")
    mapping.inputs["Scale"].default_value = (1.4, 22.0, 22.0)   # long grain along x
    l.new(obj_coords(m), mapping.inputs["Vector"])
    noise = n.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = 3.0
    noise.inputs["Detail"].default_value = 8
    noise.inputs["Distortion"].default_value = 0.6
    l.new(mapping.outputs[0], noise.inputs["Vector"])
    wave = n.new("ShaderNodeTexWave")
    wave.wave_type = "RINGS"
    wave.inputs["Scale"].default_value = 2.5
    wave.inputs["Distortion"].default_value = 6
    wave.inputs["Detail"].default_value = 3
    l.new(noise.outputs["Color"], wave.inputs["Vector"])
    ramp = n.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].color = srgb("#A87A4F")
    ramp.color_ramp.elements[1].color = srgb("#C99D70")
    l.new(wave.outputs["Fac"], ramp.inputs["Fac"])
    l.new(ramp.outputs["Color"], b.inputs["Base Color"])
    bump = n.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.08
    l.new(wave.outputs["Fac"], bump.inputs["Height"])
    l.new(bump.outputs[0], b.inputs["Normal"])
    return m


def marble_material():
    """Honed cream marble: broad soft veins, fine dark hairlines along them, a faint warm cloud."""
    m = principled("marble", "#EFE9DF", rough=0.20, coat=0.25)
    n, l = nodes(m)
    b = n["Principled BSDF"]
    mapping = n.new("ShaderNodeMapping")
    mapping.inputs["Rotation"].default_value = (0, 0, math.radians(-32))
    mapping.inputs["Scale"].default_value = (1.0, 2.1, 1.0)     # veins run diagonally
    l.new(obj_coords(m), mapping.inputs["Vector"])

    def ridge(scale, detail, distortion, width, strength):
        """1 on the zero line of a noise field, falling to 0 at `width`: a vein of changing thickness."""
        t = n.new("ShaderNodeTexNoise")
        t.inputs["Scale"].default_value = scale
        t.inputs["Detail"].default_value = detail
        t.inputs["Distortion"].default_value = distortion
        l.new(mapping.outputs[0], t.inputs["Vector"])
        sub = n.new("ShaderNodeMath")
        sub.operation = "SUBTRACT"
        sub.inputs[1].default_value = 0.5
        l.new(t.outputs["Fac"], sub.inputs[0])
        ab = n.new("ShaderNodeMath")
        ab.operation = "ABSOLUTE"
        l.new(sub.outputs[0], ab.inputs[0])
        mr = n.new("ShaderNodeMapRange")
        mr.interpolation_type = "SMOOTHSTEP"
        mr.inputs["From Max"].default_value = width
        mr.inputs["To Min"].default_value = strength
        mr.inputs["To Max"].default_value = 0.0
        l.new(ab.outputs[0], mr.inputs["Value"])
        return mr.outputs["Result"]

    def layer(below, fac, color):
        mix = n.new("ShaderNodeMixRGB")
        l.new(fac, mix.inputs[0])
        if isinstance(below, str):
            mix.inputs[1].default_value = srgb(below)
        else:
            l.new(below, mix.inputs[1])
        mix.inputs[2].default_value = srgb(color)
        return mix.outputs[0]

    c = layer("#EFE9DF", ridge(1.5, 3, 0.5, 0.20, 0.45), "#DFD4C4")
    c = layer(c, ridge(1.7, 7, 0.7, 0.032, 0.42), "#A89F93")
    c = layer(c, ridge(1.7, 7, 0.7, 0.007, 0.38), "#7D756B")
    c = layer(c, ridge(4.5, 6, 0.6, 0.008, 0.28), "#B89A70")
    l.new(c, b.inputs["Base Color"])
    return m


def plaster_material():
    """Limewash plaster: soft, cloudy, matte."""
    m = principled("plaster", "#D9CCBB", rough=0.92)
    n, l = nodes(m)
    b = n["Principled BSDF"]
    co = obj_coords(m)
    noise = n.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = 2.5
    noise.inputs["Detail"].default_value = 10
    noise.inputs["Roughness"].default_value = 0.65
    l.new(co, noise.inputs["Vector"])
    ramp = n.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].position = 0.3
    ramp.color_ramp.elements[0].color = srgb("#CDBEAB")
    ramp.color_ramp.elements[1].position = 0.75
    ramp.color_ramp.elements[1].color = srgb("#E3D9CC")
    l.new(noise.outputs["Fac"], ramp.inputs["Fac"])
    l.new(ramp.outputs["Color"], b.inputs["Base Color"])
    bump = n.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.15
    l.new(noise.outputs["Fac"], bump.inputs["Height"])
    l.new(bump.outputs[0], b.inputs["Normal"])
    return m


def petg_material(color):
    """Satin PETG with 0.2 mm layer lines (bump along z)."""
    m = principled("petg", color, rough=0.38, coat=0.15)
    n, l = nodes(m)
    b = n["Principled BSDF"]
    wave = n.new("ShaderNodeTexWave")
    wave.wave_type = "BANDS"
    wave.bands_direction = "Z"
    # object coords are STL millimetres; Blender bands = sin(20 * scale * z),
    # so a 0.2 mm layer period needs scale = 2 pi / (20 * 0.2) = pi / 2
    wave.inputs["Scale"].default_value = math.pi / 2
    wave.inputs["Distortion"].default_value = 0.0
    l.new(obj_coords(m), wave.inputs["Vector"])
    bump = n.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.12
    bump.inputs["Distance"].default_value = 0.00005
    l.new(wave.outputs["Fac"], bump.inputs["Height"])
    l.new(bump.outputs[0], b.inputs["Normal"])
    return m


def towel_material(color):
    m = principled("towel", color, rough=0.95, sss=0.05)
    n, l = nodes(m)
    b = n["Principled BSDF"]
    b.inputs["Sheen Weight"].default_value = 0.6
    noise = n.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = 900
    noise.inputs["Detail"].default_value = 4
    l.new(obj_coords(m), noise.inputs["Vector"])
    bump = n.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.5
    l.new(noise.outputs["Fac"], bump.inputs["Height"])
    l.new(bump.outputs[0], b.inputs["Normal"])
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


FIN = {"matte": (0.55, 0.0), "satin": (0.35, 0.1), "gloss": (0.15, 0.5)}

# ------------------------------------------------------------ scene
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene

# objects from the build: the stand and its props
lo, hi = Vector((1e9,) * 3), Vector((-1e9,) * 3)
for i, p in enumerate(S["parts"]):
    o = import_stl(p["file"])
    o.scale = (MM, MM, MM)
    if p.get("role") == "stand":
        mat = petg_material(p["color"])
        if p.get("finish") == "metal":   # silk-gold filament change
            b_ = mat.node_tree.nodes["Principled BSDF"]
            b_.inputs["Metallic"].default_value = 0.70
            b_.inputs["Roughness"].default_value = 0.28
        if p.get("texture") == "stone":
            add_stone(mat)
        smooth(o, 28)
        for v in o.data.vertices:
            w = v.co * MM
            lo = Vector(map(min, lo, w))
            hi = Vector(map(max, hi, w))
    elif p["finish"] == "metal":   # silk-gold accent: satin metal
        mat = principled(f"p{i}", p["color"], rough=0.28, metal=0.70)
        smooth(o, 32)
    else:
        r, c = FIN.get(p["finish"], FIN["satin"])
        mat = principled(f"p{i}", p["color"], rough=r, coat=c)
        smooth(o, 32)
    o.data.materials.clear()
    o.data.materials.append(mat)

LUXE = S.get("style") == "luxe"
# counter: 30 mm oiled oak top (or honed marble) with an eased front edge
cube("counter", (2.4, 0.62, 0.03), (0, WALL_Y - 0.31, -0.015),
     marble_material() if LUXE else oak_material(), bevel=0.003)
# tiled wall
tiles = tile_material(S.get("tiles", "#EFEBE4"))
cube("wall", (2.4, 0.02, 1.6), (0, WALL_Y + 0.01, 0.8), tiles)
# side wall far left (window reveal) so the light has a source edge
side = cube("sidewall", (0.02, 1.2, 1.6), (-1.0, WALL_Y - 0.6, 0.8), principled("paint", "#E9E4DC", rough=0.8))
side.visible_shadow = False      # the sun comes through it

# vessel basin with a wall-mounted chrome spout
ceramic = (principled("stone", "#E6DCCB", rough=0.45, coat=0.1) if LUXE
           else principled("ceramic", "#F7F6F3", rough=0.06, coat=0.6))
bm = bmesh.new()
bmesh.ops.create_uvsphere(bm, u_segments=96, v_segments=48, radius=1.0)
bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z > 0.02], context="VERTS")
me = bpy.data.meshes.new("basin")
bm.to_mesh(me)
basin = bpy.data.objects.new("basin", me)
sc.collection.objects.link(basin)
basin.scale = (0.21, 0.17, 0.13)
basin.location = (0.42, -0.14, 0.13)
sol = basin.modifiers.new("solid", "SOLIDIFY")
sol.thickness = 0.06
sol.offset = 1
basin.modifiers.new("sub", "SUBSURF").levels = 1
basin.data.materials.append(ceramic)
smooth(basin, 60)
chrome = (principled("brass", "#C9A66B", rough=0.3, metal=1.0) if LUXE
          else principled("chrome", "#E8E8E8", rough=0.06, metal=1.0))
cyl("rosette", 0.03, 0.012, (0.42, WALL_Y - 0.006, 0.26), chrome, rot=(math.pi / 2, 0, 0), bevel=0.002)
cyl("spout", 0.011, 0.19, (0.42, WALL_Y - 0.095, 0.26), chrome, rot=(math.pi / 2, 0, 0), bevel=0.002)
cyl("spout_tip", 0.0115, 0.02, (0.42, WALL_Y - 0.19, 0.254), chrome, rot=(0, 0, 0), bevel=0.002)
cyl("lever_base", 0.022, 0.03, (0.42, WALL_Y - 0.015, 0.34), chrome, rot=(math.pi / 2, 0, 0), bevel=0.002)
cyl("lever", 0.006, 0.09, (0.42, WALL_Y - 0.03, 0.385), chrome, bevel=0.002)

# stacked hand towels and an amber glass soap dispenser on the left
cube("towel1", (0.20, 0.15, 0.040), (-0.36, -0.02, 0.020),
     towel_material("#B9AA92" if LUXE else "#8E9A86"), bevel=0.014)
cube("towel2", (0.20, 0.15, 0.040), (-0.36, -0.022, 0.060),
     towel_material("#E6DED1" if LUXE else "#D9D2C5"), bevel=0.014)
amber = (principled("blackceramic", "#1E1D1B", rough=0.55) if LUXE
         else principled("amber", (0.62, 0.30, 0.05, 1), rough=0.03, trans=1.0, ior=1.5))
bottle = cyl("bottle", 0.034, 0.13, (-0.205, 0.03, 0.065), amber, verts=96, bevel=0.012)
liquid = principled("soap", (0.85, 0.70, 0.45, 1), rough=0.05, trans=0.9, ior=1.4)
cyl("soap", 0.029, 0.085, (-0.205, 0.03, 0.047), liquid, verts=64)
black = chrome if LUXE else principled("pump", "#1C1C1C", rough=0.35)
cyl("collar", 0.016, 0.02, (-0.205, 0.03, 0.14), black, bevel=0.003)
cyl("stem", 0.006, 0.03, (-0.205, 0.03, 0.164), black)
cube("head", (0.022, 0.05, 0.014), (-0.205, 0.016, 0.182), black, bevel=0.004)

# ------------------------------------------------------------ light
def area(name, energy, size, loc, kelvin_rgb, target):
    d = bpy.data.lights.new(name, "AREA")
    d.energy = energy
    d.shape = "RECTANGLE"
    d.size, d.size_y = size
    d.color = kelvin_rgb
    o = bpy.data.objects.new(name, d)
    sc.collection.objects.link(o)
    o.location = loc
    o.rotation_euler = (Vector(target) - o.location).to_track_quat("-Z", "Y").to_euler()
    return o


centre = (lo + hi) / 2
area("window", 34, (1.1, 1.3), (-0.98, -0.45, 0.75), (0.93, 0.97, 1.0), (0, 0, 0.08))
# low sun through that window: crisp relief, long soft shadows
sl = bpy.data.lights.new("sun", "SUN")
sl.energy, sl.angle, sl.color = 4.2, math.radians(2.4), (1.0, 0.92, 0.80)
so = bpy.data.objects.new("sun", sl)
sc.collection.objects.link(so)
so.rotation_euler = Vector((0.80, 0.50, -0.60)).to_track_quat("-Z", "Y").to_euler()
area("ceiling", 12, (0.6, 0.6), (0.1, -0.5, 1.45), (1.0, 0.86, 0.70), (0, 0, 0))
area("bounce", 10, (1.5, 0.8), (0.6, -1.4, 0.4), (1.0, 0.95, 0.9), (0, 0, 0.1))

world = bpy.data.worlds.new("w")
world.use_nodes = True
bg = world.node_tree.nodes["Background"]
bg.inputs["Color"].default_value = (0.78, 0.80, 0.84, 1)
bg.inputs["Strength"].default_value = 0.35
sc.world = world

# ------------------------------------------------------------ camera
cam_d = bpy.data.cameras.new("cam")
cam_d.lens = 50
cam_d.dof.use_dof = True
cam_d.dof.aperture_fstop = 3.5
cam = bpy.data.objects.new("cam", cam_d)
sc.collection.objects.link(cam)
target = Vector((centre.x + 0.01, centre.y, 0.095))
az, el = math.radians(-26), math.radians(21)
dist = S.get("dist", 0.66)
cam.location = target + Vector((math.sin(az) * math.cos(el), -math.cos(az) * math.cos(el), math.sin(el))) * dist
cam.rotation_euler = (target - cam.location).to_track_quat("-Z", "Y").to_euler()
cam_d.dof.focus_distance = (Vector((0, -0.02, 0.08)) - cam.location).length
sc.camera = cam

# ------------------------------------------------------------ render
sc.render.engine = "CYCLES"
sc.cycles.device = "CPU"
sc.cycles.samples = S.get("samples", 160)
sc.cycles.use_adaptive_sampling = True
sc.cycles.adaptive_threshold = 0.05
sc.cycles.use_denoising = True
try:
    sc.cycles.denoiser = "OPENIMAGEDENOISE"
except Exception:
    pass
sc.cycles.max_bounces = 8
sc.cycles.transmission_bounces = 8
sc.cycles.sample_clamp_indirect = 6
sc.view_settings.view_transform = "Khronos PBR Neutral"     # true filament colours
sc.view_settings.look = "None"
sc.view_settings.exposure = S.get("exposure", -1.15)
sc.render.resolution_x, sc.render.resolution_y = S.get("res", [1600, 1200])
sc.render.filepath = S["out"]
sc.render.image_settings.file_format = "JPEG"
sc.render.image_settings.quality = 92
bpy.ops.render.render(write_still=True)
print("wrote", S["out"])
