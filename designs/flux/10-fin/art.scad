// FLUX 10 · FIN — the panel as a parametric façade.
// One field (two soft dunes) drives every fin twice: it bends the fin in plan
// (x = x0 − A·∂F/∂x, lines spread over a dune like a lens, so the form reads
// head-on) and sets its height (raking light reads it at an angle).
// Geometry data: data.scad, written by tools/flux/gen_fin.py.
include <../../../lib/wallart.scad>
include <data.scad>

PART     = "assembly";        // "ground" | "fins" | "assembly"
W        = 240;  H = 150;     // landscape panel (fin layout: tools/flux/gen_fin.py)
CORNER_R = 2;
BASE_T   = 8;                 // slab (>= KH_MIN_T); must match gen_fin.py
KEYHOLES = [[-70, 25], [70, 25]];
COLOURS  = ["#24423A", "#E8DCC4"];   // forest, sand

module outline() offset(r = CORNER_R) offset(delta = -CORNER_R) square([W, H], center = true);
module ground() with_keyholes(KEYHOLES) linear_extrude(BASE_T) outline();
module fins() for (f = FINS) polyhedron(f[0], f[1]);

if (PART == "ground") ground();
else if (PART == "fins") fins();
else { color(COLOURS[0]) ground(); color(COLOURS[1]) fins(); }
