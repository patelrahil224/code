// 18 · NAUTILUS — "the clock as growth by proportion"
// The shell as a mosaic of chambers (tools/gen_nautilus.py), with its pole on
// the shaft. It grows 1.33 per quarter turn, as measured shells do (the
// golden-spiral nautilus is a myth). Bowed septa fall exactly on the hour
// angles, so the hours repeat inward at every scale. Each chamber is a pillow
// of three steps, glowing from pearl to coral the older it is, set in a dark
// shell. The asymmetric outline means the minute hand sometimes sweeps over
// shell, sometimes over the wall.
include <../../lib/clock.scad>
include <chambers.scad>

PART   = "assembly";   // shell | pearl | apricot | coral | hour | minute | second | foot | foot_key
FACE_Z = HUB_T;        // shell thickness

module shape(list) { for (p = list) polygon(p[0], p[1]); }
module shell() {
    difference() {
        union() {
            linear_extrude(FACE_Z) shape(OUTLINE);
            translate([0, 0, FACE_Z - 0.01]) {             // lip of the shell, rounded
                linear_extrude(0.9) difference() { shape(OUTLINE); offset(delta = -1.9) shape(OUTLINE); }
                linear_extrude(1.5) difference() { offset(delta = -0.45) shape(OUTLINE); offset(delta = -1.45) shape(OUTLINE); }
            }
        }
        for (b = [PEARL, APRICOT, CORAL]) chambers(b);
        movement_cut(FACE_Z, pocket = false);
        for (p = FEET) translate([p[0], p[1], -0.01]) cylinder(d = FOOT_SOCKET_D, h = 2.4, $fn = 32);
    }
}
// pillowed chamber: three steps of 0.6 mm
module chambers(list) {
    translate([0, 0, FACE_Z]) {
        linear_extrude(0.7) shape(list);
        linear_extrude(1.25) offset(r = -1.3, $fn = 24) shape(list);
        linear_extrude(1.8) offset(r = -3.0, $fn = 24) shape(list);
    }
}

module hour_hand()   { hand("sword",  "hour",   54, 7.0); }
module minute_hand() { hand("sword",  "minute", 90, 5.6); }
module second_hand() { hand("needle", "second", 92, 1.8, t = 0.8); }

if (PART == "shell")    shell();
if (PART == "pearl")    chambers(PEARL);
if (PART == "apricot")  chambers(APRICOT);
if (PART == "coral")    chambers(CORAL);
if (PART == "hour")     hour_hand();
if (PART == "minute")   minute_hand();
if (PART == "second")   second_hand();
if (PART == "foot")     foot(false);
if (PART == "foot_key") foot(true);
if (PART == "assembly") {
    color("#33201D") shell();
    color("#F5E7D0") chambers(PEARL);
    color("#EFA566") chambers(APRICOT);
    color("#CC4F38") chambers(CORAL);
    color("#33201D") place_hand(304.75, FACE_Z + HOUR_Z) hour_hand();
    color("#33201D") place_hand(57, FACE_Z + MIN_Z) minute_hand();
    color("#EFA566") place_hand(180, FACE_Z + SEC_Z) second_hand();
}
