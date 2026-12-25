// FLUX 07 · STRATA — the panel as a cliff with a fault line.
// Wavy sediment layers (sums of three low-frequency sines, shared phase) as
// terraces: younger layers above stand forward, older layers below recede.
// Two panels; the wall gap between them is the fault: every layer on the
// right panel has dropped THROW mm. The waves continue across the gap.
include <../../../lib/wallart.scad>

PART     = "assembly";        // "p1_base" … "p2_l3" | "assembly"
W        = 230;  H = 150;     // each panel
GAP      = 14;                // fault gap on the wall
CORNER_R = 2;
BASE_T   = 8;                 // slab (>= KH_MIN_T) = oldest layer
STEP     = 3.0;               // terrace height per layer
LAYERS   = [-40, -8, 26];     // mean height of each layer boundary (bottom → top)
AMP      = [1.0, 0.8, 0.62];  // wave amplitude per boundary
THROW    = 18;                // fault drop of the right panel
DX       = 0.8;               // sampling along x
KEYHOLES = [[-65, 28], [65, 28]];
COLOURS  = ["#4A2E24", "#8E4A2F", "#C9824E", "#F0D3A6"];  // oldest → youngest
$fn = 32;

function wave(X) = 7.5 * sin(X * 1.55 + 40) + 4.2 * sin(X * 3.4 + 110) + 1.6 * sin(X * 8.1 + 15);
function px(t) = (t == 0 ? -1 : 1) * (W + GAP) / 2;           // panel centre on the wall
function boundary(t, k, x) = LAYERS[k] + AMP[k] * wave(x + px(t)) - (t == 1 ? THROW : 0);

module outline() offset(r = CORNER_R) offset(delta = -CORNER_R) square([W, H], center = true);
// everything above boundary k on panel t
module above(t, k) intersection() {
    outline();
    polygon(concat([for (x = [-W / 2 - 1 : DX : W / 2 + 1]) [x, boundary(t, k, x)]],
                   [[W / 2 + 1, H], [-W / 2 - 1, H]]));
}
module base(t) with_keyholes(KEYHOLES) linear_extrude(BASE_T) outline();
module layer(t, k) translate([0, 0, BASE_T + k * STEP]) linear_extrude(STEP) above(t, k);

for (t = [0 : 1]) {
    if (PART == str("p", t + 1, "_base")) base(t);
    for (k = [0 : 2]) if (PART == str("p", t + 1, "_l", k + 1)) layer(t, k);
    if (PART == "assembly") translate([px(t), 0]) {
        color(COLOURS[0]) base(t);
        for (k = [0 : 2]) color(COLOURS[k + 1]) layer(t, k);
    }
}
