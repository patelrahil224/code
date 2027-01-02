#!/usr/bin/env python3
"""18 NAUTILUS — chambers of a real nautilus, one per hour.

The popular golden-spiral nautilus is a myth: measured shells grow by about
1.33 per quarter turn, not 1.618. This one uses 1.33, which also makes the
outline fuller, so more of the dial lies under the hands. Septa are bowed and
fall on the hour angles in every whorl. Colour runs pearl → apricot → coral
from the youngest chamber inward. Output: designs/18_nautilus/chambers.scad
with OUTLINE, PEARL, APRICOT, CORAL and FEET.
"""
import math
import sys
from pathlib import Path

import numpy as np
from shapely.geometry import Point, Polygon

sys.path.insert(0, str(Path(__file__).parent))
import gen_common as gc  # noqa: E402

Q = 1.33                                   # growth per quarter turn
R_END, TH_END = 143.0, 300.0               # aperture radius and direction (math degrees: 5 o'clock)
rs = lambda th: R_END * Q ** ((th - TH_END) / 90.0)  # noqa: E731
pt = lambda r, a: (r * math.cos(math.radians(a)), r * math.sin(math.radians(a)))  # noqa: E731

outline = Polygon([pt(rs(t), t) for t in np.linspace(TH_END - 360, TH_END, 361)]).buffer(-2).buffer(2)


def septum(th, n=24):
    """bowed wall from the inner whorl (th - 360) to the outer one, bulging backwards"""
    a, b = rs(th - 360), rs(th)
    return [pt(a + (b - a) * s, th - 13 * math.sin(math.pi * s) * (0.55 + 0.45 * s)) for s in np.linspace(0, 1, n)]


bands = {"PEARL": [], "APRICOT": [], "CORAL": []}
hub = Point(0, 0).buffer(12.5, 64)
for k in range(30):
    hi, lo = TH_END - 30 * k, TH_END - 30 * (k + 1)
    if rs(hi) < 14:
        break
    outer = [pt(rs(t), t) for t in np.linspace(lo, hi, 24)]
    inner = [pt(rs(t - 360), t) for t in np.linspace(hi, lo, 24)]
    ch = Polygon(septum(lo) + outer[1:-1] + septum(hi)[::-1] + inner[1:-1]).buffer(0)
    g = max(0.55, min(1.15, rs(hi) / 90))                 # walls thicken as the shell grows
    ch = ch.difference(hub).intersection(outline.buffer(-1.4)).buffer(-g - 1.2).buffer(1.2, quad_segs=8)
    key = "PEARL" if k < 6 else "APRICOT" if k < 12 else "CORAL"
    bands[key] += [p.simplify(0.03) for p in gc.polys_of(ch) if p.area > 6]
feet = [pt(rs(t) - 11, t) for t in (TH_END - 22, TH_END - 130, TH_END - 255)]
lo, hi = np.array(outline.bounds[:2]), np.array(outline.bounds[2:])
body = f"OUTLINE = [\n{gc.poly_entry(outline)}\n];\n"
body += "".join(f"{k} = [\n" + ",\n".join(gc.poly_entry(p) for p in v) + "\n];\n" for k, v in bands.items())
body += "FEET = [" + ",".join(f"[{gc.fmt(x)},{gc.fmt(y)}]" for x, y in feet) + "];\n"
out = Path(__file__).resolve().parent.parent / "designs/18_nautilus/chambers.scad"
gc.write(out, "tools/gen_nautilus.py", body)
print({k: len(v) for k, v in bands.items()}, "size", (hi - lo).round(1), "->", out)
