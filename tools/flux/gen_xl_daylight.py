#!/usr/bin/env python3
"""15 DAYLIGHT — the panel as a year of daylight (52° N).

365 bars, one per day, each as long as that day's daylight (sunrise→sunset),
centred on a noon line. Colour follows the light as well: night blue warms
through sand to midsummer orange, blended bar by bar (error diffusion), so three
filaments read as one continuous year. Seams hide in the gaps: bars sit on a 2.5 mm pitch with
the gap centres on every 250 mm tile edge, and the horizontal seam is the noon groove.
"""
import math
import numpy as np
from shapely.geometry import box
from shapely.ops import unary_union

import xl

# ---- parameters ------------------------------------------------------------
W, H, CORNER = 1000, 420, 4
LAT = 52.0                    # latitude (deg N)
PITCH, BAR_W = 2.5, 1.75      # bar pitch / width -> gap 0.75 mm
MM_PER_HOUR = 22.0            # bar length scale (16.7 h -> 367 mm)
NOON_GAP = 0.0                # no groove: a dark noon line read as a joint in the blind test (round 2)
BAR_H = 3.0                   # bar height
MONTH_EXT = 6.0               # first day of each month reaches this much further (calendar notch)
BASE_T = 9.0
MONTH_START = [0, 31, 59, 90, 120, 151, 181, 212, 243, 273, 304, 334]
COLOURS = [("#1A1E2E", "PLA Matte Midnight", "matte"),
           ("#3A6EA8", "PLA Matte Marine Blue", "matte"),
           ("#F4DDB0", "PLA Matte Latte / Sand", "matte"),
           ("#F07A2A", "PLA Matte Mandarin Orange", "matte")]


def day_length(d):
    decl = math.radians(23.44) * math.sin(2 * math.pi * (284 + d + 1) / 365)
    x = -math.tan(math.radians(LAT)) * math.tan(decl)
    return 2 * math.degrees(math.acos(max(-1, min(1, x)))) / 15


def main():
    outline = box(-W / 2, -H / 2, W / 2, H / 2).buffer(-CORNER, join_style=2).buffer(CORNER)
    meta = {"id": "15", "name": "DAYLIGHT", "frame": "The panel as a year of daylight",
            "read": "a glowing band of light that swells and fades, a chart of the year", "generator": "tools/flux/gen_xl_daylight.py",
            "wall": "#D5C7B3", "studio": {"furniture": "oak"},
            "print": {"orientation": "face up, one tile per plate (same 4 AMS slots for all)", "layer_height": 0.2,
                      "walls": 3, "top_bottom": "4 / 4", "infill": "12% gyroid", "supports": "none",
                      "colour_changes": "colour by area at the same height: ≤ 3 changes per layer over the 15 bar layers"}}
    g = xl.XL("15-daylight", meta, outline, COLOURS, grid=([-500, -250, 0, 250, 500], [-210, 0, 210]))
    hours = np.array([day_length(d) for d in range(365)])
    tone = 2 * (hours - hours.min()) / (hours.max() - hours.min())      # 0 winter … 2 summer
    season, err = [], 0.0
    for v in tone:                                     # 1-D error diffusion
        q = int(np.clip(round(v + err), 0, 2))
        err += v - q
        season.append(1 + q)
    bars = {1: [], 2: [], 3: []}
    for d in range(365):
        x = (d - 182) * PITCH + PITCH / 2
        half = day_length(d) * MM_PER_HOUR / 2 + (MONTH_EXT if d in MONTH_START else 0)
        c = season[d]
        for y0, y1 in ((-half, -NOON_GAP / 2), (NOON_GAP / 2, half)):
            r = box(x - BAR_W / 2, y0, x + BAR_W / 2, y1)
            bars[c].append(r)
    for c in (1, 2, 3):
        g.add_layer(c, BASE_T, BASE_T + BAR_H, unary_union(bars[c]), min_feat=0.8)
    g.open_min = 0.8
    g.write(detail=[0, 0, 200])


if __name__ == "__main__":
    main()
