"""06 NAUTILUS: the stand as a shell. One logarithmic spiral wall (growth
3x per turn) rises from the mouth to a high centre; radial septa cut it
into chambers. The mouth chambers are solid to just under the charger top
and hide the charger(s); the next ones hold toothpaste, floss and
interdental brushes. The top 1.2 mm of the spiral is a gold filament
(AMS) that draws the spiral. The spiral grows until everything fits."""
import functools

import numpy as np
from shapely.geometry import Polygon

import luxe

G = 3.0                      # radial growth per turn
MOUTH = 8.0                  # angle of the shell's mouth, degrees (front right)
CENTRE_H = 132.0             # wall height at the centre
RIB_PITCH = 7.5              # growth ribs along the outer whorl
RIB_R = 1.2
RIM_UP = 6.0                 # wall above the charger platform at the mouth
CAP = 1.2                    # gold edge height
R_MIN = 9.0
CORE_GAP = 17.0              # fill the centre where the whorls get narrower
# sectors from the mouth backwards: (name, degrees)
SECTORS = {1: [("charger", 74), ("paste", 84), ("floss", 96), ("interdental", 106)],
           2: [("charger", 72), ("charger", 72), ("paste", 78), ("floss", 80), ("interdental", 58)]}
REACH = {"floss": 34, "interdental": 50, "paste": 78}   # wall left above a bay floor
NEED = {"paste": (34, 30), "floss": (46, 17), "interdental": (22, 22)}
LABEL = {"paste": "toothpaste", "floss": "floss", "interdental": "interdental"}


def pol(r, t):
    a = np.radians(t)
    return np.stack([r * np.cos(a), r * np.sin(a)], axis=-1)


def radius(t, re):
    return re * G ** ((t - MOUTH) / 360.0)


def layout(f, n, re):
    wall = f["wall"]
    out, t1 = [], MOUTH
    for name, deg in SECTORS[n]:
        t0 = t1 - deg
        ts = np.linspace(t0, t1, int(deg / 3) + 2)
        poly = Polygon(np.vstack([pol(radius(ts, re), ts), pol(radius(ts[::-1] - 360, re), ts[::-1])]))
        inner = poly.buffer(-wall / 2 - 0.2, join_style=2)
        if inner.geom_type != "Polygon" or inner.is_empty:
            return None
        mid = (t0 + t1) / 2
        if name == "charger":
            shape = luxe.pocket_poly(f, grow=wall - f["wall"] / 2)
            place = luxe.fit_shape(inner, shape, [mid % 180, (mid + 90) % 180])
        else:
            place = luxe.fit_rect(inner, *NEED[name])
        if place is None:
            return None
        out.append((name, t0, t1, poly, place))
        t1 = t0
    return out


@functools.lru_cache(None)
def solve(brand, n):
    f = luxe.iface(brand)
    for re in np.arange(94, 160, 3):
        lay = layout(f, n, float(re))
        if lay:
            return float(re), lay
    raise ValueError("nautilus: chambers do not fit on the bed")


def build(brand, n):
    f = luxe.iface(brand)
    wall, floor, flush = f["wall"], f["floor"], f["flush"]
    re, lay = solve(brand, n)
    t_in = MOUTH + 360 * np.log(R_MIN / re) / np.log(G)

    def height(t):
        s = np.clip((MOUTH - t) / (360 * 1.1), 0, 1)
        return flush + RIM_UP + (CENTRE_H - flush - RIM_UP) * s ** 1.6

    ts = np.arange(t_in, MOUTH + 0.01, 2.5)
    ts[-1] = MOUTH
    r = radius(ts, re)
    inner, outer = pol(r - wall / 2, ts), pol(r + wall / 2, ts)
    body = luxe.sweep_wall(inner, outer, 0.0, height(ts) - CAP)
    edge = luxe.sweep_wall(inner, outer, height(ts) - CAP, height(ts))

    last = np.arange(MOUTH - 360, MOUTH + 0.01, 3.0)
    foot = Polygon(pol(radius(last, re), last)).buffer(wall / 2, join_style=1)
    body += luxe.extrude(luxe.coords(foot), 0, floor)

    # septa (all chamber boundaries, including the mouth)
    cuts = [MOUTH] + [t0 for _, t0, _, _, _ in lay]
    for t in cuts:
        a, b = pol(radius(t - 360, re), t), pol(radius(t, re), t)
        u = (b - a) / np.linalg.norm(b - a)
        v = np.array([-u[1], u[0]]) * wall / 2
        hh = float(min(height(t), height(t - 360))) - CAP
        body += luxe.extrude(np.array([a - v, b - v, b + v, a + v]), 0, hh)

    # spire: fill the narrow centre
    tc = MOUTH + 360 * np.log((CORE_GAP / (1 - 1 / G)) / re) / np.log(G)
    cs = np.arange(tc - 360, tc + 0.01, 4.0)
    core = Polygon(pol(radius(cs, re), cs))
    body += luxe.extrude(luxe.coords(core), 0, float(height(tc)) - 10)

    # growth ribs: flare from 0.6 mm at the foot to 1.9 mm at the rim
    t = MOUTH - 360.0
    while t < MOUTH - 4:
        rr = radius(t, re)
        lo, hi = pol(rr + wall / 2 - RIB_R + 0.6, t), pol(rr + wall / 2 - RIB_R + 1.9, t)
        body += luxe.hull((luxe.circle(RIB_R, *lo, N=24), 0.0),
                          (luxe.circle(RIB_R, *hi, N=24), float(height(t)) - CAP - 0.6))
        t += np.degrees(RIB_PITCH / rr)

    brushes, bays, holes, chargers = [], [], [], []
    for name, t0, t1, poly, (x, y, ang) in lay:
        if name == "charger":
            body += luxe.extrude(luxe.coords(poly), 0, flush)
            chargers.append((x, y, ang))
        else:
            fl = float(max(floor, height(t1) - REACH[name]))
            if fl > floor:                       # raise the floor to reach in
                body += luxe.extrude(luxe.coords(poly), 0, fl)
            holes.append((x, y, fl))
            w, d = NEED[name]
            bays.append([LABEL[name], x, y, w, d, fl, float(height(t1)), ang])
    for x, y, ang in chargers:
        pk = luxe.pocket_poly(f, x, y, ang)
        body -= luxe.extrude(luxe.coords(pk), -1, flush + 1)
        body -= luxe.hull((luxe.coords(pk), flush - 0.8),
                          (luxe.coords(pk.buffer(0.8, join_style=2)), flush + 0.05))
        body -= luxe.cord_slot(f, x, y, np.degrees(np.arctan2(y, x)) - 90, re + 20 - np.hypot(x, y))
        brushes.append([x, y, ang])
    for x, y, fl in holes:
        body -= luxe.extrude(luxe.circle(2.0, x, y), -1, fl + 1)
    edge -= body
    return {"parts": {"stand": body, "edge": edge}, "brushes": brushes, "removal": "up", "bays": bays}
