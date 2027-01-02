"""Product photo of one brushstand variant (Cycles + OIDN).

Runs with the `bpy` pip module or inside Blender 4.2+; started by render.py.
scene.json: {parts:[{file,color,finish,texture,role}], out, view, res:[w,h],
             samples, backdrop, plinth: false to leave the round plinth out}
STL millimetres are imported at 0.001 (metres). z is up, the front is -y.
Materials, light and colour handling come from tools/studio.py.
"""
import json
import math
import sys
from pathlib import Path

import bpy
from mathutils import Matrix, Vector

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
import studio as st  # noqa: E402

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
S = json.load(open(argv[0]))
MM = 0.001
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene


def stone(m, color):
    """Stone-fill filament: fine dark flecks and soft clouding (object space is STL mm)."""
    nt, lk = m.node_tree.nodes, m.node_tree.links
    co = nt.new("ShaderNodeTexCoord").outputs["Object"]
    vor = nt.new("ShaderNodeTexVoronoi")
    vor.inputs["Scale"].default_value = 1.5
    lk.new(co, vor.inputs["Vector"])
    r = nt.new("ShaderNodeValToRGB")
    c = st.srgb(color)
    r.color_ramp.elements[0].position, r.color_ramp.elements[0].color = 0.0, (*[x * 0.42 for x in c[:3]], 1)
    r.color_ramp.elements[1].position, r.color_ramp.elements[1].color = 0.10, c
    lk.new(vor.outputs["Distance"], r.inputs["Fac"])
    lk.new(r.outputs["Color"], nt["Principled BSDF"].inputs["Base Color"])


lo, hi = Vector((1e9,) * 3), Vector((-1e9,) * 3)
slo, shi = lo.copy(), hi.copy()
for i, p in enumerate(S["parts"]):
    before = set(bpy.data.objects)
    bpy.ops.wm.stl_import(filepath=p["file"])
    o = next(x for x in bpy.data.objects if x not in before)
    o.scale = (MM, MM, MM)
    st.smooth(o, 32)
    m = st.filament(f"m{i}", p["color"], p["finish"], 0.3)
    if p.get("texture") == "stone":
        stone(m, p["color"])
    o.data.materials.clear()
    o.data.materials.append(m)
    a, b = st.bounds([o])
    lo, hi = Vector(map(min, lo, a)), Vector(map(max, hi, b))
    if p.get("role") == "stand":
        slo, shi = Vector(map(min, slo, a)), Vector(map(max, shi, b))

empty = S.get("view") == "empty"
c = (slo + shi) / 2
w_st = max(shi.x - slo.x, shi.y - slo.y)

# set: a round stone plinth on a seamless painted sweep
tone = S.get("backdrop", "#D8CDBD")
bpy.ops.mesh.primitive_plane_add(size=1)
bd = bpy.context.active_object
bpy.ops.object.mode_set(mode="EDIT")
bpy.ops.mesh.subdivide(number_cuts=60)
bpy.ops.object.mode_set(mode="OBJECT")
ROUND = S.get("plinth", True) is not False   # a wide row of stands goes without the plinth
T = 0.022 if ROUND else 0.0                  # plinth thickness
for v in bd.data.vertices:
    x, y = v.co.x * 5, v.co.y * 5
    d = y - (c.y + 0.26)
    v.co = (x, y, -T + (0 if d < 0 else d * d * 1.9 if d < 0.34 else 0.2196 + (d - 0.34) * 1.292))
st.smooth(bd, 180)
bd.data.materials.append(st.paint(tone, 0.6))
r_pl = w_st * 0.5 + 0.030
m_pl, b_pl = st.principled("plinth", "#EFE8DC", 0.5)
bpy.ops.mesh.primitive_cylinder_add(radius=r_pl, depth=max(T, 0.001), location=(c.x, c.y, -T / 2 - 0.0002), vertices=192)
pl = bpy.context.active_object
pl.hide_render = not ROUND
mod = pl.modifiers.new("b", "BEVEL")
mod.width, mod.segments, mod.limit_method = 0.003, 4, "ANGLE"
st.smooth(pl, 40)
pl.data.materials.append(m_pl)

