"""FLUX XL layout engine: one large piece -> printable tiles that read as one.

A design generator builds an XL object, adds colour layers (2D geometry + z range)
and/or polyhedra, then calls write(). The engine:
  1. cuts the outline into tiles (a grid, or custom footprints such as a jigsaw),
     splits disconnected pieces and merges slivers into a neighbour,
  2. finds every seam (shared tile boundary) and places joint hardware on its
     straight runs: teardrop edge dowels (pins) and back bowtie keys,
  3. places keyholes on one level line along the top (rigid assembly),
  4. clips each colour layer to each tile and removes slivers (opening),
  5. writes data.scad, art.scad (generic template) and meta.json.
Every number comes from lib/wallart.scad (lib.C).
"""
import json
import math
from pathlib import Path

import numpy as np
from shapely.affinity import rotate as srotate, translate as stranslate
from shapely.geometry import LineString, MultiLineString, Point, Polygon, box
from shapely.ops import linemerge, unary_union

from gen_util import fmt, polys_of, poly_entry
from lib import C, DESIGNS

KH_PAD_MARGIN = 5.0


def bowtie_poly(x, y, ang, inset=0.0):
    L, W, N = C["BOWTIE_L"], C["BOWTIE_W"], C["BOWTIE_NECK"]
    p = Polygon([(-L / 2, -W / 2), (0, -N / 2), (L / 2, -W / 2), (L / 2, W / 2), (0, N / 2), (-L / 2, W / 2)])
    if inset:
        p = p.buffer(-inset, join_style=2)
    return stranslate(srotate(p, ang, origin=(0, 0)), x, y)


def dowel_foot(x, y, ang):
    """2D footprint of both dowel holes + wall around them (for clearance tests)."""
    d = C["DOWEL_DEPTH"] + 1.5
    w = C["DOWEL_HOLE"] + 3.0
    r = box(-d, -w / 2, d, w / 2)
    return stranslate(srotate(r, ang, origin=(0, 0)), x, y)


def keyhole_pad(x, y):
    r = C["KH_HEAD_D"] / 2 + KH_PAD_MARGIN
    return LineString([(x, y), (x, y + C["KH_TRAVEL"])]).buffer(r)


