// 13 · GNOMON — "the clock as light and shadow"
// Sixty radial fins, shaped like sails, stand on a warm-white disc. Their
// height follows a sharpened cosine so the twelve hour fins tower (22 mm)
// and the minute fins fall away. Any raking light in the room — a window,
// a lamp — draws moving shadows across the dial and the wall: the clock
// borrows the sun's dynamics (TRIZ 15 Dynamics; brise-soleil, sundial).
include <../../lib/clock.scad>

PART   = "assembly";   // disc | hour | minute | second | foot | foot_key
R      = 120;
PLATE  = HUB_T;
FACE_Z = PLATE;
FIN_T  = 1.6;
R_IN   = 88;           // fins start outside the hand sweep
function fh(i) = 3 + 19 * pow(0.5 + 0.5 * cos(360 * i / 5), 4);

module fin(h) {
    // side profile in the (radius, z) plane: a sail rising toward the rim
    rotate([90, 0, 0]) linear_extrude(FIN_T, center = true)
        polygon([[R_IN, 0], [R - 1, 0], [R - 1, h], [R - 4, h], [R_IN + 4, 1.6], [R_IN, 1.6]]);
}

module disc() {
    difference() {
        union() {
            cylinder(r = R, h = PLATE, $fn = 240);
            for (i = [0:59]) rotate(ca(i * 6)) translate([0, 0, PLATE - 0.01]) fin(fh(i));
            // a fine meridian ring where the fins rise
            translate([0, 0, PLATE - 0.01]) linear_extrude(0.6) ring2d(R_IN - 2, R_IN - 3);
        }
        movement_cut(FACE_Z, pocket = false);
        feet_sockets(70, 3, 0);
    }
}

module hour_hand()   { hand("baton",  "hour",   56, 5.5); }
module minute_hand() { hand("baton",  "minute", 82, 3.6); }
module second_hand() { hand("needle", "second", 84, 1.2, t = 0.8); }

if (PART == "disc")     disc();
if (PART == "hour")     hour_hand();
if (PART == "minute")   minute_hand();
if (PART == "second")   second_hand();
if (PART == "foot")     foot(false);
if (PART == "foot_key") foot(true);
if (PART == "assembly") {
    color("#F1ECE2") disc();
    color("#B08D57") place_hand(304.75, FACE_Z + HOUR_Z) hour_hand();
    color("#B08D57") place_hand(57, FACE_Z + MIN_Z) minute_hand();
    color("#B08D57") place_hand(180, FACE_Z + SEC_Z) second_hand();
}
