"""HOLM render scene (Cycles). Called by render.py:  python render_scene.py scene.json
Input geometry is in millimetres, the scene is in metres."""
import json
import math
import random
import sys

import bpy
import bmesh
import numpy as np
from mathutils import Matrix, Vector

S = json.load(open(sys.argv[-1]))
MM = 0.001
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
rnd = random.Random(S.get("seed", 3))


# ------------------------------------------------------------ helpers
def srgb(h):
    h = h.lstrip("#")
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c) + (1.0,)


def principled(name, color, rough=0.5, metal=0.0, coat=0.0, trans=0.0, ior=1.45, sheen=0.0, emit=0.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = srgb(color) if isinstance(color, str) else color
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    b.inputs["Coat Weight"].default_value = coat
    b.inputs["Transmission Weight"].default_value = trans
    b.inputs["IOR"].default_value = ior
    b.inputs["Sheen Weight"].default_value = sheen
    if emit:
        b.inputs["Emission Color"].default_value = srgb(color)
        b.inputs["Emission Strength"].default_value = emit
    return m


class N:
    """Tiny node-graph helper."""
    def __init__(self, m):
        self.n, self.l = m.node_tree.nodes, m.node_tree.links
        self.b = self.n["Principled BSDF"]

    def new(self, t, **kw):
        q = self.n.new(t)
        for k, v in kw.items():
            if k.startswith("_"):
                setattr(q, k[1:], v)
            else:
                q.inputs[k.replace("__", " ")].default_value = v
        return q

    def link(self, a, b):
        self.l.new(a, b)

    def math(self, op, a, b=0.0):
        q = self.n.new("ShaderNodeMath")
        q.operation = op
        for i, v in enumerate((a, b)):
            if hasattr(v, "links"):
                self.l.new(v, q.inputs[i])
            else:
                q.inputs[i].default_value = v
        return q.outputs[0]

    def bump(self, h, strength, dist=0.001):
        q = self.new("ShaderNodeBump", Strength=strength, Distance=dist)
        self.l.new(h, q.inputs["Height"])
        self.l.new(q.outputs[0], self.b.inputs["Normal"])

    def ramp(self, f, stops):
        q = self.n.new("ShaderNodeValToRGB")
        e = q.color_ramp.elements
        while len(e) < len(stops):
            e.new(0.5)
        for i, (p, c) in enumerate(stops):
            e[i].position, e[i].color = p, srgb(c) if isinstance(c, str) else c
        self.l.new(f, q.inputs["Fac"])
        return q.outputs["Color"]


def wood(name, light, dark, lamella=0.0, rough=0.5, scale=1.0, ply=False):
    """Oiled timber, grain along object x. lamella > 0: edge-glued staves."""
    m = principled(name, light, rough=rough)
    g = N(m)
    tc = g.new("ShaderNodeTexCoord").outputs["Object"]
    oi = g.new("ShaderNodeObjectInfo").outputs["Random"]
    sep = g.new("ShaderNodeSeparateXYZ")
    g.link(tc, sep.inputs[0])
    x, y, z = sep.outputs
    shift = g.math("MULTIPLY", oi, 37.0)
    tone = None
    if lamella:
        idx = g.math("FLOOR", g.math("DIVIDE", g.math("ADD", y, 10.0), lamella))
        # staves are also butt-jointed along their length
        wn0 = g.new("ShaderNodeTexWhiteNoise", _noise_dimensions="1D")
        g.link(g.math("ADD", idx, shift), wn0.inputs["W"])
        seg = g.math("FLOOR", g.math("ADD", g.math("DIVIDE", g.math("ADD", x, 10.0), 0.62), wn0.outputs["Value"]))
        wn = g.new("ShaderNodeTexWhiteNoise", _noise_dimensions="2D")
        cb = g.new("ShaderNodeCombineXYZ")
        g.link(g.math("ADD", idx, shift), cb.inputs[0])
        g.link(seg, cb.inputs[1])
        g.link(cb.outputs[0], wn.inputs["Vector"])
        tone = wn.outputs["Value"]
        shift = g.math("ADD", shift, g.math("MULTIPLY", tone, 53.0))
    cmb = g.new("ShaderNodeCombineXYZ")
    g.link(g.math("ADD", g.math("MULTIPLY", x, 1.3 * scale), shift), cmb.inputs[0])
    g.link(g.math("ADD", g.math("MULTIPLY", y, 16.0 * scale), shift), cmb.inputs[1])
    g.link(g.math("MULTIPLY", z, 16.0 * scale), cmb.inputs[2])
    n1 = g.new("ShaderNodeTexNoise", Scale=1.0, Detail=3.0, Roughness=0.5, Distortion=0.25)
    g.link(cmb.outputs[0], n1.inputs["Vector"])
    rings = g.math("PINGPONG", g.math("MULTIPLY", n1.outputs["Fac"], 9.0), 1.0)
    fib = g.new("ShaderNodeCombineXYZ")
    g.link(g.math("MULTIPLY", x, 9.0), fib.inputs[0])
    g.link(g.math("MULTIPLY", y, 420.0), fib.inputs[1])
    g.link(g.math("MULTIPLY", z, 420.0), fib.inputs[2])
    n2 = g.new("ShaderNodeTexNoise", Scale=1.0, Detail=3.0)
    g.link(fib.outputs[0], n2.inputs["Vector"])
    f = g.math("ADD", g.math("MULTIPLY", rings, 0.62), g.math("MULTIPLY", n2.outputs["Fac"], 0.38))
    col = g.ramp(f, [(0.12, light), (0.95, dark)])
    var = g.math("ADD", g.math("MULTIPLY", tone if tone is not None else oi, 0.20), 0.90)
    hsv = g.new("ShaderNodeHueSaturation")
    g.link(var, hsv.inputs["Value"])
    g.link(col, hsv.inputs["Color"])
    out = hsv.outputs["Color"]
    if ply:          # veneer layers on the edges
        geo = g.new("ShaderNodeNewGeometry")
        st = g.math("PINGPONG", g.math("MULTIPLY", z, 1000 / 1.3), 1.0)
        edge = g.new("ShaderNodeTexCoord").outputs["Normal"]
        es = g.new("ShaderNodeSeparateXYZ")
        g.link(edge, es.inputs[0])
        side = g.math("LESS_THAN", g.math("ABSOLUTE", es.outputs[2]), 0.5)
        mix = g.new("ShaderNodeMix", _data_type="RGBA")
        g.link(g.math("MULTIPLY", side, g.math("MULTIPLY", g.math("GREATER_THAN", st, 0.5), 0.55)), mix.inputs["Factor"])
        g.link(out, mix.inputs[6])
        mix.inputs[7].default_value = srgb("#8A5F3A")
        out = mix.outputs[2]
    g.link(out, g.b.inputs["Base Color"])
    g.bump(f, 0.06, 0.0004)
    return m


def plastic(name, color, up=(0, 0, 1), layers=False, rough=0.52):
    """Matte PETG. layers=True draws the 0.2 mm print layers (close-ups)."""
    m = principled(name, color, rough=rough, coat=0.0)
    g = N(m)
    co = g.new("ShaderNodeTexCoord").outputs["Object"]
    if layers:
        dot = g.new("ShaderNodeVectorMath", _operation="DOT_PRODUCT")
        g.link(co, dot.inputs[0])
        dot.inputs[1].default_value = up
        # object coordinates are metres: 0.2 mm layers
        w = g.math("SINE", g.math("MULTIPLY", dot.outputs["Value"], 2 * math.pi / 0.0002))
        g.bump(w, 0.22, 0.00006)
    else:
        n = g.new("ShaderNodeTexNoise", Scale=900.0, Detail=2.0)
        g.link(co, n.inputs["Vector"])
        g.bump(n.outputs["Fac"], 0.10, 0.0002)
    return m


def fabric(name, color, scale=1600, strength=0.35, rough=0.95):
    m = principled(name, color, rough=rough, sheen=0.35)
    g = N(m)
    co = g.new("ShaderNodeTexCoord").outputs["Object"]
    n = g.new("ShaderNodeTexNoise", Scale=float(scale), Detail=3.0)
    g.link(co, n.inputs["Vector"])
    g.bump(n.outputs["Fac"], strength, 0.0006)
    big = g.new("ShaderNodeTexNoise", Scale=6.0, Detail=4.0)
    g.link(co, big.inputs["Vector"])
    hsv = g.new("ShaderNodeHueSaturation")
    hsv.inputs["Color"].default_value = srgb(color)
    g.link(g.math("ADD", g.math("MULTIPLY", big.outputs["Fac"], 0.3), 0.85), hsv.inputs["Value"])
    g.link(hsv.outputs["Color"], g.b.inputs["Base Color"])
    return m


def plaster(name, color, strength=0.10):
    m = principled(name, color, rough=0.93)
    g = N(m)
    co = g.new("ShaderNodeTexCoord").outputs["Object"]
    n = g.new("ShaderNodeTexNoise", Scale=1.7, Detail=9.0, Roughness=0.62)
    g.link(co, n.inputs["Vector"])
    hsv = g.new("ShaderNodeHueSaturation")
    hsv.inputs["Color"].default_value = srgb(color)
    g.link(g.math("ADD", g.math("MULTIPLY", n.outputs["Fac"], 0.16), 0.92), hsv.inputs["Value"])
    g.link(hsv.outputs["Color"], g.b.inputs["Base Color"])
    f = g.new("ShaderNodeTexNoise", Scale=70.0, Detail=6.0)
    g.link(co, f.inputs["Vector"])
    g.bump(f.outputs["Fac"], strength, 0.002)
    return m


def floor_wood(name, light, dark, w=0.14, L=1.7):
    """Wide planks along x."""
    m = wood(name, light, dark, lamella=w, rough=0.42, scale=0.55)
    return m


def smooth(o, angle=32):
    with bpy.context.temp_override(object=o, active_object=o, selected_objects=[o], selected_editable_objects=[o]):
        bpy.ops.object.shade_smooth_by_angle(angle=math.radians(angle))


def link(o, mat=None):
    sc.collection.objects.link(o)
    if mat is not None:
        o.data.materials.append(mat)
    return o


def mesh_obj(name, verts, faces, mat=None, sm=32, loc=(0, 0, 0)):
    me = bpy.data.meshes.new(name)
    me.from_pydata([tuple(map(float, v)) for v in verts], [], [tuple(map(int, f)) for f in faces])
    me.update()
    o = link(bpy.data.objects.new(name, me), mat)
    o.location = loc
    if sm:
        smooth(o, sm)
    return o


def box(size, loc, mat, bevel=0.0, rz=0.0, M=None, seg=3):
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    bmesh.ops.scale(bm, vec=size, verts=bm.verts)
    if bevel:
        bmesh.ops.bevel(bm, geom=list(bm.edges), offset=min(bevel, min(size) * 0.49), segments=seg, affect="EDGES", profile=0.5)
    me = bpy.data.meshes.new("box")
    bm.to_mesh(me)
    o = link(bpy.data.objects.new("box", me), mat)
    o.matrix_world = M if M is not None else Matrix.Translation(loc) @ Matrix.Rotation(rz, 4, "Z")
    smooth(o, 40)
    return o


def lathe(profile, loc, mat, seg=96, sm=40):
    """Revolve [(r, z), ...] around z."""
    v, f = [], []
    n = len(profile)
    for i in range(seg):
        a = 2 * math.pi * i / seg
        v += [(r * math.cos(a), r * math.sin(a), z) for r, z in profile]
    for i in range(seg):
        j = (i + 1) % seg
        for q in range(n - 1):
            f.append((i * n + q, j * n + q, j * n + q + 1, i * n + q + 1))
    o = mesh_obj("lathe", v, f, mat, sm, loc)
    bm = bmesh.new()
    bm.from_mesh(o.data)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-6)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(o.data)
    return o


