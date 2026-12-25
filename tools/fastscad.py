#!/usr/bin/env python3
"""fastscad — render OpenSCAD designs with the Manifold geometry kernel.

OpenSCAD 2021's CGAL booleans are very slow on the dense generative fields in
this collection. OpenSCAD itself evaluates the language (loops, functions,
modules) almost instantly. So we:

  1. ask OpenSCAD to flatten the design to a primitive CSG tree (`-o x.csg`),
  2. parse that tree and evaluate it with manifold3d (exact, fast, watertight),
  3. write a binary STL.

The .scad sources stay 100 % plain OpenSCAD: any OpenSCAD (2021 CGAL, or a
2024+ build with the Manifold backend) renders the same geometry.

usage: fastscad.py design.scad out.stl [-D VAR=VALUE ...]
"""
import math
import re
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
import manifold3d as mf
import trimesh

# ---------------------------------------------------------------- parsing
TOK = re.compile(r"""
    (?P<num>-?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?)
  | (?P<str>"(?:\\.|[^"\\])*")
  | (?P<id>\$?[A-Za-z_][A-Za-z0-9_]*)
  | (?P<sym>[()\[\]{},;=])
  | (?P<ws>\s+)
""", re.X)


def tokenize(s):
    pos, out = 0, []
    while pos < len(s):
        m = TOK.match(s, pos)
        if not m:
            raise SyntaxError(f"bad char at {pos}: {s[pos:pos+30]!r}")
        pos = m.end()
        k = m.lastgroup
        if k == "ws":
            continue
        out.append((k, m.group(k)))
    return out


class Parser:
    def __init__(self, toks):
        self.t, self.i = toks, 0

    def peek(self):
        return self.t[self.i] if self.i < len(self.t) else (None, None)

    def take(self, val=None):
        tok = self.t[self.i]
        if val is not None and tok[1] != val:
            raise SyntaxError(f"expected {val} got {tok}")
        self.i += 1
        return tok

    def value(self):
        k, v = self.peek()
        if v == "[":
            self.take("[")
            items = []
            while self.peek()[1] != "]":
                items.append(self.value())
                if self.peek()[1] == ",":
                    self.take(",")
            self.take("]")
            return items
        self.take()
        if k == "num":
            return float(v)
        if k == "str":
            return re.sub(r"\\(.)", r"\1", v[1:-1])
        if v in ("true", "false"):
            return v == "true"
        if v == "undef":
            return None
        raise SyntaxError(f"bad value {v}")

    def node(self):
        _, name = self.take()
        self.take("(")
        args, pos = {}, []
        while self.peek()[1] != ")":
            k, v = self.peek()
            if k == "id" and self.t[self.i + 1][1] == "=":
                self.take(); self.take("=")
                args[v] = self.value()
            else:
                pos.append(self.value())
            if self.peek()[1] == ",":
                self.take(",")
        self.take(")")
        kids = []
        if self.peek()[1] == "{":
            self.take("{")
            while self.peek()[1] != "}":
                kids.append(self.node())
            self.take("}")
        else:
            self.take(";")
        return name, args, pos, kids

    def all(self):
        out = []
        while self.i < len(self.t):
            out.append(self.node())
        return out


# ---------------------------------------------------------------- geometry
def frags(r, a):
    fn, fs, fa = a.get("$fn", 0) or 0, a.get("$fs", 2) or 2, a.get("$fa", 12) or 12
    if r < 1e-8:
        return 3
    if fn > 0:
        return int(max(fn, 3))
    return int(math.ceil(max(min(360.0 / fa, r * 2 * math.pi / fs), 5)))


def circle_pts(r, n):
    return [(r * math.cos(2 * math.pi * i / n), r * math.sin(2 * math.pi * i / n)) for i in range(n)]


def cs_from_polys(polys, even_odd=False):
    polys = [p for p in polys if len(p) >= 3]
    if not polys:
        return mf.CrossSection()
    if even_odd:
        return mf.CrossSection.even_odd([np.asarray(p, dtype=float) for p in polys])
    if True:
        # OpenSCAD accepts either winding: normalise to CCW
        fixed = []
        for p in polys:
            a = np.array(p, dtype=float)
            area = 0.5 * np.sum(a[:, 0] * np.roll(a[:, 1], -1) - np.roll(a[:, 0], -1) * a[:, 1])
            fixed.append(a[::-1] if area < 0 else a)
        polys = fixed
    return mf.CrossSection([np.asarray(p, dtype=float) for p in polys])


class Geo:
    """Either a 2D CrossSection or a 3D Manifold (or empty)."""

    def __init__(self, dim, obj):
        self.dim, self.obj = dim, obj


EMPTY = Geo(0, None)