# camera
res = S["res"]
lens = 85
az, el = math.radians(S.get("az", -28)), math.radians(S.get("el", 30 if empty else 15))
right = Vector((math.cos(az), math.sin(az), 0))
fwd = Vector((math.sin(az) * math.cos(el), -math.cos(az) * math.cos(el), math.sin(el)))      # subject -> camera
up = Vector((-math.sin(az) * math.sin(el), math.cos(az) * math.sin(el), math.cos(el)))
pts = [Vector((x, y, z)) for x in (lo.x, hi.x) for y in (lo.y, hi.y) for z in (lo.z, hi.z)]
pts += [Vector((c.x, c.y, 0)) + Vector((math.cos(a), math.sin(a), 0)) * r_pl for a in [k * math.pi / 8 for k in range(16)]] if ROUND else []
# perspective fit: move and centre the camera until every point fills FILL of the frame
FILL = 0.86
tx, ty = lens / 36, lens / 36 * res[0] / res[1]          # focal length in frame widths / heights
cu = cv = 0.0
dist = 1.0
for _ in range(40):
    q = [(p.dot(right) - cu, p.dot(up) - cv, dist - p.dot(fwd)) for p in pts]
    u0, u1 = min(a / d for a, _, d in q) * tx, max(a / d for a, _, d in q) * tx
    v0, v1 = min(b / d for _, b, d in q) * ty, max(b / d for _, b, d in q) * ty
    cu += (u0 + u1) / 2 * dist / tx
    cv += (v0 + v1) / 2 * dist / ty
    dist *= max(u1 - u0, v1 - v0) / FILL
mid = right * cu + up * cv
cd = bpy.data.cameras.new("cam")
cd.lens, cd.sensor_width, cd.sensor_fit, cd.clip_start = lens, 36, "HORIZONTAL", 0.01
cam = bpy.data.objects.new("cam", cd)
sc.collection.objects.link(cam)
cam.location = mid + fwd * dist
cam.rotation_euler = Matrix((right, up, fwd)).transposed().to_euler()
cd.dof.use_dof = True
cd.dof.aperture_fstop = 8
cd.dof.focus_distance = (cam.location - Vector((c.x, slo.y, c.z))).dot(fwd)
sc.camera = cam

# light: low window sun from the left, sky dome, soft front fill
w = bpy.data.worlds.new("w")
if w.node_tree is None:
    w.use_nodes = True
nt, lk = w.node_tree.nodes, w.node_tree.links
sep = nt.new("ShaderNodeSeparateXYZ")
lk.new(nt.new("ShaderNodeTexCoord").outputs["Generated"], sep.inputs[0])
ramp = nt.new("ShaderNodeValToRGB")
ramp.color_ramp.elements[0].position, ramp.color_ramp.elements[0].color = 0.0, (0.30, 0.30, 0.33, 1)
ramp.color_ramp.elements[1].position, ramp.color_ramp.elements[1].color = 0.8, (0.95, 0.97, 1.0, 1)
lk.new(sep.outputs["Z"], ramp.inputs["Fac"])
lk.new(ramp.outputs["Color"], nt["Background"].inputs["Color"])
nt["Background"].inputs["Strength"].default_value = 0.42
sc.world = w
st.sun(Vector((0.86, 0.52, -0.62)), 4.0, 2.6)


def area(energy, size, loc, color=(1, 1, 1)):
    d = bpy.data.lights.new("a", "AREA")
    d.energy, d.size, d.color = energy, size, color
    o = bpy.data.objects.new("a", d)
    sc.collection.objects.link(o)
    o.location = Vector(loc) + c
    o.rotation_euler = (-Vector(loc)).to_track_quat("-Z", "Y").to_euler()


area(3.0, 0.7, (-0.55, -0.75, 0.75))
area(1.6, 0.9, (0.95, -0.55, 0.45), (0.88, 0.93, 1.0))

st.render_settings({"kind": "product", "samples": S["samples"], "res": res, "out": S["out"], "exposure": S.get("exposure", -0.45)})
bpy.ops.render.render(write_still=True)