def tube(path, r, mat, res=12):
    cu = bpy.data.curves.new("tube", "CURVE")
    cu.dimensions = "3D"
    cu.bevel_depth, cu.bevel_resolution, cu.use_fill_caps = r, 5, True
    sp = cu.splines.new("NURBS")
    sp.points.add(len(path) - 1)
    for p, q in zip(sp.points, path):
        p.co = (*q, 1)
    sp.use_endpoint_u, sp.order_u, sp.resolution_u = True, 3, res
    o = bpy.data.objects.new("tube", cu)
    sc.collection.objects.link(o)
    cu.materials.append(mat)
    return o


# ------------------------------------------------------------ palette
C = S.get("colors", {})
PART, ACCENT = C.get("part", "#2F4F44"), C.get("accent", "#F2542D")
M_ROD = wood("rod", "#E0C19A", "#C39D72", rough=0.5, scale=1.6)
M_BOARD = wood("board", "#E0C5A0", "#C6A27A", lamella=0.052, rough=0.46)
M_PLY = wood("ply", "#E8D2B0", "#D2B189", rough=0.5, scale=0.6, ply=True)
LAY = S.get("layers", False)
mats = {}


def part_mat(acc, up, color=None):
    c = color or (ACCENT if acc else PART)
    key = (c, tuple(round(q, 3) for q in up) if LAY else 0)
    if key not in mats:
        mats[key] = plastic(f"petg{len(mats)}", c, up, LAY)
    return mats[key]


