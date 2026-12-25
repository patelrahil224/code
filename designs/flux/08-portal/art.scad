// FLUX 08 · PORTAL — the panel as a doorway you could walk through.
// Five nested arches, each the outline scaled by SHRINK^n toward a vanishing
// point V, each cut STEP deeper into an 18 mm slab (relief carved in, not
// built up). Colour by height band: the deeper you look, the darker it gets.
include <../../../lib/wallart.scad>

PART     = "assembly";        // "b0" | "b1" | "b2" | "b3" | "assembly"
W        = 168;               // arch width
H        = 240;               // arch height (rectangle + semicircle)
SLAB_T   = 18;                // full thickness at the frame
STEP     = 2.4;               // depth per arch
N        = 4;                 // number of recessed arches (+ the frame)
SHRINK   = 0.82;              // scale per arch
V        = [0, 10];           // vanishing point
BANDS    = [0, 9.6, 12.0, 14.4, SLAB_T];  // colour bands (z), edges between floors
KEYHOLES = [[-40, 60], [40, 60]];
COLOURS  = ["#4A2233", "#7A2E2E", "#A8432F", "#D2704A"];  // plum → terracotta
$fn = 200;

module arch() {
    r = W / 2;
    translate([-r, -H / 2]) square([W, H - r]);
    translate([0, H / 2 - r]) circle(r = r);
}
module nested(n) translate(V) scale(pow(SHRINK, n)) translate(-V) arch();
// floor of arch n sits at SLAB_T - n*STEP
module carved() with_keyholes(KEYHOLES) difference() {
    linear_extrude(SLAB_T) arch();
    for (n = [1 : N]) translate([0, 0, SLAB_T - n * STEP]) linear_extrude(n * STEP + 1) nested(n);
}
module band(i) intersection() {
    carved();
    translate([-W, -H, BANDS[i]]) cube([2 * W, 2 * H, BANDS[i + 1] - BANDS[i]]);
}

for (i = [0 : 3]) if (PART == str("b", i)) band(i);
if (PART == "assembly") for (i = [0 : 3]) color(COLOURS[i]) band(i);
