#!/usr/bin/env python3
"""UNIVERSAL: one low ring with four printed spring fingers that close
around whatever charger is pushed into it. No measuring: the fingers take
up footprints from 40 to 64 mm, round or oval. Nothing reaches up to the
brush, so charger height and handle shape do not matter. The cable leaves
through the open back.

usage: python3 universal.py            build, check, write STL + 3MF
       python3 universal.py --selftest prove that the checks can fail
"""
import json
import sys
from pathlib import Path

import numpy as np
import trimesh
from shapely.geometry import LineString, Point

HERE = Path(__file__).resolve().parent
COLL = HERE.parent
sys.path.insert(0, str(COLL / "lib"))
sys.path.insert(0, str(COLL / "tools"))
import check as C  # noqa: E402
import luxe  # noqa: E402

RING_IN = 38.0        # inside radius of the ring
RING_W = 4.0
RING_H = 16.0
FINGER_T = 1.3        # leaf thickness (spring)
FINGER_H = 12.0
PAD_R = 2.2           # rounded tip
TIP_R = 22.2          # tip centre at rest: touches a 40 mm charger
SWEEP = 70.0          # degrees a finger runs from its root to its tip
# (tip angle, direction of travel from the root): a four-way pinwheel. The
# fingers never overlap, their pushes cancel so the charger sits central,
# and a clear corridor is left at 90 deg (the back) for the cable.
FINGERS = [(77.5, 1), (167.5, 1), (257.5, 1), (347.5, 1)]
CABLE_D = 7.0         # cable plus strain-relief sleeve
MIN_GAP = 1.0         # between two fingers, so they cannot print fused
CABLE_GAP = 14.0
TWIN_PITCH = 2 * (RING_IN + RING_W) - 1.0
MAX_STRAIN = 0.02     # PETG: stay well under yield (about 4 %)

# footprints the grip must handle: (name, width, depth, superellipse n)
CHARGERS = [("smallest 40 mm round", 40, 40, 2.0), ("Oral-B pin charger (47 x 60)", 46.7, 59.9, 2.6),
            ("Sonicare pin charger (about 52 round)", 52, 52, 2.0), ("flat round puck (about 58)", 58, 58, 2.0),
            ("largest 64 mm round", 64, 64, 2.0)]


def centreline(tip_deg, sign, delta=0.0, N=80):
    """Finger centreline from root (s=0) to tip (s=1). delta bends the tip
    outwards with a cantilever shape (used to draw a loaded finger)."""
    s = np.linspace(0, 1, N)
    ang = np.radians(tip_deg - sign * SWEEP * (1 - s))
    r = RING_IN + 0.6 - (RING_IN + 0.6 - TIP_R) * s + delta * (3 * s ** 2 - s ** 3) / 2
    return np.c_[r * np.cos(ang), r * np.sin(ang)]


def loads(w, d, n, tip_deg, sign):
    """(tip deflection, highest strain) a charger of this footprint causes.
    Strain of a cantilever pushed at distance L from its root:
    1.5 * t * deflection / L^2 (an estimate, not a test)."""
    pts = centreline(tip_deg, sign)
    L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(pts, axis=0), axis=1))]
    r = np.hypot(*pts.T)
    phi = np.arctan2(pts[:, 1], pts[:, 0])
    half = np.full(len(pts), FINGER_T / 2)
    half[-1] = PAD_R
    need = luxe.polar_superellipse(phi, w, d, n) - (r - half)
    shape = (3 * (L / L[-1]) ** 2 - (L / L[-1]) ** 3) / 2
    far = L > 8.0                                 # the root itself never touches
    tip = max(float(np.max(np.where(far, need / np.maximum(shape, 1e-3), -1e9))), 0.0)
    strain = max([1.5 * FINGER_T * dn / l ** 2 for dn, l, ok in zip(need, L, far) if ok and dn > 0] + [0.0])
    return tip, strain


def finger(tip_deg, sign, delta=0.0, t=FINGER_T):
    pts = centreline(tip_deg, sign, delta)
    leaf = LineString(pts).buffer(t / 2, 16)
    m = luxe.extrude(luxe.coords(leaf), 0, FINGER_H)
    tip = pts[-1]
    out = tip / np.linalg.norm(tip)
    pad = luxe.coords(Point(*tip).buffer(PAD_R, 24))
    top = luxe.coords(Point(*(tip + out * 1.4)).buffer(0.8, 24))     # 45 deg lead-in
    return m + luxe.hull((pad, 0), (pad, FINGER_H - 3.0), (top, FINGER_H))


def ring(x):
    R = RING_IN + RING_W
    body = luxe.hull((luxe.circle(R - 1.0, x, 0, 180), 0), (luxe.circle(R, x, 0, 180), 1.0),
                     (luxe.circle(R, x, 0, 180), RING_H - 2.0), (luxe.circle(R - 1.6, x, 0, 180), RING_H))
    for a in np.arange(0, 360, 6.0):                                 # fine reeding
        px, py = x + (R - 0.35) * np.cos(np.radians(a)), (R - 0.35) * np.sin(np.radians(a))
        body += luxe.hull((luxe.circle(1.0, px, py, 16), 1.0), (luxe.circle(1.0, px, py, 16), RING_H - 2.6))
    body -= luxe.extrude(luxe.circle(RING_IN, x, 0, 180), -1, RING_H + 1)
    return body


