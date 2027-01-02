// 16 · DISSONANCE — "the clock as two rhythms"
// A Penrose P3 rhomb tiling (tools/gen_penrose.py) — the tenfold
// quasi-order found in the girih of the Darb-i Imam shrine (Isfahan, 1453) —
// set in gold grout, ringed by the twelvefold order of time. The two
// symmetries only agree on the vertical axis, so only 12 and 6 receive long
// indices that reach into the tiling. The tension is the subject.
include <../../lib/clock.scad>
include <penrose.scad>

PART   = "assembly";   // gold | lapis | turquoise | hour | minute | second | foot | foot_key
R      = 118;
BASE   = 1.8;
FACE_Z = HUB_T;
THICK_T = FACE_Z - BASE;        // thick rhombs reach the datum (3.0)
THIN_T  = THICK_T - 0.5;        // thin rhombs sit 0.5 lower
RING_IN = 100;

module gold() {
    difference() {
        union() {
            cylinder(r = R, h = BASE, $fn = 240);
            cylinder(r = 9.0, h = FACE_Z, $fn = 64);                 // hub boss
            // index ring: stepped, outside the sweep
            rotate_extrude($fn = 240) polygon([[RING_IN, 0], [R, 0], [R, 5.2], [R - 2, 6.2], [RING_IN + 2.5, 6.2], [RING_IN, 4.2]]);
            // 12 hour teeth on the ring; 12 and 6 run long into the tiling
            for (h = [0:11]) rotate(hour_ang(h)) {
                long = (h % 6 == 0);
                translate([long ? 86 : RING_IN + 3, -1.6, 0])
                    cube([long ? R - 4 - 86 : 11, 3.2, long ? 4.8 : 7.6]);
            }
        }
        // minute beads engraved on the ring top
        for (m = [0:59]) if (m % 5) rotate(ca(m * 6)) translate([RING_IN + 9, 0, 5.4]) cylinder(r = 0.8, h = 2, $fn = 12);
        movement_cut(FACE_Z, pocket = false);
        feet_sockets(109, 3, 0);      // under the solid ring: below the tiles they would open into the grout
    }
}
module tiles(list, t) {
    difference() {
        translate([0, 0, BASE]) for (p = list) {          // pillowed like glazed tile
            linear_extrude(t - 0.35) polygon(p[0], p[1]);
            linear_extrude(t) offset(delta = -0.45) polygon(p[0], p[1]);
        }
        // clear the long index teeth at 12 and 6
        for (h = [0, 6]) rotate(hour_ang(h)) translate([85.4, -2.2, 0]) cube([20, 4.4, 10]);
    }
}

module hour_hand()   { hand("sword",  "hour",   58, 7.5); }
module minute_hand() { hand("sword",  "minute", 88, 6); }
module second_hand() { hand("needle", "second", 92, 1.2, t = 0.8); }

if (PART == "gold")      gold();
if (PART == "lapis")     tiles(THICK, THICK_T);
if (PART == "turquoise") tiles(THIN, THIN_T);
if (PART == "hour")      hour_hand();
if (PART == "minute")    minute_hand();
if (PART == "second")    second_hand();
if (PART == "foot")      foot(false);
if (PART == "foot_key")  foot(true);
if (PART == "assembly") {
    color("#D9A441") gold();
    color("#1D3C8C") tiles(THICK, THICK_T);
    color("#2BA3A0") tiles(THIN, THIN_T);
    color("#FBF3E0") place_hand(304.75, FACE_Z + HOUR_Z) hour_hand();
    color("#FBF3E0") place_hand(57, FACE_Z + MIN_Z) minute_hand();
    color("#D9A441") place_hand(180, FACE_Z + SEC_Z) second_hand();
}