# ------------------------------------------------------------ furniture
def put_piece(pc):
    W = Matrix([list(r) for r in pc["M"]])
    W.translation = W.translation * MM
    for it in pc["items"]:
        if it["kind"] == "rod":
            p0, p1 = Vector(it["p0"]) * MM, Vector(it["p1"]) * MM
            L = (p1 - p0).length
            bm = bmesh.new()
            bmesh.ops.create_cone(bm, cap_ends=True, segments=72, radius1=it["r"] * MM, radius2=it["r"] * MM, depth=L)
            bmesh.ops.rotate(bm, verts=bm.verts, cent=(0, 0, 0), matrix=Matrix.Rotation(math.pi / 2, 3, "Y"))
            rim = [e for e in bm.edges if all(abs(abs(v.co.x) - L / 2) < 1e-6 for v in e.verts) and len(e.link_faces) == 2]
            bmesh.ops.bevel(bm, geom=rim, offset=0.0012, segments=2, affect="EDGES")
            me = bpy.data.meshes.new("rod")
            bm.to_mesh(me)
            o = link(bpy.data.objects.new("rod", me), M_ROD)
            q = (p1 - p0).to_track_quat("X", "Z").to_matrix().to_4x4()
            o.matrix_world = W @ Matrix.Translation((p0 + p1) / 2) @ q
            smooth(o, 30)
        elif it["kind"] == "board":
            lo, hi = Vector(it["lo"]) * MM, Vector(it["hi"]) * MM
            s = hi - lo
            B = Matrix([list(r) for r in it["M"]])
            B.translation = B.translation * MM
            g = it["grain"]
            t = min(range(3), key=lambda i: s[i])
            w = 3 - g - t
            ax = [Vector((0, 0, 0)) for _ in range(3)]
            ax[0][g] = ax[1][w] = 1
            ax[2] = ax[0].cross(ax[1])
            R = Matrix((ax[0], ax[1], ax[2])).transposed().to_4x4()
            M = W @ B @ Matrix.Translation((lo + hi) / 2) @ R
            thin = s[t] < 0.010
            if it.get("shape") == "round":
                bm = bmesh.new()
                bmesh.ops.create_cone(bm, cap_ends=True, segments=180, radius1=s[0] / 2, radius2=s[0] / 2, depth=s[2])
                rim = [e for e in bm.edges if abs(e.verts[0].co.z - e.verts[1].co.z) < 1e-9]
                bmesh.ops.bevel(bm, geom=rim, offset=0.003, segments=4, affect="EDGES")
                me = bpy.data.meshes.new("round")
                bm.to_mesh(me)
                o = link(bpy.data.objects.new("round", me), M_BOARD)
                o.matrix_world = M
                smooth(o, 40)
            else:
                box((s[g], s[w], s[t]), None, M_PLY if thin else M_BOARD, 0.0006 if thin else 0.0022, M=M)
        else:
            d = np.load(it["npz"])
            o = mesh_obj(it["name"], d["v"] * MM, d["f"], part_mat(it["accent"], it["up"], it.get("color")), 28)
            P = Matrix([list(r) for r in it["M"]])
            P.translation = P.translation * MM
            o.matrix_world = W @ P


# ------------------------------------------------------------ props
def p_books(x, y, z, n=8, rz=0, lean=False, width=None, seed=0, **_):
    r = random.Random(seed)
    cols = ["#EDE6DA", "#1F302B", "#C9BBA5", "#D9694A", "#33414E", "#F4F1EA", "#A8B3A4", "#8C3B2A", "#E0C48A", "#5B6B62"]
    X = 0.0
    R = Matrix.Translation((x, y, z)) @ Matrix.Rotation(rz, 4, "Z")
    for i in range(n):
        t, h, d = r.uniform(0.014, 0.036), r.uniform(0.19, 0.262), r.uniform(0.145, 0.19)
        c = principled("cover", r.choice(cols), rough=0.62)
        tilt = math.radians(13) if lean and i == n - 1 else 0
        off = 0.0 if not tilt else h * math.sin(tilt) * 0.5
        M = R @ Matrix.Translation((X + t / 2 + off, 0, h / 2 * (math.cos(tilt) if tilt else 1))) @ Matrix.Rotation(-tilt, 4, "Y")
        box((t, d, h), None, c, 0.0015, M=M)
        box((t - 0.005, d - 0.004, h - 0.002), None, principled("pages", "#EFE7D6", rough=0.9), 0.0, M=M @ Matrix.Translation((0, 0.004, 0.0032)))
        X += t + 0.0012


def p_stack(x, y, z, n=3, rz=0.2, seed=1, **_):
    r = random.Random(seed)
    cols = ["#EDE6DA", "#33414E", "#C9BBA5", "#D9694A", "#F4F1EA", "#5B6B62"]
    for i in range(n):
        t = r.uniform(0.016, 0.03)
        w, d = r.uniform(0.20, 0.25), r.uniform(0.15, 0.18)
        a = rz + r.uniform(-0.2, 0.2)
        box((w, d, t), (x, y, z + t / 2), principled("c", cols[(i + seed) % len(cols)], rough=0.6), 0.0015, rz=a)
        z += t + 0.0008


def p_vase(x, y, z, h=0.2, r=0.06, color="#E9E1D3", kind=0, branch=False, **_):
    prof = {0: [(0, 0), (0.55, 0), (0.9, 0.2), (1, 0.45), (0.8, 0.72), (0.42, 0.88), (0.40, 1.0), (0.34, 1.0), (0.34, 0.9), (0.7, 0.7), (0.9, 0.45), (0.5, 0.04), (0, 0.04)],
            1: [(0, 0), (0.8, 0), (0.86, 0.03), (1, 0.5), (1, 1.0), (0.94, 1.0), (0.94, 0.5), (0.78, 0.06), (0, 0.05)]}[kind]
    pts = []
    for (a, b), (c, d) in zip(prof, prof[1:]):
        for t in np.linspace(0, 1, 6, endpoint=False):
            pts.append((r * (a + (c - a) * t), h * (b + (d - b) * t)))
    pts.append((0, h * prof[-1][1]))
    a = np.array(pts)
    for _i in range(3):
        a[1:-1] = (a[:-2] + 2 * a[1:-1] + a[2:]) / 4
    a[0] = (0, 0)
    m = principled("ceramic", color, rough=0.55)
    N(m).bump(N(m).new("ShaderNodeTexNoise", Scale=60.0, Detail=6.0).outputs["Fac"], 0.05, 0.001)
    lathe([tuple(q) for q in a], (x, y, z), m)
    if branch:
        p_branch(x, y, z + h * 0.9, **(branch if isinstance(branch, dict) else {}))


