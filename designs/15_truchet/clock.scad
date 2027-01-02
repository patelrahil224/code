// 15 · TRUCHET — "the clock as a labyrinth"
// Smith's quarter-arc Truchet tiles (tools/gen_truchet.py): each tile is one
// of two orientations from a seeded draw, yet the arcs always join. They split
// the dial into two colours that never touch, terracotta islands in an
// ink-blue sea, with a cream shoreline you can follow with a finger. Twelve
// calm discs hold the hours; the hub is a quiet, tile-free centre.
// Change SEED in the generator and every clock is unique.
include <../../lib/clock.scad>
include <maze.scad>

PART   = "assembly";   // plate | island | paths | hour | minute | second | foot | foot_key
R      = 118;
PLATE  = HUB_T;
FACE_Z = PLATE;
ISL_H  = 0.9;          // island relief
PATH_H = 1.7;          // shoreline relief (<= +2 mm)
HOUR_P = [for (h = [0:11]) polar(103, hour_ang(h))];

module plate() {
    difference() {
        cylinder(r = R, h = PLATE, $fn = 240);
        movement_cut(FACE_Z, pocket = false);
        feet_sockets(72, 3, 0);
    }
}
module island() { translate([0, 0, PLATE]) linear_extrude(ISL_H) for (p = ISLAND) polygon(p[0], p[1]); }
module paths() {
    translate([0, 0, PLATE]) {
        linear_extrude(PATH_H) {
            for (p = PATH) polygon(p[0], p[1]);
            ring2d(R, R - 2.6);                                    // rim
            ring2d(20.4, 18.8);                                    // quiet-centre boundary
        }
        for (h = [0:11]) translate(HOUR_P[h]) {                    // hours: domed buttons
            d = h % 3 == 0 ? 10.5 : 8;
            cylinder(d = d, h = 2.6, $fn = 64);
            translate([0, 0, 2.59]) cylinder(d1 = d, d2 = d - 3, h = 0.8, $fn = 64);
        }
    }
}

module hour_hand()   { hand("baton",  "hour",   56, 7.0); }
module minute_hand() { hand("baton",  "minute", 90, 4.8); }
module second_hand() { hand("needle", "second", 92, 1.8, t = 0.8); }

if (PART == "plate")    plate();
if (PART == "island")   island();
if (PART == "paths")    paths();
if (PART == "hour")     hour_hand();
if (PART == "minute")   minute_hand();
if (PART == "second")   second_hand();
if (PART == "foot")     foot(false);
if (PART == "foot_key") foot(true);
if (PART == "assembly") {
    color("#1D2B44") plate();
    color("#C95B3B") island();
    color("#F5EBD8") paths();
    color("#F5EBD8") place_hand(304.75, FACE_Z + HOUR_Z) hour_hand();
    color("#F5EBD8") place_hand(57, FACE_Z + MIN_Z) minute_hand();
    color("#F2B544") place_hand(180, FACE_Z + SEC_Z) second_hand();
}
