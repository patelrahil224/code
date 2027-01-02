// FLUX 04 · SUNRISE — the panel as a time-lapse.
// Three square panels, read left to right: the sun climbs past one common
// horizon and the sky turns with it, from night indigo over rose to morning
// cream. Sun disc + halo bands with golden-ratio radii, each one STEP higher
// toward the sun. Below the horizon the sun breaks into bars on the water.
include <../../../lib/wallart.scad>

PART     = "assembly";        // "p1_base" … "p3_l3" | "assembly"
TILE     = 200;               // panel size (> WIDE_PANEL: two keyholes each)
GAP      = 22;                // wall gap between panels (assembly only)
CORNER_R = 3;
BASE_T   = 8;                 // slab (>= KH_MIN_T)
STEP     = 3.0;               // terrace height
MARGIN   = 8;                 // clear border around the picture
HORIZON  = -34;               // y of the horizon on every panel
RADII    = [81, 50, 31];      // golden ratio: outer band, inner band, sun disc
SUN_Y    = [-40, -6, 26];     // sun centre per panel: first light, rising, risen
BAR      = [[-41, 1.00, 3.6], [-50, 0.80, 4.4], [-60, 0.62, 5.0], [-71, 0.42, 5.4], [-82, 0.22, 5.4]];  // y, width factor, height
GLINT    = [44, 62, 54];      // half width of the widest bar per panel
KEYHOLES = [[-55, 35], [55, 35]];
// sky, outer halo, inner halo, sun — one set per panel
COLOURS  = [["#27284A", "#6E3A5E", "#D8584A", "#F7B347"],
            ["#9C4458", "#DC6A50", "#F29A58", "#FBD57C"],
            ["#F4E2BF", "#F6C677", "#F0924C", "#D84B2C"]];
$fn = 200;

module outline() offset(r = CORNER_R) offset(delta = -CORNER_R) square(TILE, center = true);
module picture() offset(delta = -MARGIN) outline();
module sky() intersection() { picture(); translate([-TILE, HORIZON]) square([2 * TILE, TILE]); }
module halo(t, L) intersection() { sky(); translate([0, SUN_Y[t]]) circle(r = RADII[L - 1]); }
// reflection: outer bars in the halo colour, a brighter core on top
module bars(t, k, trim) for (b = BAR) {
    w = GLINT[t] * b[1] * k;
    if (w > 6) translate([0, b[0]]) offset(r = (b[2] - trim) / 2 - 0.01, $fn = 32) square([2 * w - b[2], 0.02], center = true);
}
module base(t) with_keyholes(KEYHOLES) linear_extrude(BASE_T) outline();
module level(t, L) {
    translate([0, 0, BASE_T + (L - 1) * STEP]) linear_extrude(STEP) halo(t, L);
    if (L == 2) translate([0, 0, BASE_T]) linear_extrude(1.6) bars(t, 1, 0);
    if (L == 3) translate([0, 0, BASE_T + 1.6]) linear_extrude(1.2) bars(t, 0.62, 1.6);
}
function px(t) = (t - 1) * (TILE + GAP);

for (t = [0 : 2]) {
    if (PART == str("p", t + 1, "_base")) base(t);
    for (L = [1 : 3]) if (PART == str("p", t + 1, "_l", L)) level(t, L);
    if (PART == "assembly") translate([px(t), 0]) {
        color(COLOURS[t][0]) base(t);
        for (L = [1 : 3]) color(COLOURS[t][L]) level(t, L);
    }
}
