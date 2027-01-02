// 04 · TERRAIN — "the clock as a landscape" (an atoll)
// A bathymetric chart in cut layers (tools/gen_terrain.py): a dark lagoon at
// the shaft, warped depth contours shoaling toward the reef, and a rim of
// cream cliffs whose twelve summits are the hours (12, 3, 6, 9 stand tallest).
// Layers are 0.4 mm under the hands and grow to 1.6 mm outside them. Colour
// follows height, so the whole dial is three filament changes (TRIZ 32).
include <../../lib/clock.scad>
include <terrain.scad>

PART   = "assembly";  // deep | shelf | shoal | reef | hour | minute | second | foot | foot_key
R      = 120;
PLATE  = HUB_T;
FACE_Z = PLATE;
BANDS  = [[0, 1], [2, 3], [4, 12]];   // layer index ranges per colour

function z0(k) = k == 0 ? 0 : TOPS[k - 1];
module layer(k) {
    translate([0, 0, PLATE + z0(k)]) linear_extrude(TOPS[k] - z0(k))
        for (p = LEVELS[k]) polygon(p[0], p[1]);
}
module band(b) { for (k = [BANDS[b][0] : BANDS[b][1]]) layer(k); }

module deep() {
    difference() {
        cylinder(r = R, h = PLATE, $fn = 240);
        movement_cut(FACE_Z, pocket = false);
        feet_sockets(70, 3, 0);
    }
}

module hour_hand()   { hand("sword",    "hour",   58, 7.5); }
module minute_hand() { hand("sword",    "minute", 86, 6); }
module second_hand() { hand("lollipop", "second", 86, 5, t = 0.8); }

if (PART == "deep")     deep();
if (PART == "shelf")    band(0);
if (PART == "shoal")    band(1);
if (PART == "reef")     band(2);
if (PART == "hour")     hour_hand();
if (PART == "minute")   minute_hand();
if (PART == "second")   second_hand();
if (PART == "foot")     foot(false);
if (PART == "foot_key") foot(true);
if (PART == "assembly") {
    color("#0F2C4C") deep();
    color("#1F6A8C") band(0);
    color("#6DB9BC") band(1);
    color("#F3E8D2") band(2);
    color("#EE6C43") place_hand(304.75, FACE_Z + HOUR_Z) hour_hand();
    color("#EE6C43") place_hand(57, FACE_Z + MIN_Z) minute_hand();
    color("#F3E8D2") place_hand(180, FACE_Z + SEC_Z) second_hand();
}
