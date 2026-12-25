// FLUX 04 · SUNRISE — the panel as a time-lapse.
// Three square panels, read left to right: the sun climbs past one common
// horizon. Sun disc + bands with golden-ratio radii (26, 42, 68 mm); each band is
// a terrace one STEP higher toward the sun. Below the horizon: a sage field.
include <../../../lib/wallart.scad>

PART     = "assembly";        // "p1_base" … "p3_l3" | "assembly"
TILE     = 168;               // panel size (<= WIDE_PANEL: one keyhole each)
GAP      = 22;                // wall gap between panels (assembly only)
CORNER_R = 3;
BASE_T   = 8;                 // slab (>= KH_MIN_T)
STEP     = 1.8;               // terrace height
MARGIN   = 8;                 // clear border around the picture
HORIZON  = -50;               // y of the horizon on every panel
FIELD_TOP= -60;               // top of the sage field below the horizon
RADII    = [68, 42, 26];      // golden ratio: outer band, inner band, sun disc
SUN_Y    = [-66, -28, 8];     // sun centre per panel: first light, rising, risen
KEYHOLE  = [0, 30];
COLOURS  = ["#EDE3CF", "#6F8B6A", "#B4492B", "#D9931E"];  // cream, sage, terracotta, mustard
$fn = 200;

module outline() offset(r = CORNER_R) offset(delta = -CORNER_R) square(TILE, center = true);
module picture() offset(delta = -MARGIN) outline();
module sky() intersection() { picture(); translate([-TILE, HORIZON]) square([2 * TILE, TILE]); }
// region at height level L (1..3) of panel t (0..2)
module region(t, L) intersection() {
    picture();
    union() {
        intersection() { sky(); translate([0, SUN_Y[t]]) circle(r = RADII[L - 1]); }
        if (L == 1) translate([-TILE, -TILE]) square([2 * TILE, TILE + FIELD_TOP]);
    }
}
module base(t) with_keyholes([KEYHOLE]) linear_extrude(BASE_T) outline();
module level(t, L) translate([0, 0, BASE_T + (L - 1) * STEP]) linear_extrude(STEP) region(t, L);
function px(t) = (t - 1) * (TILE + GAP);

for (t = [0 : 2]) {
    if (PART == str("p", t + 1, "_base")) base(t);
    for (L = [1 : 3]) if (PART == str("p", t + 1, "_l", L)) level(t, L);
    if (PART == "assembly") translate([px(t), 0]) {
        color(COLOURS[0]) base(t);
        for (L = [1 : 3]) color(COLOURS[L]) level(t, L);
    }
}