def leaf(L, w, bend, mat, M):
    n = 9
    v, f = [], []
    for i in range(n + 1):
        t = i / n
        ww = w * math.sin(math.pi * min(1, t * 0.96 + 0.03)) ** 0.75 * (1 - 0.25 * t)
        xx, zz = L * t * math.cos(bend * t), L * t * math.sin(bend * t) * -1
        v += [(xx, -ww / 2, zz + ww * 0.14), (xx, 0, zz), (xx, ww / 2, zz + ww * 0.14)]
    for i in range(n):
        a = 3 * i
        f += [(a, a + 3, a + 4, a + 1), (a + 1, a + 4, a + 5, a + 2)]
    o = mesh_obj("leaf", v, f, mat, 80)
    o.matrix_world = M
    return o


def leaf_mat(c="#3F5E3A"):
    m = principled("leaf", c, rough=0.42, coat=0.15)
    m.node_tree.nodes["Principled BSDF"].inputs["Subsurface Weight"].default_value = 0.0
    return m


def p_branch(x, y, z, n=5, h=0.34, color="#8FA080", seed=2, spread=0.5, **_):
    r = random.Random(seed)
    lm, wm = leaf_mat(color), principled("twig", "#6B5138", rough=0.8)
    for i in range(n):
        a = 2 * math.pi * i / n + r.uniform(-0.4, 0.4)
        sp = r.uniform(0.35, 1.0) * spread
        H = h * r.uniform(0.75, 1.1)
        pts = [(x + math.cos(a) * sp * H * t ** 1.5, y + math.sin(a) * sp * H * t ** 1.5, z + H * t - 0.03) for t in np.linspace(0, 1, 7)]
        tube(pts, 0.0014, wm)
        for q in range(14):
            t = 0.25 + 0.75 * q / 13
            p = Vector((x + math.cos(a) * sp * H * t ** 1.5, y + math.sin(a) * sp * H * t ** 1.5, z + H * t - 0.03))
            az = a + (1 if q % 2 else -1) * r.uniform(0.7, 1.3)
            M = Matrix.Translation(p) @ Matrix.Rotation(az, 4, "Z") @ Matrix.Rotation(-r.uniform(0.1, 0.9), 4, "Y")
            leaf(r.uniform(0.03, 0.05), 0.014, r.uniform(0.1, 0.7), lm, M)


def p_plant(x, y, z, h=0.55, pot=0.085, color="#35533A", potc="#D9CDBB", n=26, seed=5, big=True, **_):
    r = random.Random(seed)
    lathe([(0, 0), (pot * 0.78, 0), (pot * 0.82, 0.004), (pot, pot * 1.75), (pot * 0.93, pot * 1.75), (pot * 0.9, pot * 1.5), (0, pot * 1.5)], (x, y, z), principled("pot", potc, rough=0.75))
    lm = [leaf_mat(color), leaf_mat("#41633F"), leaf_mat("#2C4833")]
    sm = principled("stem", "#56683F", rough=0.6)
    z0 = z + pot * 1.5
    for i in range(n):
        a = i * 2.39996 + r.uniform(-0.3, 0.3)
        u = (i + 0.5) / n
        H = h * (1.0 - 0.72 * u) * r.uniform(0.85, 1.1)
        out = (0.10 + 0.40 * u) * h * r.uniform(0.7, 1.1)
        pts = [(x + math.cos(a) * out * t ** 1.6, y + math.sin(a) * out * t ** 1.6, z0 + H * (1 - (1 - t) ** 1.4)) for t in np.linspace(0, 1, 7)]
        tube(pts, 0.0022, sm)
        p = Vector(pts[-1])
        L = h * r.uniform(0.28, 0.40) * (1 if big else 0.6)
        M = Matrix.Translation(p) @ Matrix.Rotation(a + r.uniform(-0.3, 0.3), 4, "Z") @ Matrix.Rotation(-r.uniform(-0.1, 0.55), 4, "Y") @ Matrix.Rotation(r.uniform(-0.3, 0.3), 4, "X")
        leaf(L, L * 0.42, r.uniform(0.5, 1.2), r.choice(lm), M)


def p_mug(x, y, z, color="#F2EDE3", rz=0.6, r=0.039, h=0.088, **_):
    m = principled("mug", color, rough=0.35, coat=0.2)
    lathe([(0, 0), (r * 0.92, 0), (r, 0.006), (r, h - 0.002), (r - 0.002, h), (r - 0.004, h - 0.002), (r - 0.004, 0.008), (0, 0.006)], (x, y, z), m)
    lathe([(0, 0), (r - 0.0045, 0)], (x, y, z + h * 0.83), principled("coffee", "#3A2214", rough=0.1))
    c, s = math.cos(rz), math.sin(rz)
    tube([(x + c * (r - 0.002 + e), y + s * (r - 0.002 + e), z + q) for e, q in ((0, 0.07), (0.02, 0.073), (0.031, 0.05), (0.024, 0.024), (0, 0.02))], 0.0045, m)


def p_bowl(x, y, z, r=0.13, h=0.07, color="#22312C", fruit=True, seed=4, **_):
    out = [(r * math.sin(t) ** 0.8 if t else 0, h * (1 - math.cos(t))) for t in np.linspace(0, math.pi / 2, 18)]
    inn = [((r - 0.006) * math.sin(t) ** 0.8 if t else 0, 0.008 + (h - 0.006) * (1 - math.cos(t))) for t in np.linspace(math.pi / 2, 0, 18)]
    lathe(out + inn, (x, y, z), principled("bowl", color, rough=0.45))
    if fruit:
        rr = random.Random(seed)
        for px, py, pz, c in ((-0.045, 0.0, 0.045, "#E8862E"), (0.035, 0.035, 0.045, "#E08A2C"), (0.03, -0.04, 0.045, "#EFA23A"), (-0.005, 0.0, 0.088, "#E37F28")):
            m = principled("orange", c, rough=0.42, coat=0.1)
            g = N(m)
            g.bump(g.new("ShaderNodeTexNoise", Scale=420.0, Detail=1.0).outputs["Fac"], 0.25, 0.0006)
            bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=24, radius=0.036 * rr.uniform(0.94, 1.05), location=(x + px, y + py, z + pz))
            bpy.context.active_object.data.materials.append(m)
            smooth(bpy.context.active_object, 80)


