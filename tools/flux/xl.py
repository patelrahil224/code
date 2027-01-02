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
import shapely
from shapely.affinity import rotate as srotate, translate as stranslate
from shapely.geometry import LineString, MultiLineString, Point, Polygon, box
from shapely.ops import linemerge, unary_union

from gen_util import fmt, polys_of, poly_entry
from lib import C, DESIGNS

KH_PAD_MARGIN = 5.0


def thin_area(g, width):
    """Area of the parts of g narrower than width (morphological opening loss), as the check measures it."""
    r = width / 2 - 0.01
    if g.is_empty:
        return 0.0
    lost = g.difference(g.buffer(-r, quad_segs=8).buffer(r, quad_segs=8))
    return sum(p.area for p in polys_of(lost) if p.area > 0.3)


def snap(g, grid=0.001):
    """Snap coordinates to the 0.001 mm grid of OpenSCAD's CSG export (shared edges snap identically),
    then drop the precision model (shapely keeps it attached and later predicates misbehave)."""
    return shapely.set_precision(shapely.set_precision(g, grid), 0)


def bridge_pinches(g, w=0.2):
    """Pieces of one layer that touch at a single point extrude to a non-manifold edge.
    Join them with a w x w bridge at the contact (w well above the 0.001 mm CSG rounding)."""
    from shapely.strtree import STRtree
    from shapely.ops import nearest_points
    ps = polys_of(g)
    bridges = []
    for p in ps:                     # a polygon whose own rings touch (a hole touching its shell)
        rings = [p.exterior, *p.interiors]
        for i in range(len(rings)):
            for j in range(i + 1, len(rings)):
                if rings[i].distance(rings[j]) < 1e-6:
                    for pt in getattr(rings[i].intersection(rings[j]), "geoms", [rings[i].intersection(rings[j])]):
                        if not pt.is_empty:
                            c = pt.centroid
                            bridges.append(box(c.x - w / 2, c.y - w / 2, c.x + w / 2, c.y + w / 2))
    if len(ps) < 2:
        return unary_union(ps + bridges) if bridges else g
    tree = STRtree(ps)
    for i, p in enumerate(ps):
        for j in tree.query(p.buffer(1e-6)):
            if j <= i:
                continue
            q = ps[j]
            if p.distance(q) < 1e-6 and p.intersection(q).area < 1e-9:
                a, _ = nearest_points(p, q)
                bridges.append(box(a.x - w / 2, a.y - w / 2, a.x + w / 2, a.y + w / 2))
    return unary_union(ps + bridges) if bridges else g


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
    def __init__(self, slug, meta, outline, colours, tiles=None, grid=None, open_min=0.9, part_opts=None):
        """slug: '15-daylight'; meta: id/name/frame/read/generator/wall/print...;
        colours: [(hex, filament, finish)] with colours[0] = the base slab colour;
        tiles: list of Polygons, or grid=(xs, ys) cut positions (lists of x and y edges)."""
        self.slug, self.meta, self.outline, self.colours = slug, meta, outline, colours
        self.open_min = open_min
        self.part_opts = part_opts or {}     # colour -> extra part keys (e.g. taper_ok)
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
        for i in range(len(pieces)):
            p = pieces[i]
            op = p.buffer(-0.6, join_style=2).buffer(0.6, join_style=2).intersection(p)    # mitre: keeps square corners
            op = p if op.is_empty else op
            for w in polys_of(p.difference(op)):
                if w.area < 1.0:                   # corner crumbs: drop (an invisible notch)
                    continue
                if w.area > 30:                    # not a sliver: it stays with its tile
                    op = unary_union([op, w])
                    continue
                host = max((j for j in range(len(pieces)) if j != i),
                           key=lambda j: pieces[j].buffer(0.05).intersection(w.buffer(0.05)).area, default=None)
                merged = unary_union([pieces[host], w]).buffer(0) if host is not None else None
                if (merged is not None and pieces[host].buffer(0.05).intersects(w)
                        and max(merged.bounds[2] - merged.bounds[0], merged.bounds[3] - merged.bounds[1]) <= C["MAX_PART"]):
                    pieces[host] = merged
                elif w.area > 5:
                    op = unary_union([op, w])
            # blunt ACUTE corners only (e.g. a seam meeting a 45° outline edge): their tips are thinner
            # than a nozzle line; square corners (crumb 0.08 mm²) are left alone
            rnd = op.buffer(-0.45, join_style=1).buffer(0.45, join_style=1)
            for w in polys_of(op.difference(rnd)):
                if w.area <= 0.25:
                    continue
                op = op.difference(w)
                host = max((j for j in range(len(pieces)) if j != i),
                           key=lambda j: pieces[j].buffer(0.05).intersection(w.buffer(0.05)).area, default=None)
                merged = unary_union([pieces[host], w]).buffer(0) if host is not None else None
                if (merged is not None and pieces[host].buffer(0.05).intersects(w)
                        and max(merged.bounds[2] - merged.bounds[0], merged.bounds[3] - merged.bounds[1]) <= C["MAX_PART"]):
                    pieces[host] = merged
            pieces[i] = op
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
    def add_layer(self, c, z0, z1, geom, min_feat=0.8, support=None, group=None):
        """A prismatic colour layer. support: index of a previous layer it must sit on.
        group: layers with the same group tile one region together (e.g. black plate + gold
        grooves); slivers that sliver-removal takes from one are handed to a neighbour."""
        self.layers.append(dict(c=c, z0=z0, z1=z1, geom=geom, min_feat=min_feat, support=support, group=group))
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
        """Per tile pair: dowels every <= DOWEL_PITCH and >= 1 key per ~200 mm of seam, each
        put on a straight stretch long enough for it and kept clear of other hardware."""
        dowels, bowties, used = [], [], []
        pairs = {}
        for i, j, run in self.seams():
            pairs.setdefault((i, j), []).append(run)
        for (i, j), runs in pairs.items():
            T = sum(r.length for r in runs)
            # close float-noise gaps between the two tiles first (jigsaw edges), then keep 1.5 mm off the outline
            pair = self.tiles[i].union(self.tiles[j]).buffer(0.02, join_style=2).buffer(-1.52, join_style=2)
            want = []
            if T >= C["SEAM_MIN_KEY"]:
                want += [("b", (k + 0.5) / max(1, round(T / 200))) for k in range(max(1, round(T / 200)))]
            if T >= C["SEAM_MIN_DOWEL"]:
                nd = max(1, math.ceil((T - 24) / C["DOWEL_PITCH"]))
                want += [("d", (k + 0.5) / nd) for k in range(nd)]
            offs = np.cumsum([0] + [r.length for r in runs])

            def at(arc):                       # point on the seam at arc length -> (run, s)
                k = int(np.clip(np.searchsorted(offs, arc, side="right") - 1, 0, len(runs) - 1))
                return runs[k], arc - offs[k]

            for kind, frac in sorted(want, key=lambda w: w[0] != "b"):
                need = (C["BOWTIE_W"] / 2 + 3) if kind == "b" else (C["DOWEL_HOLE"] / 2 + 2.5)
                for shift in [0] + [d * t for t in np.arange(1.5, 150, 1.5) for d in (1, -1)]:
                    arc = frac * T + shift
                    if not (0 <= arc <= T):
                        continue
                    run, s_ = at(arc)
                    if not (need <= s_ <= run.length - need):
                        continue
                    (x0, y0), (x1, y1) = run.coords
                    ux, uy = (x1 - x0) / run.length, (y1 - y0) / run.length
                    nx, ny = -uy, ux
                    mx, my = x0 + ux * s_, y0 + uy * s_
                    if not self.tiles[i].buffer(1e-6).contains(Point(mx + nx * 0.5, my + ny * 0.5)):
                        nx, ny = -nx, -ny
                    normal = math.degrees(math.atan2(ny, nx))    # pointing into tile i
                    found = None
                    for tilt in (0, 15, -15, 30, -30):            # tilt the axis near a three-tile corner
                        ang_i = normal + tilt
                        foot = bowtie_poly(mx, my, ang_i).buffer(1.5) if kind == "b" else dowel_foot(mx, my, ang_i)
                        if foot.within(pair) and all(foot.distance(f) >= 1.0 for f in used):   # footprints include a 1.5 mm wall
                            found = (foot, ang_i)
                            break
                    if found is None:
                        continue
                    used.append(found[0])
                    (bowties if kind == "b" else dowels).append([mx, my, found[1], i, j])
                    break
        self.dowels, self.bowties, self.hw_used = dowels, bowties, used

    def unjoined(self):
        """Tile pairs whose seam needs a dowel / key but got none (after place_hardware)."""
        need = {}
        for i, j, run in self.seams():
            need[(i, j)] = need.get((i, j), 0) + run.length
        have_d = {(i, j) for *_, i, j in self.dowels}
        have_b = {(i, j) for *_, i, j in self.bowties}
        return [(p, T) for p, T in need.items()
                if (T >= C["SEAM_MIN_DOWEL"] + 2 and p not in have_d) or (T >= C["SEAM_MIN_KEY"] + 4 and p not in have_b)]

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
                keys = None
                break
        if keys is None:       # no common level line (shaped pieces): each keyhole at its own best height
            keys = [[x, y, ok(x, y)[1]] for y, x in best]
            self.level = False
        else:
            self.level = True
        self.keyholes = keys

    # ------------------------------------------------------------ per-tile geometry
    def _clip_layers(self):
        per_tile = [[] for _ in self.tiles]
        for ti, tile in enumerate(self.tiles):
            done = {}
            inner = tile.buffer(-0.02, join_style=2)          # a hair inside the slab outline
            for li, L in enumerate(self.layers):
                # each supported terrace stops 0.01 mm further from the seam than the one below it,
                # so vertex rounding can never leave its edge hanging over
                depth, sup = 0, L["support"]
                while sup is not None:
                    depth, sup = depth + 1, self.layers[sup]["support"]
                g = L["geom"].intersection(tile.buffer(-0.02 - 0.01 * depth, join_style=2) if depth else inner)
                raw = g
                if L["support"] is not None:
                    g = g.intersection(done.get(L["support"], Polygon()))
                r = max(L["min_feat"], self.open_min) / 2
                g = g.buffer(-r, join_style=1).buffer(r, join_style=1).intersection(raw)
                if L["support"] is not None:
                    g = g.intersection(done.get(L["support"], Polygon())).buffer(-0.01).buffer(0.01)
                g = unary_union([p for p in polys_of(g) if p.area > 1.5])
                done[li] = g
            # complementary groups: hand removed slivers back to a touching member
            groups = {}
            for li, L in enumerate(self.layers):
                if L["group"] is not None:
                    groups.setdefault(L["group"], []).append(li)
            for members in groups.values():
                target = unary_union([self.layers[li]["geom"].intersection(tile) for li in members])
                left = target.difference(unary_union([done[li] for li in members]))
                edge = tile.boundary.buffer(0.1)
                for piece in polys_of(left):
                    if piece.area < 0.01 or piece.intersects(edge):
                        continue      # seam-edge slivers are dropped: a notch open to the seam, not a slot
                    hosts = sorted(members, key=lambda li: -done[li].buffer(0.05).intersection(piece.buffer(0.05)).area)
                    for host in hosts:
                        if done[host].buffer(0.05).intersection(piece.buffer(0.05)).area <= 0:
                            break
                        local = unary_union([done[host].intersection(piece.buffer(3)), piece])
                        before = done[host].intersection(piece.buffer(3))
                        mf_ = max(self.layers[host]["min_feat"], C["MIN_FEATURE"])
                        if thin_area(local, mf_) <= thin_area(before, mf_) + 0.05:   # must not create a spur
                            done[host] = unary_union([done[host], piece])
                            break
            for li, L in enumerate(self.layers):
                g = done.get(li)
                if g is not None and not g.is_empty:
                    g = g.buffer(0.02, join_style=2).buffer(-0.02, join_style=2)   # near-touches (< 0.04 mm) -> solid necks
                    g = bridge_pinches(g)   # pieces touching at one point -> one solid (no non-manifold edge)
                    g = snap(g)   # snap to the CSG export grid: OpenSCAD sees exactly this
                    g = unary_union([p for p in polys_of(g) if p.area > 1.5])
                if g is not None and not g.is_empty:
                    per_tile[ti].append((L["c"], L["z0"], L["z1"], g, L["group"] is not None))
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

        def ent(g, tol=0.01):
            # tiling (grouped) layers are written unsimplified: neighbours must keep identical edges
            return "[" + ",".join(poly_entry(p, tol) for p in polys_of(g)) + "]"

        def lst(v):
            return "[" + ",".join("[" + ",".join(fmt(a) for a in e) + "]" for e in v) + "]"

        s = [f"// GENERATED by {self.meta['generator']} via tools/flux/xl.py — do not edit; re-run the generator.\n"]
        s.append(f"XL_TILES = {nt};\nN_PINS = {len(self.dowels)};\nN_KEYS = {len(self.bowties)};\n")
        s.append("COLOURS = [" + ",".join(f'"{c[0]}"' for c in self.colours) + "];\n")
        s.append("OUTLINE = " + ent(self.outline) + ";\n")
        s.append("TILE_FOOT = [\n" + ",\n".join(ent(t) for t in self.tiles) + "\n];\n")
        s.append("TILE_LAYERS = [\n" + ",\n".join(
            "[" + ",".join(f"[{c},{fmt(z0)},{fmt(z1)},{ent(g, 0 if grp else 0.01)}]" for c, z0, z1, g, grp in layers[ti]) + "]"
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
                              "defines": ['PART="tile"', f"TILE={ti}", f"COL={c}"], **self.part_opts.get(c, {})})
        plates["pins"] = {"place": [0, 0, 0], "on_wall": False, "hardware": True}
        plates["keys"] = {"place": [0, 0, 0], "on_wall": False, "hardware": True}
        parts += [{"name": "pins", "plate": "pins", "color": "#B8B4AC", "finish": "matte",
                   "filament": "any PLA (pins)", "ams": 1, "count": len(self.dowels), "hardware": True,
                   "defines": ['PART="pins"']},
                  {"name": "keys", "plate": "keys", "color": "#B8B4AC", "finish": "matte",
                   "filament": "any PLA (keys)", "ams": 1, "count": len(self.bowties), "hardware": True,
                   "defines": ['PART="keys"']}]
        x0, y0, x1, y1 = self.outline.bounds
        meta = dict(self.meta)
        meta.update({"size_mm": [round(x1 - x0), round(y1 - y0)], "rigid": True, "plates": plates, "parts": parts,
                     "xl": {"tiles": nt, "dowels": self.dowels, "bowties": self.bowties,
                            "seam_length_mm": round(sum(r.length for _, _, r in self.seams())),
                            "keyholes_level": self.level,
                            "detail": detail or [0, 0, 220]}})
        (d / "meta.json").write_text(json.dumps(meta, indent=1, ensure_ascii=False) + "\n")
        print(f"{self.slug}: {nt} tiles, {len(self.dowels)} pins, {len(self.bowties)} keys, "
              f"{len(self.keyholes)} keyholes {'level at y=' + format(self.keyholes[0][1], '.0f') if self.level else 'at individual heights'}, "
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
module keys() for (i = [0 : max(0, N_KEYS - 1)]) translate([(i % 5) * 46, floor(i / 5) * 14, 0]) bowtie_key();

if (PART == "tile") tile_part(TILE, COL);
else if (PART == "pins") pins();
else if (PART == "keys") keys();
else for (t = [0 : XL_TILES - 1], c = [0 : len(COLOURS) - 1]) color(COLOURS[c]) tile_part(t, c);
"""