class XL:
    def __init__(self, slug, meta, outline, colours, tiles=None, grid=None, open_min=0.9):
        """slug: '15-daylight'; meta: id/name/frame/read/generator/wall/print...;
        colours: [(hex, filament, finish)] with colours[0] = the base slab colour;
        tiles: list of Polygons, or grid=(xs, ys) cut positions (lists of x and y edges)."""
        self.slug, self.meta, self.outline, self.colours = slug, meta, outline, colours
        self.open_min = open_min
        if tiles is None:
            xs, ys = grid
            tiles = [box(xs[i], ys[j], xs[i + 1], ys[j + 1]) for j in range(len(ys) - 1) for i in range(len(xs) - 1)]
        self.tiles = self._clean_tiles([t.intersection(outline) for t in tiles])
        self.layers = []   # dicts: c, z0, z1, geom, min_feat, support (index) or None
        self.meshes = []   # (c, tile, pts, faces)

    # ------------------------------------------------------------ tiles
    def _clean_tiles(self, raw):
        pieces = [p for g in raw for p in polys_of(g) if p.area > 1.0]
        changed = True
        while changed:
            changed = False
            for i, p in enumerate(pieces):
                if p.area >= 2500:
                    continue
                best, bl = None, 0
                for j, q in enumerate(pieces):
                    if j == i:
                        continue
                    sh = p.boundary.intersection(q.boundary).length
                    u = unary_union([p, q])
                    x0, y0, x1, y1 = u.bounds
                    if sh > bl and max(x1 - x0, y1 - y0) <= C["MAX_PART"]:
                        best, bl = j, sh
                if best is not None:
                    pieces[best] = unary_union([pieces[best], p]).buffer(0)
                    del pieces[i]
                    changed = True
                    break
        for p in pieces:
            x0, y0, x1, y1 = p.bounds
            assert max(x1 - x0, y1 - y0) <= C["MAX_PART"] + 1e-6, f"tile {p.bounds} exceeds the bed"
        # order: top row first, left to right (stable names)
        pieces.sort(key=lambda p: (-round(p.centroid.y / 50), p.centroid.x))
        return pieces

    def tile_of(self, pt):
        P = Point(pt)
        for i, t in enumerate(self.tiles):
            if t.buffer(1e-6).contains(P):
                return i
        return None

    # ------------------------------------------------------------ content
    def add_layer(self, c, z0, z1, geom, min_feat=0.8, support=None):
        """A prismatic colour layer. support: index of a previous layer it must sit on."""
        self.layers.append(dict(c=c, z0=z0, z1=z1, geom=geom, min_feat=min_feat, support=support))
        return len(self.layers) - 1

    def add_mesh(self, c, pts, faces, tile=None):
        if tile is None:
            tile = self.tile_of(np.mean(np.asarray(pts)[:, :2], axis=0))
        self.meshes.append((c, tile, pts, faces))

    # ------------------------------------------------------------ seams + hardware
    def seams(self):
        out = []
        for i in range(len(self.tiles)):
            for j in range(i + 1, len(self.tiles)):
                a, b = self.tiles[i], self.tiles[j]
                if not a.buffer(0.01).intersects(b):
                    continue
                sh = a.boundary.intersection(b.buffer(0.01))
                lines = [g for g in getattr(sh, "geoms", [sh]) if isinstance(g, LineString)]
                if not lines:
                    continue
                merged = linemerge(MultiLineString(lines)) if len(lines) > 1 else lines[0]
                for ln in getattr(merged, "geoms", [merged]):
                    for run in self._straight_runs(ln):
                        out.append((i, j, run))
        return out

    @staticmethod
    def _straight_runs(ln, tol_deg=2.0):
        c = list(ln.coords)
        runs, start = [], 0
        for k in range(1, len(c) - 1):
            a = math.atan2(c[k][1] - c[k - 1][1], c[k][0] - c[k - 1][0])
            b = math.atan2(c[k + 1][1] - c[k][1], c[k + 1][0] - c[k][0])
            if abs((math.degrees(b - a) + 180) % 360 - 180) > tol_deg:
                runs.append(LineString(c[start:k + 1]))
                start = k
        runs.append(LineString(c[start:]))
        return [LineString([r.coords[0], r.coords[-1]]) for r in runs if r.length > 1.0]

    def place_hardware(self):
        dowels, bowties, used = [], [], []
        clear = C["HW_CLEAR"]
        for i, j, run in self.seams():
            L = run.length
            (x0, y0), (x1, y1) = run.coords
            ux, uy = (x1 - x0) / L, (y1 - y0) / L
            nx, ny = -uy, ux
            mid = run.interpolate(0.5, normalized=True)
            if not self.tiles[i].buffer(1e-6).contains(Point(mid.x + nx * 0.5, mid.y + ny * 0.5)):
                nx, ny = -nx, -ny
            ang_i = math.degrees(math.atan2(ny, nx))        # pointing into tile i
            pair = self.tiles[i].union(self.tiles[j]).buffer(-2.5)
            cands = []
            if L >= C["SEAM_MIN_DOWEL"]:
                lo, hi = min(12.0, L / 2), max(L - 12.0, L / 2)
                n = max(1, math.ceil((hi - lo) / C["DOWEL_PITCH"]))
                for k in range(n):
                    cands.append(("d", lo + (hi - lo) * (k + 0.5) / n))
            if L >= C["SEAM_MIN_KEY"]:
                nb = max(1, int(math.floor((L - 50) / (2 * C["DOWEL_PITCH"]))) + 1)
                for k in range(nb):
                    cands.append(("b", L * (k + 0.5) / nb))
            # keys first at their slots; dowels shift along the seam to keep clear of keys
            placed_b = []
            for kind, s in sorted(cands, key=lambda c: c[0] != "b"):
                for shift in [0] + [d * t for t in range(4, 60, 4) for d in (1, -1)]:
                    ss = s + shift
                    if not (6 <= ss <= L - 6):
                        continue
                    x, y = x0 + ux * ss, y0 + uy * ss
                    foot = (bowtie_poly(x, y, ang_i).buffer(1.5) if kind == "b" else dowel_foot(x, y, ang_i))
                    if not foot.within(pair):
                        continue
                    if any(foot.distance(f) < (clear - 10) for f in used):
                        continue
                    used.append(foot)
                    (bowties if kind == "b" else dowels).append([x, y, ang_i, i, j])
                    break
        self.dowels, self.bowties, self.hw_used = dowels, bowties, used

    def place_keyholes(self, n=None, top_margin=40.0):
        x0, y0, x1, y1 = self.outline.bounds
        w = x1 - x0
        if n is None:
            n = max(2, min(4, math.ceil(w / C["KEYHOLE_SPACING"])))
        targets = np.linspace(x0 + w * 0.15, x1 - w * 0.15, n)

        def ok(x, y):
            pad = keyhole_pad(x, y)
            t = self.tile_of((x, y + C["KH_TRAVEL"] / 2))
            return (t is not None and pad.within(self.tiles[t].buffer(-4))
                    and all(pad.distance(f) > 4 for f in self.hw_used)), t

        def top_y(x):
            for y in np.arange(y1 - top_margin, y0, -2.0):
                if ok(x, y)[0]:
                    return y
            return None

        best = []
        for tx in targets:
            opts = [(top_y(tx + dx), tx + dx) for dx in np.arange(-60, 61, 6)]
            opts = [o for o in opts if o[0] is not None]
            assert opts, f"no keyhole position near x={tx:.0f}"
            best.append(max(opts, key=lambda o: (o[0], -abs(o[1] - tx))))
        level = min(y for y, _ in best)
        keys = []
        for y, x in best:
            for dx in [0] + [s * d for d in range(3, 90, 3) for s in (1, -1)]:
                good, t = ok(x + dx, level)
                if good:
                    keys.append([x + dx, level, t])
                    break
            else:
                raise AssertionError(f"no keyhole on the level line y={level:.0f} near x={x:.0f}")
        self.keyholes = keys

    # ------------------------------------------------------------ per-tile geometry
    def _clip_layers(self):
        per_tile = [[] for _ in self.tiles]
        for ti, tile in enumerate(self.tiles):
            done = {}
            for li, L in enumerate(self.layers):
                g = L["geom"].intersection(tile)
                if L["support"] is not None:
                    g = g.intersection(done.get(L["support"], Polygon()))
                r = max(L["min_feat"], self.open_min) / 2
                g = g.buffer(-r, join_style=1).buffer(r, join_style=1)
                if L["support"] is not None:
                    g = g.intersection(done.get(L["support"], Polygon())).buffer(-0.01).buffer(0.01)
                g = unary_union([p for p in polys_of(g) if p.area > 1.5])
                done[li] = g
                if not g.is_empty:
                    per_tile[ti].append((L["c"], L["z0"], L["z1"], g))
        return per_tile

    # ------------------------------------------------------------ output
    def write(self, keyholes=None, detail=None):
        self.place_hardware()
        self.place_keyholes(keyholes)
        d = DESIGNS / self.slug
        d.mkdir(parents=True, exist_ok=True)
        layers = self._clip_layers()
        nt = len(self.tiles)
        has = [{0} for _ in range(nt)]
        for ti in range(nt):
            for c, *_ in layers[ti]:
                has[ti].add(c)
        for c, t, *_ in self.meshes:
            has[t].add(c)
        tdw = [[] for _ in range(nt)]
        tbw = [[] for _ in range(nt)]
        tkh = [[] for _ in range(nt)]
        for x, y, a, i, j in self.dowels:
            tdw[i].append([x, y, a]); tdw[j].append([x, y, a + 180])
        for x, y, a, i, j in self.bowties:
            tbw[i].append([x, y, a]); tbw[j].append([x, y, a])
        for x, y, t in self.keyholes:
            tkh[t].append([x, y])

        def ent(g):
            return "[" + ",".join(poly_entry(p, 0.01) for p in polys_of(g)) + "]"

        def lst(v):
            return "[" + ",".join("[" + ",".join(fmt(a) for a in e) + "]" for e in v) + "]"

        s = [f"// GENERATED by {self.meta['generator']} via tools/flux/xl.py — do not edit; re-run the generator.\n"]
        s.append(f"XL_TILES = {nt};\nN_PINS = {len(self.dowels)};\nN_KEYS = {len(self.bowties)};\n")
        s.append("COLOURS = [" + ",".join(f'"{c[0]}"' for c in self.colours) + "];\n")
        s.append("OUTLINE = " + ent(self.outline) + ";\n")
        s.append("TILE_FOOT = [\n" + ",\n".join(ent(t) for t in self.tiles) + "\n];\n")
        s.append("TILE_LAYERS = [\n" + ",\n".join(
            "[" + ",".join(f"[{c},{fmt(z0)},{fmt(z1)},{ent(g)}]" for c, z0, z1, g in layers[ti]) + "]"
            for ti in range(nt)) + "\n];\n")
        s.append("TILE_MESH = [\n" + ",\n".join(
            "[" + ",".join(
                "[" + f"{c}," + "[" + ",".join(f"[{fmt(a)},{fmt(b)},{fmt(z)}]" for a, b, z in pts) + "],["
                + ",".join("[" + ",".join(map(str, f)) + "]" for f in faces) + "]]"
                for c, t, pts, faces in self.meshes if t == ti) + "]" for ti in range(nt)) + "\n];\n")
        s.append("TILE_DOWELS = [" + ",".join(lst(v) for v in tdw) + "];\n")
        s.append("TILE_BOWTIES = [" + ",".join(lst(v) for v in tbw) + "];\n")
        s.append("TILE_KEYHOLES = [" + ",".join(lst(v) for v in tkh) + "];\n")
        (d / "data.scad").write_text("".join(s))
        (d / "art.scad").write_text(ART_TEMPLATE.format(id=self.meta["id"], name=self.meta["name"],
                                                       frame=self.meta["frame"], gen=self.meta["generator"]))
        # ---- meta
        names = [f"t{ti:02d}" for ti in range(nt)]
        plates, parts = {}, []
        for ti in range(nt):
            br = [{"c": [x, y], "l": C["BOWTIE_L"], "w": C["BOWTIE_W"], "ang": a, "z": C["BOWTIE_DEPTH"] + 0.05}
                  for x, y, a in tbw[ti]]
            plates[names[ti]] = {"place": [0, 0, 0], "keyholes": tkh[ti], "bridges": br}
            for c in sorted(has[ti]):
                hx, fil, fin = self.colours[c]
                parts.append({"name": f"{names[ti]}_c{c}", "plate": names[ti], "color": hx, "finish": fin,
                              "filament": fil, "ams": c + 1,
                              "defines": ['PART="tile"', f"TILE={ti}", f"COL={c}"]})
        plates["hardware"] = {"place": [0, 0, 0], "on_wall": False, "hardware": True}
        parts += [{"name": "pins", "plate": "hardware", "color": "#B8B4AC", "finish": "matte",
                   "filament": "any PLA (pins)", "ams": 1, "count": len(self.dowels), "hardware": True,
                   "defines": ['PART="pins"']},
                  {"name": "keys", "plate": "hardware", "color": "#B8B4AC", "finish": "matte",
                   "filament": "any PLA (keys)", "ams": 1, "count": len(self.bowties), "hardware": True,
                   "defines": ['PART="keys"']}]
        x0, y0, x1, y1 = self.outline.bounds
        meta = dict(self.meta)
        meta.update({"size_mm": [round(x1 - x0), round(y1 - y0)], "rigid": True, "plates": plates, "parts": parts,
                     "xl": {"tiles": nt, "dowels": self.dowels, "bowties": self.bowties,
                            "seam_length_mm": round(sum(r.length for _, _, r in self.seams())),
                            "detail": detail or [0, 0, 220]}})
        (d / "meta.json").write_text(json.dumps(meta, indent=1, ensure_ascii=False) + "\n")
        print(f"{self.slug}: {nt} tiles, {len(self.dowels)} pins, {len(self.bowties)} keys, "
              f"{len(self.keyholes)} keyholes at y={self.keyholes[0][1]:.0f}, "
              f"{sum(len(l) for l in layers)} layer pieces, {len(self.meshes)} meshes")
        return meta


