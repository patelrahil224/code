// FLUX 09 · TWOFACE — the panel as two pictures at once.
// Vertical prisms; every left-facing half carries picture A (a circle), every
// right-facing half picture B (a diamond). Walk past: from the left you see
// the circle, from the right the diamond, head-on both at once.
include <../../../lib/wallart.scad>

PART     = "assembly";        // "field" | "a" | "b" | "assembly"
S        = 216;               // square panel
CORNER_R = 2;
BASE_T   = 8;                 // slab (>= KH_MIN_T)
PITCH    = 4;                 // prism pitch (54 prisms)
PRISM_H  = 3.4;               // prism height (faces 59.5° from horizontal)
CIRCLE_R = 68;                // picture A
DIAMOND  = 84;                // picture B: half-diagonal
MIN_PIECE= 2.5;                 // shortest picture piece along a prism (mm)
KEYHOLES = [[-55, 40], [55, 40]];
COLOURS  = ["#F2EEE6", "#E8664A", "#1F8A8A"];  // field, coral, teal
$fn = 200;

module outline() offset(r = CORNER_R) offset(delta = -CORNER_R) square(S, center = true);
module picA() circle(r = CIRCLE_R);
module picB() rotate(45) square(DIAMOND * sqrt(2), center = true);
// 2D strips under the left / right halves of every prism
module strips(side) intersection() {
    outline();
    for (x = [-S / 2 : PITCH : S / 2 - PITCH / 2]) translate([x + (side > 0 ? PITCH / 2 : 0), -S]) square([PITCH / 2, 2 * S]);
}
// picture quantised per prism half: each half-strip is in the picture over the
// y-range where its centre line crosses the shape (clean steps, no slivers)
function yA(xc) = CIRCLE_R * CIRCLE_R > xc * xc ? sqrt(CIRCLE_R * CIRCLE_R - xc * xc) : 0;
function yB(xc) = max(0, DIAMOND - abs(xc));
module pic(side) for (x = [-S / 2 : PITCH : S / 2 - PITCH / 2]) {
    x0 = x + (side > 0 ? PITCH / 2 : 0);
    h = side < 0 ? yA(x0 + PITCH / 4) : yB(x0 + PITCH / 4);
    if (h > MIN_PIECE / 2) translate([x0, -h]) square([PITCH / 2, 2 * h]);
}
module field2d(side) difference() { strips(side); pic(side); }
// 3D half-prisms (left: rising face toward -x; right: toward +x), full length
module halves(side) translate([0, 0, BASE_T - 0.01])
    for (x = [-S / 2 : PITCH : S / 2 - PITCH / 2]) translate([x, 0, 0])
        rotate([90, 0, 0]) linear_extrude(2 * S, center = true)
            polygon(side < 0 ? [[0, 0], [PITCH / 2, 0], [PITCH / 2, PRISM_H + 0.01]]
                             : [[PITCH / 2, 0], [PITCH, 0], [PITCH / 2, PRISM_H + 0.01]]);
module colour(side) intersection() {
    halves(side);
    translate([0, 0, BASE_T]) linear_extrude(PRISM_H + 0.1) children();
}
module field() with_keyholes(KEYHOLES) union() {
    linear_extrude(BASE_T) outline();
    colour(-1) field2d(-1);
    colour(+1) field2d(+1);
}

if (PART == "field") field();
else if (PART == "a") colour(-1) pic(-1);
else if (PART == "b") colour(+1) pic(+1);
else { color(COLOURS[0]) field(); color(COLOURS[1]) colour(-1) pic(-1); color(COLOURS[2]) colour(+1) pic(+1); }
