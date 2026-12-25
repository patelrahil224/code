// FLUX 06 · WEAVE — the panel as a piece of cloth.
// Triaxial (kagome) weave: three strand families at 0°, 120°, 240°, over/under
// cyclic (A over B, B over C, C over A), so every strand alternates. The top of
// each strand follows a cosine between LOW (under) and HIGH (over).
// Geometry data: data.scad, written by tools/flux/gen_weave.py.
include <../../../lib/wallart.scad>
include <data.scad>

PART     = "assembly";        // "ground" | "a" | "b" | "c" | "assembly"
BASE_T   = 8;                 // hexagon slab (>= KH_MIN_T); must match gen_weave.py
KEYHOLES = [[-55, 40], [55, 40]];
COLOURS  = ["#2E2B29", "#E6DCC8", "#9E4426", "#C48A2C"];  // charcoal, linen, rust, ochre

module shape(list) for (p = list) polygon(p[0], p[1]);
module ground() with_keyholes(KEYHOLES) linear_extrude(BASE_T) shape(HEX);
// visible footprint of one colour × that family's height-profiled strands
module family(foot, strands) intersection() {
    translate([0, 0, BASE_T]) linear_extrude(20) shape(foot);
    union() for (s = strands) polyhedron(s[0], s[1]);
}

if (PART == "ground") ground();
else if (PART == "a") family(FOOT_A, STRAND_A);
else if (PART == "b") family(FOOT_B, STRAND_B);
else if (PART == "c") family(FOOT_C, STRAND_C);
else {
    color(COLOURS[0]) ground();
    color(COLOURS[1]) family(FOOT_A, STRAND_A);
    color(COLOURS[2]) family(FOOT_B, STRAND_B);
    color(COLOURS[3]) family(FOOT_C, STRAND_C);
}
