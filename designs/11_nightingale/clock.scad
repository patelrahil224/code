// 11 · NIGHTINGALE — "the clock as a dataset"
// Florence Nightingale's polar-area "rose" (1858) as an outline: twelve
// equal-angle wedges, one per hour, whose radius grows 7.2 % per hour
// (r = 62·1.072^h). The silhouette spirals like a nautilus and IS the data.
// Wedges also step up 0.18 mm per hour and deepen from dawn peach to night
// plum through four AMS tints.
// The minute hand overruns the small early wedges: time exceeding the chart.
include <../../lib/clock.scad>

PART   = "assembly";   // tint1 | tint2 | tint3 | tint4 | hour | minute | second | foot | foot_key
BASE   = 1.8;
FACE_Z = HUB_T;        // 3.0 at the shaft
GAP    = 0.75;         // half gap between wedges
HUB_R  = 22;
function rad(h) = 62 * pow(1.072, h);
function top(h) = FACE_Z + 2.0 * h / 11;          // <= FACE_Z + 2 everywhere
function tint(h) = floor(h / 3);                  // 0..3

module wedge2d(h) {
    offset(delta = -GAP) difference() {
        sector2d(rad(h), hour_ang(h + 1), hour_ang(h), 24);
        circle(r = HUB_R, $fn = 96);
    }
}
module outline2d() { for (h = [0:11]) sector2d(rad(h), hour_ang(h + 1), hour_ang(h), 24); circle(r = HUB_R + 2); }

module grid_engrave(h) {     // polar-chart gridlines engraved 0.4 mm into each wedge
    translate([0, 0, top(h) - 0.4]) linear_extrude(1)
        intersection() {
            wedge2d(h);
            union() for (rr = [40 : 20 : 140]) ring2d(rr + 0.35, rr - 0.35);
        }
}
module wedge(h) {
    difference() {
        translate([0, 0, BASE]) linear_extrude(top(h) - BASE) wedge2d(h);
        grid_engrave(h);
        movement_cut(FACE_Z, pocket = false);
        feet_sockets(48, 3, 15);      // the pegs are longer than the base is thick
    }
}
module hub() {
    difference() {
        translate([0, 0, BASE]) cylinder(r = HUB_R - GAP, h = FACE_Z - BASE, $fn = 96);
        movement_cut(FACE_Z, pocket = false);
    }
}
module base() {
    difference() {
        linear_extrude(BASE) outline2d();
        movement_cut(FACE_Z, pocket = false);
        feet_sockets(48, 3, 15);      // mid-wedge: under a gap the socket would show through
    }
}
module tint_part(t) {
    for (h = [0:11]) if (tint(h) == t) wedge(h);
    if (t == 0) hub();
    if (t == 3) base();
}

module hour_hand()   { hand("sword",  "hour",   52, 7.0); }
module minute_hand() { hand("sword",  "minute", 96, 5.6); }
module second_hand() { hand("needle", "second", 100, 1.2, t = 0.8); }

TINTS = ["#F3B562", "#EA7A3C", "#C23A38", "#5A1E38"];
if (PART == "tint1")    tint_part(0);
if (PART == "tint2")    tint_part(1);
if (PART == "tint3")    tint_part(2);
if (PART == "tint4")    tint_part(3);
if (PART == "hour")     hour_hand();
if (PART == "minute")   minute_hand();
if (PART == "second")   second_hand();
if (PART == "foot")     foot(false);
if (PART == "foot_key") foot(true);
if (PART == "assembly") {
    for (t = [0:3]) color(TINTS[t]) tint_part(t);
    color("#FBF3E4") place_hand(304.75, FACE_Z + HOUR_Z) hour_hand();
    color("#FBF3E4") place_hand(57, FACE_Z + MIN_Z) minute_hand();
    color("#2A1420") place_hand(180, FACE_Z + SEC_Z) second_hand();
}