def p_bottle(x, y, z, color="#2E4A35", h=0.29, r=0.037, label=True, glass=True, **_):
    m = principled("glass", color, rough=0.05, coat=0.4) if glass else principled("bottle", color, rough=0.4)
    lathe([(0, 0), (r - 0.003, 0), (r, 0.004), (r, h * 0.6), (r * 0.9, h * 0.68), (r * 0.42, h * 0.79), (r * 0.36, h * 0.97), (r * 0.42, h * 0.975), (r * 0.42, h), (0, h)], (x, y, z), m)
    if label:
        lathe([(r + 0.0004, h * 0.18), (r + 0.0004, h * 0.48)], (x, y, z), principled("label", "#EFE8D8", rough=0.8))


def p_jar(x, y, z, r=0.045, h=0.11, fill="#C98E4B", lid=True, **_):
    g = principled("jar", "#FFFFFF", rough=0.02, trans=1.0, ior=1.08)
    m = principled("fill", fill, rough=0.85, coat=0.6)
    t = N(m)
    n = t.new("ShaderNodeTexVoronoi", Scale=170.0)
    t.link(t.new("ShaderNodeTexCoord").outputs["Object"], n.inputs["Vector"])
    t.bump(n.outputs["Distance"], 0.6, 0.002)
    lathe([(0, 0), (r - 0.002, 0), (r, 0.003), (r, h * 0.70), (r - 0.003, h * 0.72), (0, h * 0.73)], (x, y, z), m)
    lathe([(r, h * 0.70), (r, h), (r - 0.002, h), (r - 0.002, h * 0.70)], (x, y, z), g)
    if lid:
        lathe([(0, h), (r + 0.001, h), (r + 0.001, h + 0.014), (r - 0.002, h + 0.017), (0, h + 0.017)], (x, y, z), M_ROD)


def p_basket(x, y, z, w=0.34, d=0.24, h=0.17, color="#CDB795", rz=0, **_):
    m = principled("basket", color, rough=0.9)
    g = N(m)
    co = g.new("ShaderNodeTexCoord").outputs["Object"]
    sep = g.new("ShaderNodeSeparateXYZ")
    g.link(co, sep.inputs[0])
    a = g.math("SINE", g.math("MULTIPLY", sep.outputs[2], 2 * math.pi / 0.012))
    b = g.math("SINE", g.math("MULTIPLY", g.math("ADD", sep.outputs[0], sep.outputs[1]), 2 * math.pi / 0.024))
    hgt = g.math("MULTIPLY", a, b)
    g.bump(hgt, 0.9, 0.0035)
    hsv = g.new("ShaderNodeHueSaturation")
    hsv.inputs["Color"].default_value = srgb(color)
    g.link(g.math("ADD", g.math("MULTIPLY", hgt, 0.18), 0.9), hsv.inputs["Value"])
    g.link(hsv.outputs["Color"], g.b.inputs["Base Color"])
    o = box((w, d, h), (x, y, z + h / 2), m, 0.022, rz=rz, seg=5)
    bm = bmesh.new()
    bm.from_mesh(o.data)
    bmesh.ops.delete(bm, geom=[q for q in bm.faces if q.normal.z > 0.9], context="FACES")
    bm.to_mesh(o.data)
    mod = o.modifiers.new("t", "SOLIDIFY")
    mod.thickness, mod.offset = 0.009, -1
    box((w - 0.03, d - 0.03, h * 0.55), (x, y, z + h * 0.42), fabric("inside", "#EAE3D5"), 0.03, rz=rz, seg=5)


def p_laptop(x, y, z, rz=0.0, **_):
    al = principled("alu", "#B9BCBF", rough=0.32, metal=0.9)
    M = Matrix.Translation((x, y, z)) @ Matrix.Rotation(rz, 4, "Z")
    box((0.31, 0.215, 0.011), None, al, 0.004, M=M @ Matrix.Translation((0, 0, 0.0065)))
    box((0.27, 0.10, 0.0012), None, principled("keys", "#1B1C1E", rough=0.6), 0.0005, M=M @ Matrix.Translation((0, 0.035, 0.0125)))
    L = M @ Matrix.Translation((0, 0.106, 0.012)) @ Matrix.Rotation(math.radians(-18), 4, "X")
    box((0.31, 0.006, 0.205), None, al, 0.003, M=L @ Matrix.Translation((0, 0, 0.1025)))
    box((0.296, 0.0006, 0.188), None, principled("screen", "#0E1513", rough=0.12), 0, M=L @ Matrix.Translation((0, -0.0033, 0.104)))
    # a calm screen: the HOLM triangle
    for k, (dx, dz, s, c) in enumerate(((-0.05, 0.10, 0.030, "#F2542D"), (0.0, 0.10, 0.030, "#DDB585"), (0.05, 0.10, 0.030, "#8FA89B"))):
        t = [(dx - s * 0.5, -0.0038, dz - s * 0.45), (dx + s * 0.5, -0.0038, dz - s * 0.45), (dx, -0.0038, dz + s * 0.45)]
        o = mesh_obj("tri", t, [(0, 1, 2)], principled("g", c, emit=1.2), 0)
        o.matrix_world = L


def p_pendant(x, y, z, r=0.13, color="#1F302B", cord=None, on=18, **_):
    """Dome shade, its top at (x, y, z); cord = list of points in metres."""
    dome = [(0.018, 0), (0.022, -0.02)] + [(r * math.sin(t), -0.02 - r * 0.9 * (1 - math.cos(t))) for t in np.linspace(0.25, math.pi / 2, 20)]
    inner = [(q - 0.003, w - 0.001) for q, w in reversed(dome[2:])]
    lathe(dome + inner, (x, y, z), principled("shade", color, rough=0.45))
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, radius=0.042, location=(x, y, z - 0.085))
    bpy.context.active_object.data.materials.append(principled("bulb", "#FFD9A0", emit=on))
    smooth(bpy.context.active_object, 80)
    d = bpy.data.lights.new("bulb", "POINT")
    d.energy, d.color, d.shadow_soft_size = on * 0.45, (1.0, 0.78, 0.5), 0.045
    o = bpy.data.objects.new("bulb", d)
    o.location = (x, y, z - 0.15)
    sc.collection.objects.link(o)
    if cord:
        tube([tuple(p) for p in cord] + [(x, y, z)], 0.0028, principled("cord", "#22211F", rough=0.7))


