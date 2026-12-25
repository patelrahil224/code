// FLUX 05 · HALFTONE — the panel as a printed image seen through a magnifier.
// AM halftone on a 45° screen: each dot is a pin whose diameter AND height
// carry the tone of a simple image — a low sun over its reflection.
include <../../../lib/wallart.scad>

PART     = "assembly";        // "ground" | "dots" | "assembly"
W        = 160;               // portrait panel
H        = 240;
CORNER_R = 3;
BASE_T   = 8;                 // slab (>= KH_MIN_T)
PITCH    = 6.5;               // screen pitch (mm), 45° screen
MARGIN   = 6;                 // dot centres stay this far inside
D_MIN    = 1.0;  D_MAX = 5.7; // dot diameter range (gap at D_MAX: 0.8 mm)
H_MIN    = 1.0;  H_MAX = 6.0; // dot height range
SUN      = [0, 22];  SUN_R = 42;  SOFT = 9;   // sun disc and its soft edge
HORIZON  = -28;
KEYHOLE  = [0, 70];
$fn = 28;

function clamp(v) = max(0, min(1, v));
function smooth(e0, e1, x) = let(t = clamp((x - e0) / (e1 - e0))) t * t * (3 - 2 * t);
function sun(x, y) = 1 - smooth(SUN_R - SOFT, SUN_R + SOFT, norm([x, y] - SUN));
function sky(y) = 0.62 * pow(1 - clamp((y - HORIZON) / (H / 2 - HORIZON)), 1.4) + 0.02;
function water(x, y) = let(d = HORIZON - y,
    col = 1 - smooth(SUN_R * 0.55 * (1 - d / 160), SUN_R * 0.9 * (1 - d / 160) + 6, abs(x)),
    band = 0.5 + 0.5 * cos(d * 32))
    0.03 + 0.9 * col * band * (1 - d / 140);
function tone(x, y) = y >= HORIZON ? max(sun(x, y), sky(y)) : water(x, y);

module outline() offset(r = CORNER_R) offset(delta = -CORNER_R) square([W, H], center = true);
module dots() {
    n = ceil(norm([W, H]) / PITCH);
    for (i = [-n : n], j = [-n : n]) {
        p = [(i - j) * PITCH / sqrt(2), (i + j) * PITCH / sqrt(2)];   // 45° screen
        if (abs(p[0]) <= W / 2 - MARGIN && abs(p[1]) <= H / 2 - MARGIN) {
            t = clamp(tone(p[0], p[1]));
            translate([p[0], p[1], BASE_T])
                cylinder(d = D_MIN + (D_MAX - D_MIN) * t, h = H_MIN + (H_MAX - H_MIN) * t);
        }
    }
}
module ground() with_keyholes([KEYHOLE]) linear_extrude(BASE_T) outline();

if (PART == "ground") ground();
else if (PART == "dots") dots();
else { color("#1F2A44") ground(); color("#F08A24") dots(); }