def combine(geos, op):
    geos = [g for g in geos if g.dim]
    if not geos:
        return EMPTY
    dim = geos[0].dim
    geos = [g for g in geos if g.dim == dim]
    objs = [g.obj for g in geos]
    if len(objs) == 1:
        return Geo(dim, objs[0])
    cls = mf.Manifold if dim == 3 else mf.CrossSection
    if op == "union":
        return Geo(dim, cls.batch_boolean(objs, mf.OpType.Add))
    if op == "difference":
        rest = cls.batch_boolean(objs[1:], mf.OpType.Add)
        return Geo(dim, objs[0] - rest)
    if op == "intersection":
        r = objs[0]
        for o in objs[1:]:
            r = r ^ o
        return Geo(dim, r)
    raise ValueError(op)


def text_2d(args):
    """Rasterise a text() node through OpenSCAD's own SVG export."""
    keys = ["text", "size", "font", "halign", "valign", "spacing", "direction", "language", "script"]
    parts = []
    for k in keys:
        if k in args and args[k] is not None:
            v = args[k]
            parts.append(f'{k}="{v}"' if isinstance(v, str) else f"{k}={v}")
    fn = args.get("$fn", 0) or 0
    src = f"$fn={fn};\ntext({', '.join(parts)});\n"
    with tempfile.TemporaryDirectory() as td:
        sp, op = Path(td, "t.scad"), Path(td, "t.svg")
        sp.write_text(src)
        subprocess.run(["openscad", "-o", str(op), str(sp)], capture_output=True)
        svg = op.read_text()
    polys = []
    for d in re.findall(r'd="([^"]+)"', svg):
        for sub in re.split(r"[Zz]", d):
            nums = re.findall(r"-?\d+\.?\d*(?:e-?\d+)?", sub)
            pts = [(float(nums[i]), -float(nums[i + 1])) for i in range(0, len(nums) - 1, 2)]
            if len(pts) >= 3:
                polys.append(pts)
    return Geo(2, cs_from_polys(polys, even_odd=True))