def p_garment(x, y, z, w=0.44, h=0.78, color="#C9BBA5", rz=0.0, seed=1, sleeves=True, depth=0.10, **_):
    """Garment on a hanger; z = top of the rail the hook sits on."""
    r = random.Random(seed)
    R = Matrix.Translation((x, y, z)) @ Matrix.Rotation(rz, 4, "Z")
    wire = principled("wire", "#C9CBCD", rough=0.25, metal=1.0)
    hk = [R @ Vector((0.016 * math.cos(a), 0, 0.016 * math.sin(a) - 0.014)) for a in np.linspace(math.radians(200), math.radians(-60), 9)]
    tube(hk + [R @ Vector((0, 0, -0.05)), R @ Vector((0, 0, -0.085))], 0.0016, wire)
    fm = fabric("cloth", color, 1300, 0.3)
    nu, nv = 120, 46
    ph = [r.uniform(0, 6.28) for _ in range(5)]
    v, f = [], []
    for j in range(nv + 1):
        t = j / nv
        sh = min(1.0, t / 0.10)
        half = w / 2 * (0.20 + 0.80 * sh ** 0.75) * (1 - 0.05 * math.sin(math.pi * t) + 0.05 * t)
        dep = depth / 2 * (0.35 + 0.65 * min(1, t / 0.22)) * (1 + 0.25 * t)
        zz = -0.085 - h * t
        for i in range(nu):
            a = 2 * math.pi * i / nu
            amp = 0.015 * max(0, t - 0.12) ** 0.8
            fold = amp * (math.sin(6 * a + ph[0] + 1.2 * t) + 0.6 * math.sin(11 * a + ph[1]) + 0.35 * math.sin(17 * a + ph[2] - 2 * t))
            ca, sa = math.cos(a), math.sin(a)
            v.append(R @ Vector(((half + fold * 0.5) * (abs(ca) ** 0.75) * (1 if ca >= 0 else -1), (dep + fold) * sa, zz + 0.006 * math.sin(3 * a + ph[3]) * t)))
    for j in range(nv):
        for i in range(nu):
            q = (i + 1) % nu
            f.append((j * nu + i, j * nu + q, (j + 1) * nu + q, (j + 1) * nu + i))
    o = mesh_obj("cloth", v, f, fm, 80)
    o.modifiers.new("s", "SOLIDIFY").thickness = 0.003
    if sleeves:
        for s in (-1, 1):
            v, f = [], []
            n2, m2 = 30, 28
            for j in range(m2 + 1):
                t = j / m2
                cx = s * (w / 2 * 0.90 + 0.05 * math.sin(t * 1.3))
                cz = -0.150 - h * 0.72 * t
                rr = 0.058 * (1 - 0.28 * t) * (0.55 + 0.45 * min(1, t / 0.08))
                for i in range(n2):
                    a = 2 * math.pi * i / n2
                    fo = 1 + 0.10 * t * math.sin(4 * a + ph[4] + 5 * t) + 0.05 * math.sin(26 * t + 2 * a)
                    v.append(R @ Vector((cx + rr * 0.62 * fo * math.cos(a), rr * fo * math.sin(a) + 0.012 * s * t, cz)))
            for j in range(m2):
                for i in range(n2):
                    q = (i + 1) % n2
                    f.append((j * n2 + i, j * n2 + q, (j + 1) * n2 + q, (j + 1) * n2 + i))
            mesh_obj("sleeve", v, f, fm, 80).modifiers.new("s", "SOLIDIFY").thickness = 0.003


def p_throw(x, y, z, w=0.30, front=0.42, back=0.30, r=0.016, color="#D9CDBB", lean=0.0, stripe=None, seed=0, rz=0.0, **_):
    """Cloth folded over a rod along x; (x, y, z) is the rod axis, lean in radians."""
    rr = random.Random(seed)
    ph = [rr.uniform(0, 6.28) for _ in range(4)]
    L0, L1, L2 = back, math.pi * r, front
    nu, nv = 60, 110
    v, f = [], []
    R = Matrix.Translation((x, y, z)) @ Matrix.Rotation(rz, 4, "Z")
    for j in range(nv + 1):
        s = (L0 + L1 + L2) * j / nv
        if s < L0:
            py, pz, t = r, -(L0 - s), (L0 - s) / L0
        elif s < L0 + L1:
            a = (s - L0) / r
            py, pz, t = r * math.cos(a), r * math.sin(a), 0
        else:
            t = (s - L0 - L1) / L2
            py, pz = -r, -(s - L0 - L1)
        for i in range(nu + 1):
            u = i / nu - 0.5
            fold = 0.008 * min(1, t * 2.5) * (math.sin(9 * u + ph[0] + 1.5 * t) + 0.6 * math.sin(17 * u + ph[1]))
            sgn = 1 if py > 0 else -1
            v.append(R @ Vector((w * u * (1 - 0.04 * t), py + sgn * abs(fold) + sgn * 0.001 - pz * math.tan(lean) * -1, pz)))
    for j in range(nv):
        for i in range(nu):
            a = j * (nu + 1) + i
            f.append((a, a + 1, a + nu + 2, a + nu + 1))
    o = mesh_obj("throw", v, f, fabric("throw", color, 900, 0.6), 80)
    o.modifiers.new("s", "SOLIDIFY").thickness = 0.005


def p_shoes(x, y, z, color="#EDE8DE", rz=0.0, **_):
    """A simple pair of slip-ons, toes towards -y."""
    up = fabric("shoe", color, 1500, 0.3)
    sole = principled("sole", "#F4F1EA", rough=0.7)
    for s in (-1, 1):
        R = Matrix.Translation((x, y, z)) @ Matrix.Rotation(rz, 4, "Z") @ Matrix.Translation((s * 0.055, 0, 0))

        def outline(t, k=1.0):           # half width along the foot, t 0 toe .. 1 heel
            return k * (0.046 * math.sin(math.pi * min(1, t * 0.93 + 0.055)) ** 0.42 * (1 - 0.20 * math.sin(math.pi * max(0, t - 0.35) / 0.65)))
        n, m = 30, 24
        for part, mat in (("sole", sole), ("upper", up)):
            v, f = [], []
            for j in range(n + 1):
                t = j / n
                py = -0.135 + 0.27 * t
                hw = outline(t, 1.05 if part == "sole" else 1.0)
                top = 0.024 if part == "sole" else 0.024 + 0.030 + 0.040 * min(1, max(0, (t - 0.18) / 0.35))
                for i in range(m + 1):
                    a = math.pi * i / m
                    if part == "sole":
                        v.append(R @ Vector((hw * math.cos(a) if 0 < i < m else hw * math.cos(a), py, top * (1 if 0 < i < m else 0) * 1.0)))
                    else:
                        open_ = max(0.0, 1 - abs(t - 0.70) / 0.20) ** 0.5 if abs(t - 0.70) < 0.2 else 0
                        zz = 0.02 + (top - 0.02) * math.sin(a) ** 0.62 - open_ * 0.040 * max(0, math.sin(a) - 0.72) / 0.28
                        v.append(R @ Vector((hw * math.cos(a), py, zz)))
            for j in range(n):
                for i in range(m):
                    a = j * (m + 1) + i
                    f.append((a, a + 1, a + m + 2, a + m + 1))
            mesh_obj(part, v, f, mat, 50)


