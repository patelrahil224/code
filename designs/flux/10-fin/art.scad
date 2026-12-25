// FLUX 10 · FIN — the panel as a parametric façade.
// Parallel fins on a fixed pitch; each fin's height samples a smooth field
// (two soft dunes). The form exists only as the envelope of the fins and
// appears under raking light.
include <../../../lib/wallart.scad>

PART     = "assembly";        // "ground" | "fins" | "assembly"
W        = 240;  H = 150;     // landscape panel
CORNER_R = 2;
BASE_T   = 8;                 // slab (>= KH_MIN_T)
PITCH    = 4.5;               // fin pitch
FIN_T    = 1.25;              // fin thickness (>= MIN_WALL)
MARGIN   = 7;                 // fins stop this far from the edge
H_MIN    = 2.5;  H_MAX = 16;  // fin height range (BASE_T + H_MAX <= MAX_DEPTH)
DY       = 0.5;               // profile sampling along a fin
// dunes: [cx, cy, sx, sy, weight]
DUNES    = [[-48, -12, 62, 40, 1.0], [70, 22, 40, 30, 0.8], [10, 48, 70, 16, 0.35]];
KEYHOLES = [[-70, 25], [70, 25]];

function g(x, y, d) = d[4] * exp(-(pow((x - d[0]) / d[2], 2) + pow((y - d[1]) / d[3], 2)));
function field(x, y) = min(1, g(x, y, DUNES[0]) + g(x, y, DUNES[1]) + g(x, y, DUNES[2]));
function fh(x, y) = H_MIN + (H_MAX - H_MIN) * field(x, y);

module outline() offset(r = CORNER_R) offset(delta = -CORNER_R) square([W, H], center = true);
module fin(x) {
    y0 = -H / 2 + MARGIN; y1 = H / 2 - MARGIN;
    translate([x + FIN_T / 2, 0, BASE_T]) rotate([0, -90, 0]) linear_extrude(FIN_T)
        polygon(concat([[0, y1], [0, y0]], [for (y = [y0 : DY : y1 + 0.001]) [fh(x, y), y]]));
}
module fins() {
    n = floor((W - 2 * MARGIN) / PITCH);
    for (i = [0 : n]) fin(-n * PITCH / 2 + i * PITCH);
}
module ground() with_keyholes(KEYHOLES) linear_extrude(BASE_T) outline();

if (PART == "ground") ground();
else if (PART == "fins") fins();
else { color("#2C2B2A") ground(); color("#EEE9DF") fins(); }