ART_TEMPLATE = """// FLUX {id} · {name} — {frame}.
// Large piece assembled from tiles. Design parameters live at the top of
// {gen}, which writes data.scad (geometry clipped per tile + joint
// hardware); this file only assembles it. Joint numbers: lib/wallart.scad (XL section).
include <../../../lib/wallart.scad>
include <data.scad>

PART = "assembly";   // "tile" (choose TILE and COL) | "pins" | "keys" | "assembly"
TILE = 0;            // tile index, 0 .. XL_TILES - 1 (top row first, left to right)
COL  = 0;            // colour index (0 = base slab colour)

module polys(list) for (p = list) polygon(p[0], p[1]);
module colour_body(t, c) union() {{
    for (L = TILE_LAYERS[t]) if (L[0] == c) translate([0, 0, L[1]]) linear_extrude(L[2] - L[1]) polys(L[3]);
    for (M = TILE_MESH[t]) if (M[0] == c) polyhedron(M[1], M[2]);
}}
module tile_part(t, c) difference() {{
    union() {{
        if (c == 0) linear_extrude(XL_BASE_T) polys(TILE_FOOT[t]);
        colour_body(t, c);
    }}
    xl_cuts(TILE_DOWELS[t], TILE_BOWTIES[t], TILE_KEYHOLES[t]);
}}
module pins() for (i = [0 : max(0, N_PINS - 1)]) translate([(i % 12) * 8, floor(i / 12) * 8, 0]) pin();
module keys() for (i = [0 : max(0, N_KEYS - 1)]) translate([(i % 5) * 46, -14 - floor(i / 5) * 14, 0]) bowtie_key();

if (PART == "tile") tile_part(TILE, COL);
else if (PART == "pins") pins();
else if (PART == "keys") keys();
else for (t = [0 : XL_TILES - 1], c = [0 : len(COLOURS) - 1]) color(COLOURS[c]) tile_part(t, c);
"""