def p_rug(x, y, z=0.0, w=2.0, d=1.4, color="#D8CCBA", rz=0.0, **_):
    m = fabric("rug", color, 240, 1.0)
    g = N(m)
    co = g.new("ShaderNodeTexCoord").outputs["Object"]
    sep = g.new("ShaderNodeSeparateXYZ")
    g.link(co, sep.inputs[0])
    rib = g.math("SINE", g.math("MULTIPLY", sep.outputs[1], 2 * math.pi / 0.014))
    n = g.new("ShaderNodeTexNoise", Scale=180.0, Detail=3.0)
    g.link(co, n.inputs["Vector"])
    g.bump(g.math("ADD", rib, g.math("MULTIPLY", n.outputs["Fac"], 1.6)), 1.0, 0.004)
    box((w, d, 0.014), (x, y, 0.007), m, 0.006, rz=rz)


def p_art(x, y, z, w=0.5, h=0.7, seed=0, wall_y=None, **_):
    """Framed print in the HOLM language: rods and triangles."""
    f = 0.018
    for sx, sz, dx, dz in ((w + 2 * f, f, 0, h / 2 + f / 2), (w + 2 * f, f, 0, -h / 2 - f / 2), (f, h, w / 2 + f / 2, 0), (f, h, -w / 2 - f / 2, 0)):
        box((sx, 0.026, sz), (x + dx, y - 0.013, z + dz), M_ROD, 0.001)
    box((w, 0.004, h), (x, y - 0.004, z), principled("paper", "#F3EEE4", rough=0.9), 0)

    def flat(pts, c, lay):
        mesh_obj("ink", [(x + a * w, y - 0.0065 - lay * 0.0004, z + b * h) for a, b in pts], [tuple(range(len(pts)))], principled("ink", c, rough=0.9), 0)
    if seed == 0:
        flat([(-0.30, -0.28), (0.34, -0.28), (0.02, 0.18)], "#F2542D", 0)
        flat([(-0.055, -0.40), (0.055, -0.40), (0.055, 0.40), (-0.055, 0.40)], "#1F302B", 1)
        flat([(-0.38, -0.02), (0.38, -0.02), (0.38, 0.06), (-0.38, 0.06)], "#DDB585", 2)
    else:
        for i, c in enumerate(("#1F302B", "#F2542D", "#DDB585", "#8FA89B")):
            a = -0.33 + 0.22 * i
            flat([(a - 0.10, -0.30 + 0.12 * i), (a + 0.10, -0.30 + 0.12 * i), (a, -0.06 + 0.12 * i)], c, i)


def p_cuttingboard(x, y, z, **_):
    M = Matrix.Translation((x, y, z)) @ Matrix.Rotation(0.12, 4, "Z")
    box((0.34, 0.20, 0.016), None, wood("walnut", "#8A5A38", "#5B3820", rough=0.45, scale=1.4), 0.006, M=M @ Matrix.Translation((0, 0, 0.008)))


def p_pens(x, y, z, n=5, seed=1, **_):
    r = random.Random(seed)
    for i in range(n):
        a, t = r.uniform(0, 6.28), r.uniform(0.10, 0.2)
        L = r.uniform(0.13, 0.175)
        p = Vector((x + 0.012 * math.cos(a), y + 0.012 * math.sin(a), z))
        q = p + Vector((math.cos(a) * t, math.sin(a) * t, 1)).normalized() * L
        tube([p, (p + q) / 2, q], 0.0037, principled("pen", r.choice(["#F2542D", "#22211F", "#DDB585", "#33414E", "#F0EBDD"]), rough=0.4))


def p_headphones(x, y, z, **_):
    """Hang from a hook: top of the band at (x, y, z)."""
    m = principled("hp", "#22211F", rough=0.4)
    pts = [(x, y + 0.078 * math.sin(a), z - 0.085 + 0.085 * math.cos(a)) for a in np.linspace(-1.75, 1.75, 15)]
    tube(pts, 0.0065, m)
    for s in (-1, 1):
        cyl = lathe([(0, -0.012), (0.030, -0.012), (0.036, -0.004), (0.036, 0.010), (0.028, 0.016), (0, 0.016)], (0, 0, 0), m)
        cyl.matrix_world = Matrix.Translation((x, y + s * 0.071, z - 0.105)) @ Matrix.Rotation(s * math.pi / 2, 4, "X")


def p_castor(x, y, z, rz=0.0, **_):
    """Swivel castor below a CASTOR socket; z = underside of the socket."""
    st, rub = principled("steel", "#BFC2C4", rough=0.3, metal=1.0), principled("rubber", "#2A2B2B", rough=0.7)
    R = Matrix.Translation((x, y, z)) @ Matrix.Rotation(rz, 4, "Z")
    lathe([(0, 0), (0.017, 0), (0.017, -0.006), (0, -0.006)], (x, y, z), st)
    for s in (-1, 1):
        box((0.003, 0.034, 0.040), None, st, 0.001, M=R @ Matrix.Translation((s * 0.014, 0.012, -0.024)))
    w = lathe([(0, -0.011), (0.021, -0.011), (0.0245, -0.007), (0.0245, 0.007), (0.021, 0.011), (0, 0.011)], (0, 0, 0), rub)
    w.matrix_world = R @ Matrix.Translation((0, 0.018, -(z - 0.0245))) @ Matrix.Rotation(math.pi / 2, 4, "Y")


def p_cushion(x, y, z, w=0.42, d=0.27, h=0.045, color="#8FA89B", rz=0, **_):
    o = box((w, d, h), (x, y, z + h / 2), fabric("cushion", color, 1000, 0.5), h * 0.48, rz=rz, seg=8)
    smooth(o, 80)


def p_blocktext(**_):
    pass


PROPS = {k[2:]: v for k, v in globals().items() if k.startswith("p_")}