def stand(n, deltas=None, t=FINGER_T):
    """n = 1 or 2 rings. deltas: per ring, four tip deflections (drawing)."""
    xs = [0.0] if n == 1 else [-TWIN_PITCH / 2, TWIN_PITCH / 2]
    body = ring(xs[0])
    for x in xs[1:]:
        body += ring(x)
    for x in xs:                       # inside stays clear, back stays open
        body -= luxe.extrude(luxe.circle(RING_IN, x, 0, 180), -1, RING_H + 1)
        body -= luxe.extrude(luxe.rrect(x - CABLE_GAP / 2, x + CABLE_GAP / 2, RING_IN - 6, RING_IN + 12, 1.0),
                             -1, RING_H + 1)
    for i, x in enumerate(xs):
        for k, (a, sg) in enumerate(FINGERS):
            body += finger(a, sg, deltas[i][k] if deltas else 0.0, t).translate([x, 0, 0])
    return body


def to_mesh(man):
    g = man.simplify(0.005).to_mesh()
    return trimesh.Trimesh(np.array(g.vert_properties)[:, :3], np.array(g.tri_verts), process=False)


def part_checks(mesh):
    meta = {"bridges": []}
    out = []
    for c in (C.c_watertight, C.c_bed, C.c_wall, C.c_overhang):
        out += c(mesh, None, meta)
    return out


def fit_checks(chargers=CHARGERS):
    out = []
    for name, w, d, n in chargers:
        for a, sg in FINGERS:
            tip, strain = loads(w, d, n, a, sg)
            if TIP_R + tip + PAD_R > RING_IN + 0.01:
                out.append(f"fit: {name}: finger at {a} deg would have to bend {tip:.1f} mm, into the ring")
            if strain > MAX_STRAIN:
                out.append(f"fit: {name}: finger at {a} deg strains {100 * strain:.1f} % > {100 * MAX_STRAIN:.0f} %")
        if max(loads(w, d, n, a, sg)[0] for a, sg in FINGERS) <= 0 and min(w, d) < 2 * (TIP_R - PAD_R):
            out.append(f"fit: {name}: too small, no finger touches it")
    return out


def free_checks(chargers=CHARGERS):
    """Fingers must not touch each other (they would fuse and stop being
    springs) and must leave the cable corridor open, at rest and loaded."""
    out = []
    corridor = LineString([(0, 27.0), (0, RING_IN)]).buffer(CABLE_D / 2)
    states = [("at rest", [0.0] * len(FINGERS))]
    states += [(n, [loads(w, d, e, a, sg)[0] for a, sg in FINGERS]) for n, w, d, e in chargers]
    for name, bends in states:
        shapes = []
        for (a, sg), bend in zip(FINGERS, bends):
            pts = centreline(a, sg, bend)
            shapes.append(LineString(pts).buffer(FINGER_T / 2).union(Point(*pts[-1]).buffer(PAD_R)))
        for i in range(len(shapes)):
            for j in range(i + 1, len(shapes)):
                gap = shapes[i].distance(shapes[j])
                if gap < MIN_GAP:
                    out.append(f"free: {name}: fingers {i} and {j} are {gap:.1f} mm apart (< {MIN_GAP})")
            if shapes[i].intersects(corridor):
                out.append(f"free: {name}: finger {i} blocks the cable corridor")
    return out


def selftest():
    cases = [("charger too big (80 mm)", fit_checks([("80 mm", 80, 80, 2.0)])),
             ("charger too small (30 mm)", fit_checks([("30 mm", 30, 30, 2.0)])),
             ("finger thinner than 1.2 mm", [p for p in part_checks(to_mesh(stand(1, t=0.8))) if p.startswith("wall")]),
             ("finger stiff and thick (strain)", None)]
    global FINGER_T
    FINGER_T = 3.2
    cases[3] = ("finger stiff and thick (strain)", [p for p in fit_checks() if "strains" in p])
    FINGER_T = 1.3
    global FINGERS
    keep = FINGERS
    FINGERS = [(45, 1), (135, -1), (225, 1), (315, -1)]     # the crossed layout
    cases.append(("fingers that cross", [p for p in free_checks() if "apart" in p]))
    FINGERS = [(45, 1), (135, 1), (225, 1), (315, 1)]       # a finger across the back
    cases.append(("finger across the cable", [p for p in free_checks() if "corridor" in p]))
    FINGERS = keep
    ok = True
    for name, probs in cases:
        ok &= bool(probs)
        print(f"{'ok  ' if probs else 'MISS'} {name:34s} -> {probs[0] if probs else 'no failure reported'}")
    print("all checks proven" if ok else "SOME CHECKS NEVER FAIL")
    return ok


def main():
    if "--selftest" in sys.argv:
        sys.exit(0 if selftest() else 1)
    failed = fit_checks() + free_checks()
    for name, w, d, n in CHARGERS:
        res = [loads(w, d, n, a, sg) for a, sg in FINGERS]
        print(f"     {name:40s} tip bends {min(r[0] for r in res):4.1f}..{max(r[0] for r in res):4.1f} mm, "
              f"strain up to {100 * max(r[1] for r in res):.1f} %")
    (HERE / "stl").mkdir(exist_ok=True)
    for n in (1, 2):
        mesh = to_mesh(stand(n))
        f = HERE / "stl" / f"universal-{n}.stl"
        mesh.export(f)
        trimesh.load(f, force="mesh").export(f.with_suffix(".3mf"))
        probs = part_checks(mesh)
        failed += probs
        ext = mesh.bounds[1] - mesh.bounds[0]
        print(f"{'FAIL' if probs else 'pass'} universal-{n}: {ext[0]:.0f} x {ext[1]:.0f} x {ext[2]:.0f} mm, "
              f"{mesh.volume / 1000:.0f} cm3 {probs}")
    for p in fit_checks() + free_checks():
        print("FAIL", p)
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
