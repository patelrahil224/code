"""08 ORGAN: the stand as a pipe organ. A facade of touching pipes rises
behind everything, tallest over each brush and stepping down by a constant
ratio, each with a brass "mouth" (second AMS colour). The charger(s) sit
flush in the plinth; toothpaste, interdentals and floss live in three
larger pipes."""
import numpy as np
from shapely.geometry import LineString, Point
from shapely.ops import unary_union

import luxe

PIPE_R = 6.0
PITCH = 11.2                  # pipes overlap by 0.8 and fuse into one wall
RATIO = 0.945                 # height ratio from one pipe to the next
H_MAX_UP = 116.0              # tallest pipe above the brush seat
H_MIN = 74.0
FOOT = 2.4                    # shadow gap inset
# accessory pipes: inner size, top height, depth below the top
BAY_WALL = 2.8                # thicker: the mouth is cut 1.35 into it
BAYS = {"toothpaste": dict(r=22.0, top=96.0, floor=2.0, need=(34, 30)),
        "interdental": dict(r=16.0, top=81.0, floor=36.0, need=(22, 22)),
        "floss": dict(half=16.5, r=10.5, top=68.0, floor=30.0, need=(46, 17))}
ORDER = {1: ["brush", "toothpaste", "interdental", "floss"],
         2: ["brush", "interdental", "toothpaste", "floss", "brush"]}


def outline(name, cx, grow=0.0):
    b = BAYS[name]
    if name == "floss":              # runs front to back, to save width
        return LineString([(cx, -b["half"]), (cx, b["half"])]).buffer(b["r"] + grow, 48)
    return Point(cx, 0).buffer(b["r"] + grow, 48)


def mouth(x, yc, r, z, w):
    """A raised organ lip on the front of a pipe: pointed top and bottom
    (both under 45 degrees), 1.4 mm proud and 0.8 mm bedded in."""
    hw, p = w / 2, w / 2 * 1.12          # p = point height: 48 degree faces
    prof = np.array([(0, -p), (hw, 0), (hw, w * 0.35), (0, w * 0.35 + p), (-hw, w * 0.35), (-hw, 0)])
    return luxe.extrude(prof, 0, 2.2).rotate([90, 0, 0]).translate([x, yc - r + 0.8, z])


def build(brand, n):
    f = luxe.iface(brand)
    flush, seat, wall = f["flush"], f["seat"], BAY_WALL
    widths = []
    for item in ORDER[n]:
        if item == "brush":
            widths.append(f["pw"] + 7)
        else:
            widths.append(2 * (BAYS[item]["r"] + wall) + 1.5)
    total = sum(widths)
    xs, x = [], -total / 2
    for w in widths:
        xs.append(x + w / 2)
        x += w
    brush_x = [x for x, item in zip(xs, ORDER[n]) if item == "brush"]

    yb = f["pd"] / 2 + 3.0 + PIPE_R                     # facade axis
    m = int((total - 2 * PIPE_R) // PITCH) + 1
    px = (np.arange(m) - (m - 1) / 2) * PITCH
    h_max = seat + H_MAX_UP
    heights = [max(H_MIN, h_max * RATIO ** (min(abs(p - bx) for bx in brush_x) / PITCH)) for p in px]

    parts = [luxe.pocket_poly(f, bx, 0, 0, grow=8.0) for bx in brush_x]
    parts += [outline(item, x, wall + 3) for x, item in zip(xs, ORDER[n]) if item != "brush"]
    parts += [Point(p, yb).buffer(PIPE_R + 1.5, 32) for p in px]
    base = unary_union(parts).convex_hull
    inset = luxe.coords(base.buffer(-FOOT, join_style=1))
    full = luxe.coords(base)
    top = luxe.coords(base.buffer(-1.0, join_style=1))
    body = luxe.hull((inset, 0), (inset, 1.6), (full, 1.6 + 1.2 * FOOT), (full, flush - 1.0), (top, flush))

    mouths = []
    for p, h in zip(px, heights):
        body += luxe.hull((luxe.circle(PIPE_R, p, yb, 64), 3.0), (luxe.circle(PIPE_R, p, yb, 64), h - 1.4),
                          (luxe.circle(PIPE_R - 1.4, p, yb, 64), h))
        body -= luxe.extrude(luxe.circle(3.0, p, yb, 48), h - 9, h + 1)
        mouths.append(mouth(p, yb, PIPE_R, flush + 16 + 0.34 * (h - H_MIN), 5.4))

    bays = []
    for x, item in zip(xs, ORDER[n]):
        if item == "brush":
            continue
        b = BAYS[item]
        outer = luxe.coords(outline(item, x, wall))
        body += luxe.extrude(outer, 3.0, b["top"])
        body -= luxe.extrude(luxe.coords(outline(item, x)), b["floor"], b["top"] + 1)
        body -= luxe.extrude(luxe.circle(2.0, x, 0), -1, b["floor"] + 1)
        r_out = b["r"] + wall
        if item != "floss":
            mouths.append(mouth(x, 0, r_out, flush + 14 + (b["top"] - 68) * 0.3, 13.0))
        bays.append([item, x, 0, *b["need"], b["floor"], b["top"]] + ([90] if item == "floss" else []))

    for bx in brush_x:
        pk = luxe.pocket_poly(f, bx, 0, 0)
        body -= luxe.extrude(luxe.coords(pk), -1, flush + 1)
        body -= luxe.hull((luxe.coords(pk), flush - 0.8),
                          (luxe.coords(pk.buffer(0.8, join_style=2)), flush + 0.05))
        body -= luxe.cord_slot(f, bx, 0, 0, yb + 30)
    inlay = mouths[0]
    for piece in mouths[1:]:
        inlay += piece
    body -= inlay                        # bed the lips into the pipes
    return {"parts": {"stand": body, "mouths": inlay}, "brushes": [[bx, 0, 0] for bx in brush_x],
            "removal": "front", "bays": bays}