def ev(node):
    name, a, pos, kids = node
    k = lambda: [ev(c) for c in kids]

    if name in ("group", "union", "render", "color", "children", "assign"):
        return combine(k(), "union")
    if name == "difference":
        g = k()
        g = [x for x in g]
        # OpenSCAD: first non-empty child is the base
        while g and not g[0].dim:
            g.pop(0)
        return combine(g, "difference") if g else EMPTY
    if name == "intersection":
        return combine(k(), "intersection")
    if name == "multmatrix":
        M = np.array(a.get("m", pos[0] if pos else None), dtype=float)
        g = combine(k(), "union")
        if g.dim == 3:
            return Geo(3, g.obj.transform(M[:3, :4]))
        if g.dim == 2:
            m2 = np.array([[M[0, 0], M[0, 1], M[0, 3]], [M[1, 0], M[1, 1], M[1, 3]]])
            return Geo(2, g.obj.transform(m2))
        return EMPTY
    if name == "cube":
        s = a.get("size", 1)
        s = [s] * 3 if not isinstance(s, list) else s
        return Geo(3, mf.Manifold.cube(s, bool(a.get("center", False))))
    if name == "cylinder":
        h, r1, r2 = a["h"], a["r1"], a["r2"]
        n = frags(max(r1, r2), a)
        bot = circle_pts(max(r1, 1e-9), n)
        if r2 <= 1e-9 or r1 <= 1e-9:
            # cone: hull of a ring and an apex
            ring = [(x, y, 0.0) for x, y in circle_pts(r1, n)] if r1 > 1e-9 else \
                   [(x, y, h) for x, y in circle_pts(r2, n)]
            apex = (0.0, 0.0, h) if r1 > 1e-9 else (0.0, 0.0, 0.0)
            m = mf.Manifold.hull_points(np.array(ring + [apex]))
        else:
            cs = cs_from_polys([bot])
            m = cs.extrude(h, scale_top=(r2 / r1, r2 / r1))
        if a.get("center"):
            m = m.translate((0, 0, -h / 2))
        return Geo(3, m)
    if name == "sphere":
        r = a["r"]
        n = frags(r, a)
        rings = (n + 1) // 2
        pts = []
        for i in range(rings):
            phi = math.pi * (i + 0.5) / rings
            rr, z = r * math.sin(phi), r * math.cos(phi)
            pts += [(x, y, z) for x, y in circle_pts(rr, n)]
        return Geo(3, mf.Manifold.hull_points(np.array(pts)))
    if name == "polyhedron":
        P = np.array(a["points"], dtype=float)
        faces = a.get("faces") or a.get("triangles")
        tris = []
        for f in faces:
            f = [int(x) for x in f][::-1]  # OpenSCAD faces are CW from outside
            for j in range(1, len(f) - 1):
                tris.append([f[0], f[j], f[j + 1]])
        mesh = mf.Mesh(vert_properties=P.astype(np.float32), tri_verts=np.array(tris, dtype=np.uint32))
        return Geo(3, mf.Manifold(mesh))
    if name == "circle":
        r = a["r"]
        return Geo(2, cs_from_polys([circle_pts(r, frags(r, a))]))
    if name == "square":
        s = a.get("size", 1)
        s = [s, s] if not isinstance(s, list) else s
        return Geo(2, mf.CrossSection.square(s, bool(a.get("center", False))))
    if name == "polygon":
        pts = a["points"]
        paths = a.get("paths")
        if not paths:
            return Geo(2, cs_from_polys([pts]))
        polys = [[pts[int(i)] for i in p] for p in paths]
        return Geo(2, cs_from_polys(polys, even_odd=True))
    if name == "text":
        return text_2d(a)
    if name == "offset":
        g = combine(k(), "union")
        if g.dim != 2:
            return EMPTY
        if a.get("r") is not None and a.get("r") != 0:
            r = a["r"]
            n = frags(abs(r), a)
            try:  # manifold3d >= 3: offset(delta, join_type, miter_limit, quality)
                return Geo(2, g.obj.offset(r, mf.JoinType.Round, 2.0, n))
            except TypeError:  # older manifold3d
                return Geo(2, g.obj.offset(r, mf.JoinType.Round, circular_segments=n))
        d = a.get("delta", 0) or 0
        jt = mf.JoinType.Square if a.get("chamfer") else mf.JoinType.Miter
        return Geo(2, g.obj.offset(d, jt, miter_limit=2.0))
    if name == "linear_extrude":
        g = combine(k(), "union")
        if g.dim != 2 or g.obj.is_empty():
            return EMPTY
        h = a.get("height", 1)
        sc = a.get("scale", [1, 1])
        sc = [sc, sc] if not isinstance(sc, list) else sc
        tw = a.get("twist", 0) or 0
        sl = int(a.get("slices", 0) or 0)
        if tw and not sl:
            sl = max(int(abs(tw) / 5), 1)
        m = g.obj.extrude(h, n_divisions=max(sl - 1, 0), twist_degrees=-tw, scale_top=tuple(sc))
        if a.get("center"):
            m = m.translate((0, 0, -h / 2))
        return Geo(3, m)
    if name == "rotate_extrude":
        g = combine(k(), "union")
        if g.dim != 2:
            return EMPTY
        ang = a.get("angle", 360) or 360
        xmax = g.obj.bounds()[2]
        n = max(int(math.ceil(frags(xmax, a) * abs(ang) / 360.0)), 3)
        return Geo(3, g.obj.revolve(n, ang))
    if name == "hull":
        g = [x for x in k() if x.dim]
        if not g:
            return EMPTY
        if g[0].dim == 3:
            return Geo(3, mf.Manifold.batch_hull([x.obj for x in g if x.dim == 3]))
        return Geo(2, mf.CrossSection.batch_hull([x.obj for x in g if x.dim == 2]))
    if name == "minkowski":
        g = [x for x in k() if x.dim]
        r = g[0].obj
        for o in g[1:]:
            r = r.minkowski_sum(o.obj)
        return Geo(g[0].dim, r)
    if name == "projection":
        g = combine(k(), "union")
        return Geo(2, g.obj.project()) if g.dim == 3 else EMPTY
    if name in ("echo", "import", "surface"):
        return EMPTY
    raise NotImplementedError(f"fastscad: node '{name}' not supported")


def render(scad, out, defines=()):
    with tempfile.TemporaryDirectory() as td:
        csg = Path(td, "x.csg")
        cmd = ["openscad", "-o", str(csg)]
        for d in defines:
            cmd += ["-D", d]
        cmd.append(str(scad))
        r = subprocess.run(cmd, capture_output=True, text=True)
        if r.returncode != 0:
            raise RuntimeError(r.stderr[-2000:])
        tree = Parser(tokenize(csg.read_text())).all()
    g = combine([ev(n) for n in tree], "union")
    if g.dim != 3 or g.obj.is_empty():
        raise RuntimeError("fastscad: result is empty or 2D")
    # collapse sub-micron slivers (from the 6-digit .csg export) so the STL
    # stays watertight after any reader merges coincident vertices
    obj = g.obj.simplify(0.001)
    mesh = obj.to_mesh()
    tm = trimesh.Trimesh(vertices=np.array(mesh.vert_properties)[:, :3],
                         faces=np.array(mesh.tri_verts), process=False)
    tm.export(out)
    return tm


if __name__ == "__main__":
    args = sys.argv[1:]
    defs = []
    while "-D" in args:
        i = args.index("-D")
        defs.append(args[i + 1])
        del args[i:i + 2]
    t = render(args[0], args[1], defs)
    print(f"ok {len(t.faces)} tris watertight={t.is_watertight}")
