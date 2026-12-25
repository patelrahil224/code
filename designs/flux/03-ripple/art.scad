// FLUX 03 · RIPPLE — the panel as two stones dropped into a still pond.
// h = Σ cos(k·rᵢ)·e^(−rᵢ/λ) from two sources, quantised into three nested
// terraces on a deep-ink pebble. Colour by height: one AMS change per step.
// Geometry data: data.scad, written by tools/flux/gen_ripple.py (seeded).
include <../../../lib/wallart.scad>
include <data.scad>

PART     = "assembly";        // "base" | "t1" | "t2" | "t3" | "assembly"
BASE_T   = 8;                 // pebble slab (>= KH_MIN_T)
STEP     = 1.6;               // terrace height
KEYHOLES = [[-60, 30], [60, 30]];
COLOURS  = ["#23405E", "#4C7A9E", "#9DBFD6", "#E9F1F5"];

module shape(list) for (p = list) polygon(p[0], p[1]);
module terrace(i, list) translate([0, 0, BASE_T + (i - 1) * STEP]) linear_extrude(STEP) shape(list);
module base() with_keyholes(KEYHOLES) linear_extrude(BASE_T) shape(OUTLINE);

if (PART == "base") base();
else if (PART == "t1") terrace(1, T1);
else if (PART == "t2") terrace(2, T2);
else if (PART == "t3") terrace(3, T3);
else {
    color(COLOURS[0]) base();
    color(COLOURS[1]) terrace(1, T1);
    color(COLOURS[2]) terrace(2, T2);
    color(COLOURS[3]) terrace(3, T3);
}
