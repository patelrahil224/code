// 12 · ENSŌ — "the clock as a single breath"
// One brush circle on a sheet of deckle-edged paper. The stroke is simulated
// bristle by bristle (tools/gen_enso.py): it lands heavy just right of twelve,
// streaks as the ink runs out, and lifts off before it closes. That gap IS
// twelve o'clock; there is no other marker. Bristle ridges stand 0.5 mm on the
// ink, so the stroke shines like wet lacquer from the side. A vermilion seal
// (hanko) sits below, where the artist would sign.
include <../../lib/clock.scad>
include <stroke.scad>

PART   = "assembly";   // paper | ink | seal | hour | minute | second | foot | foot_key
FACE_Z = HUB_T;
INK_H  = 1.1;          // silhouette relief
RIDGE_H= 0.5;          // bristle marks on top (1.6 in total, under the +2 rule)
SEAL_C = polar(105.5, hour_ang(4.55));
SEAL_A = -6;

module shape(list) { for (p = list) polygon(p[0], p[1]); }
module paper() {
    difference() {
        union() {
            linear_extrude(FACE_Z - 0.6) shape(PAPER);
            linear_extrude(FACE_Z) offset(delta = -0.8) shape(PAPER);    // soft sheet edge
        }
        movement_cut(FACE_Z, pocket = false);
        feet_sockets(78, 3, 0);
    }
}
module ink() {
    translate([0, 0, FACE_Z]) difference() {
        union() {
            linear_extrude(INK_H) shape(INK);
            linear_extrude(INK_H + RIDGE_H) shape(RIDGE);
        }
        translate([0, 0, -1]) linear_extrude(9) seal2d(15.7);
    }
}
module seal2d(s) { translate(SEAL_C) rotate(SEAL_A) offset(r = 1.2, $fn = 24) square(s - 2.4, center = true); }
module seal() {
    translate([0, 0, FACE_Z]) difference() {
        linear_extrude(1.8) seal2d(14.5);
        // carved: a border and a stylised "time" glyph made of strokes
        translate([0, 0, 1.0]) linear_extrude(2) translate(SEAL_C) rotate(SEAL_A) {
            difference() { square(11.6, center = true); square(10.0, center = true); }
            translate([-3.0, 0]) square([1.1, 7.4], center = true);
            translate([1.5, 0]) square([1.1, 7.4], center = true);
            translate([1.5, 2.4]) square([5.0, 1.0], center = true);
            translate([1.5, -1.2]) square([5.0, 1.0], center = true);
            translate([-3.0, 0]) square([3.2, 0.9], center = true);
        }
    }
}

module hour_hand()   { hand("sword", "hour",   46, 6.5); }
module minute_hand() { hand("sword", "minute", 74, 5.2); }
module second_hand() { hand("needle","second", 78, 1.8, t = 0.8); }

if (PART == "paper")    paper();
if (PART == "ink")      ink();
if (PART == "seal")     seal();
if (PART == "hour")     hour_hand();
if (PART == "minute")   minute_hand();
if (PART == "second")   second_hand();
if (PART == "foot")     foot(false);
if (PART == "foot_key") foot(true);
if (PART == "assembly") {
    color("#F3ECDD") paper();
    color("#16130F") ink();
    color("#CF3520") seal();
    color("#16130F") place_hand(304.75, FACE_Z + HOUR_Z) hour_hand();
    color("#16130F") place_hand(57, FACE_Z + MIN_Z) minute_hand();
    color("#CF3520") place_hand(180, FACE_Z + SEC_Z) second_hand();
}