for pc in S["pieces"]:
    put_piece(pc)
for pr in S.get("props", []):
    a = dict(pr)
    PROPS[a.pop("type")](**a)

# ------------------------------------------------------------ rooms
room = S.get("room", "studio")
if room == "studio":
    bg = principled("sweep", S.get("bg", "#D9D4CB"), rough=0.95)
    r, D, H = 0.9, S.get("depth", 2.2), 5.0
    prof = [(-7, 0), (D - r, 0)] + [(D - r + r * math.sin(a), r - r * math.cos(a)) for a in np.linspace(0, math.pi / 2, 24)] + [(D, H)]
    v = [(x, y, z) for y, z in prof for x in (-9, 9)]
    f = [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(len(prof) - 1)]
    mesh_obj("sweep", v, f, bg, 60)
elif room == "room":
    wy = S.get("wall_y", 0.3)
    fl = floor_wood("floor", S.get("floor1", "#A58A6C"), S.get("floor2", "#7F6449"))
    box((8, 6, 0.05), (0, wy - 3, -0.025), fl, 0)
    box((8, 0.05, 2.9), (0, wy + 0.025, 1.45), plaster("wall", S.get("wall", "#DDD4C6")), 0)
    box((8, 0.016, 0.07), (0, wy - 0.008, 0.035), principled("skirting", "#EFEAE0", rough=0.5), 0.002)


def area(name, energy, size, loc, rgb, target, spread=math.pi):
    d = bpy.data.lights.new(name, "AREA")
    d.energy, d.shape, d.size, d.size_y, d.color, d.spread = energy, "RECTANGLE", size[0], size[1], rgb, spread
    o = bpy.data.objects.new(name, d)
    sc.collection.objects.link(o)
    o.location = loc
    o.rotation_euler = (Vector(target) - o.location).to_track_quat("-Z", "Y").to_euler()


tgt = Vector(S["cam"]["target"])
k = S.get("light", 1.0)
if room == "studio":
    L = S.get("span", 1.5)
    area("key", 62 * k * L * L, (1.5 * L, 1.5 * L), tgt + Vector((-1.9, -1.7, 2.1)) * L, (1.0, 0.96, 0.90), tgt)
    area("fill", 14 * k * L * L, (2.2 * L, 2.0 * L), tgt + Vector((2.6, -1.5, 1.0)) * L, (0.88, 0.94, 1.0), tgt)
    area("rim", 26 * k * L * L, (1.2 * L, 0.6 * L), tgt + Vector((1.2, 1.1, 2.2)) * L, (1.0, 0.98, 0.95), tgt)
else:
    # low sun through a window on the left, sky fill, ceiling bounce
    s = bpy.data.lights.new("sun", "SUN")
    s.energy, s.angle, s.color = 3.4 * k, math.radians(1.6), (1.0, 0.86, 0.68)
    o = bpy.data.objects.new("sun", s)
    d = Vector(S.get("sun", (0.80, 0.52, -0.48)))
    o.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
    sc.collection.objects.link(o)
    # window frame: a wall with openings throws the light pattern
    wx, fr = S.get("window_x", -2.6), principled("frame", "#F2EEE6", rough=0.6)
    wy = S.get("wall_y", 0.3)
    for y0, y1, z0, z1 in ((wy - 6.2, wy - 3.1, 0, 3.4), (wy - 0.75, wy + 0.1, 0, 3.4), (wy - 3.1, wy - 0.75, 0, 0.45), (wy - 3.1, wy - 0.75, 2.45, 3.4),
                           (wy - 1.97, wy - 1.91, 0.4, 2.5), (wy - 3.1, wy - 0.75, 1.50, 1.55)):
        box((0.06, y1 - y0, z1 - z0), (wx, (y0 + y1) / 2, (z0 + z1) / 2), fr, 0)
    area("sky", 105 * k, (2.3, 2.0), (wx - 0.15, wy - 1.95, 1.45), (0.84, 0.92, 1.0), (wx + 2, wy - 1.7, 1.1))
    area("bounce", 42 * k, (4.5, 3.0), (0.6, wy - 3.9, 2.5), (1.0, 0.95, 0.88), (0, wy, 0.7))

w = bpy.data.worlds.new("w")
w.use_nodes = True
w.node_tree.nodes["Background"].inputs["Color"].default_value = (0.86, 0.90, 1.0, 1)
w.node_tree.nodes["Background"].inputs["Strength"].default_value = S.get("ambient", 0.25 if room == "room" else 0.45)
sc.world = w

# ------------------------------------------------------------ camera + render
cm = S["cam"]
cd = bpy.data.cameras.new("cam")
cam = bpy.data.objects.new("cam", cd)
sc.collection.objects.link(cam)
if cm.get("ortho"):
    cd.type, cd.ortho_scale = "ORTHO", cm["ortho"]
else:
    cd.lens = cm.get("lens", 50)
loc = Vector(cm["loc"])
cam.location = loc
cam.rotation_euler = (tgt - loc).to_track_quat("-Z", "Y").to_euler()
if cm.get("straight"):          # architecture shot: verticals stay vertical
    d = tgt - loc
    flat = Vector((d.x, d.y, 0))
    cam.rotation_euler = flat.to_track_quat("-Z", "Y").to_euler()
    cd.shift_y = (d.z / flat.length) * cd.lens / cd.sensor_width
if cm.get("fstop"):
    cd.dof.use_dof, cd.dof.aperture_fstop = True, cm["fstop"]
    cd.dof.focus_distance = (Vector(cm.get("focus", cm["target"])) - loc).length
sc.camera = cam
sc.render.engine = "CYCLES"
c = sc.cycles
c.device, c.samples, c.use_adaptive_sampling, c.adaptive_threshold = "CPU", S.get("samples", 110), True, 0.03
c.use_denoising, c.denoiser = True, "OPENIMAGEDENOISE"
c.max_bounces, c.diffuse_bounces, c.sample_clamp_indirect, c.caustics_reflective, c.caustics_refractive = 6, 3, 5, False, False
v = sc.view_settings
v.view_transform, v.look, v.exposure = "AgX", S.get("look", "AgX - Medium High Contrast"), S.get("exposure", 0.0)
sc.render.resolution_x, sc.render.resolution_y = S.get("res", (1600, 1200))
sc.render.filepath = S["out"]
im = sc.render.image_settings
im.file_format, im.quality = ("PNG", 92) if S["out"].endswith("png") else ("JPEG", 93)
bpy.ops.render.render(write_still=True)
print("wrote", S["out"])
