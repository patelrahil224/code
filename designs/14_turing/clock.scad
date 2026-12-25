// 14 · TURING — "the clock as a living pattern"
// A Gray–Scott reaction–diffusion pattern (tools/gen_turing.py) grown from
// twelve seeds at the hour positions and a ring around the hub. Feed and
// kill rates drift with radius, so the pattern morphs from labyrinthine
// coral at the centre to separated spots at the rim — morphogenesis across
// one dial. Coral relief on a deep-sea plate.
include <../../lib/clock.scad>
include <pattern.scad>

PART   = "assembly";   // sea | coral | hour | minute | second | foot | foot_key
R      = 118;
PLATE  = HUB_T;
FACE_Z = PLATE;
RELIEF = 1.6;          // <= +2 mm: the pattern runs under the hands

module sea() {
    difference() {
        union() {
            cylinder(r = R, h = PLATE, $fn = 240);
            translate([0, 0, PLATE - 0.01]) linear_extrude(1.0) ring2d(R, R - 2.2);
        }
        movement_cut(FACE_Z, pocket = false);
        feet_sockets(72, 3, 0);
    }
}
module coral() {
    difference() {
        translate([0, 0, PLATE - 0.01]) linear_extrude(RELIEF) for (p = PATTERN) polygon(p[0], p[1]);
        movement_cut(FACE_Z, pocket = false);
    }
}

module hour_hand()   { hand("leaf",   "hour",   58, 6.5); }
module minute_hand() { hand("leaf",   "minute", 90, 5.0); }
module second_hand() { hand("needle", "second", 92, 1.2, t = 0.8); }

if (PART == "sea")      sea();
if (PART == "coral")    coral();
if (PART == "hour")     hour_hand();
if (PART == "minute")   minute_hand();
if (PART == "second")   second_hand();
if (PART == "foot")     foot(false);
if (PART == "foot_key") foot(true);
if (PART == "assembly") {
    color("#13294B") sea();
    color("#F28C7C") coral();
    color("#F6F1E7") place_hand(304.75, FACE_Z + HOUR_Z) hour_hand();
    color("#F6F1E7") place_hand(57, FACE_Z + MIN_Z) minute_hand();
    color("#F2C14E") place_hand(180, FACE_Z + SEC_Z) second_hand();
}
