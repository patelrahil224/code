// 01 · PHYLLO — "the clock as a seed head"
// Vogel's model of the sunflower: floret n at angle n·137.508°, radius c·√n
// (tools/gen_phyllo.py). Every floret is a faceted cell that leans toward the
// rim, so raking light picks out the 34 / 55 / 89 spirals. The head is a bowl:
// low under the hands, swelling at the rim. Colour ripens with the radius,
// dark seed → rust → saffron; twelve ivory florets are the hours.
include <../../lib/clock.scad>
include <florets.scad>

PART    = "assembly";  // dial | rust | saffron | hours | hour | minute | second | foot | foot_key
R       = 118;         // outer radius of the head
PLATE   = HUB_T;       // 3 mm plate == clamp thickness, no pocket needed
FACE_Z  = PLATE;
MIN_LEN = 92;          // minute hand length

// one floret: a skirt, then facets up to a crown that is pushed outward
module floret(f) {
    translate([0, 0, PLATE - 0.01]) hull() {
        linear_extrude(0.35) polygon(f[0]);
        translate([0, 0, f[2] - 0.01]) linear_extrude(0.02) polygon(f[1]);
    }
}
module field(list) { for (f = list) floret(f); }

module dial() {
    difference() {
        union() { cylinder(r = R, h = PLATE, $fn = 180); field(SEED); }
        movement_cut(FACE_Z, pocket = false);
        feet_sockets(80, 3, 0);
    }
}
module colour(list) { intersection() { field(list); translate([0, 0, PLATE]) cylinder(r = R + 1, h = 30); } }

module hour_hand()   { hand("dauphine", "hour",   62, 9); }
module minute_hand() { hand("dauphine", "minute", MIN_LEN, 7); }
module second_hand() { hand("lollipop", "second", 90, 5, t = 0.8); }

if (PART == "dial")     dial();
if (PART == "rust")     colour(RUST);
if (PART == "saffron")  colour(GOLD);
if (PART == "hours")    colour(HOURS);
if (PART == "hour")     hour_hand();
if (PART == "minute")   minute_hand();
if (PART == "second")   second_hand();
if (PART == "foot")     foot(false);
if (PART == "foot_key") foot(true);
if (PART == "assembly") {
    color("#2A1C17") dial();
    color("#A8431F") colour(RUST);
    color("#E9A12B") colour(GOLD);
    color("#F6EEDC") colour(HOURS);
    color("#F6EEDC") place_hand(304.75, FACE_Z + HOUR_Z) hour_hand();
    color("#F6EEDC") place_hand(57, FACE_Z + MIN_Z) minute_hand();
    color("#E9A12B") place_hand(180, FACE_Z + SEC_Z) second_hand();
}
