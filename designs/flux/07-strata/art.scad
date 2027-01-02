// FLUX 07 · STRATA — the panel as a cliff with a fault line.
// Seven wavy sediment beds as terraces: younger beds above stand forward, older
// beds below recede. Thick beds alternate with thin marker bands, and every bed
// has its own ripple on top of the shared fold, as in a real canyon wall.
// Two panels; the wall gap between them is the fault: every layer on the
// right panel has dropped THROW mm. The waves continue across the gap.
include <../../../lib/wallart.scad>

PART     = "assembly";        // "p1_base" … "p2_l7" | "assembly"
W        = 230;  H = 150;     // each panel
GAP      = 14;                // fault gap on the wall
CORNER_R = 2;
BASE_T   = 8;                 // slab (>= KH_MIN_T) = oldest layer
STEP     = 1.8;               // terrace height per layer
N        = 7;                 // beds above the slab
LAYERS   = [-44, -27, -21, -3, 14, 20, 40];            // mean height of each bed boundary (bottom → top)
AMP      = [1.10, 1.02, 0.98, 0.88, 0.76, 0.72, 0.60];  // fold amplitude per boundary
SOIL     = [0, 1, 3, 2, 1, 3, 2, 3];                   // colour index per level, oldest first
THROW    = 18;                // fault drop of the right panel
DX       = 0.8;               // sampling along x
KEYHOLES = [[-65, 28], [65, 28]];
COLOURS  = ["#3E1F1E", "#9A3B2A", "#DB7F45", "#F6DDB0"];  // umber, oxide, clay, sand
$fn = 32;

function wave(X) = 8.5 * sin(X * 1.35 + 40) + 4.6 * sin(X * 2.9 + 110) + 1.3 * sin(X * 6.1 + 15);
function ripple(k, X) = 1.5 * sin(X * 5.3 + k * 97) + 0.7 * sin(X * 11.7 + k * 41);   // each bed its own
function px(t) = (t == 0 ? -1 : 1) * (W + GAP) / 2;           // panel centre on the wall
function boundary(t, k, x) = LAYERS[k] + AMP[k] * wave(x + px(t)) + ripple(k, x + px(t)) - (t == 1 ? THROW : 0);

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
    for (k = [0 : N - 1]) if (PART == str("p", t + 1, "_l", k + 1)) layer(t, k);
    if (PART == "assembly") translate([px(t), 0]) {
        color(COLOURS[0]) base(t);
        for (k = [0 : N - 1]) color(COLOURS[SOIL[k + 1]]) layer(t, k);
    }
}
