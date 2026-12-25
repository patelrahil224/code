// 07 · ROSE WINDOW — "the clock as a window"
// Gothic tracery printed as openwork: twelve equilateral-arch lancets (one
// per hour) split by a central mullion with an oculus in each head, crowned
// by twelve trefoils, inside a stepped moulding. The wall becomes the glass
// (ma: the negative space carries the design).
include <../../lib/clock.scad>

PART   = "assembly";   // tracery | hour | minute | second | foot | foot_key
R      = 120;
FACE_Z = HUB_T;        // hub land at 3.0
TR_H   = 4.6;          // tracery bar height (<= FACE_Z + 2 inside the sweep)
R_IN   = 99;           // tracery field / moulding boundary
HUB_R  = 24;

// pointed (equilateral) lancet opening, local x = radial
module lancet(r0, r1, w) {
    head = r1 - w * 0.866;
    union() {
        translate([r0, -w/2]) square([head - r0, w]);
        intersection() {
            translate([head,  w/2]) circle(r = w, $fn = 72);
            translate([head, -w/2]) circle(r = w, $fn = 72);
            translate([head, -w/2]) square([w, w]);
        }
        translate([r0, 0]) circle(d = w, $fn = 48);
    }
}
module trefoil(a) { for (i = [0:2]) rotate(i * 120) translate([a * 0.62, 0]) circle(r = a * 0.62, $fn = 40); circle(r = a*0.5, $fn = 32); }

LW = 15.5;   // lancet width
module openings2d() {
    for (h = [0:11]) rotate(hour_ang(h)) {
        difference() {
            lancet(36, 80, LW);
            // central mullion + oculus ring in the head = Y-tracery
            translate([34, -0.9]) square([80 - LW*0.866 - 34 + 1, 1.8]);
            translate([80 - LW*0.866 + LW*0.30, 0]) ring2d(LW*0.26, LW*0.26 - 1.5);
        }
        translate([89.5, 0]) rotate(180) trefoil(6.2);
    }
    // small quatrefoil piercings between lancet feet
    for (h = [0:11]) rotate(hour_ang(h) + 15) translate([31.5, 0])
        for (i = [0:3]) rotate(i * 90) translate([1.8, 0]) circle(r = 1.9, $fn = 24);
}

module moulding() {
    // stepped jamb profile, tallest at the outer edge (outside the hand sweep)
    rotate_extrude($fn = 240) polygon([
        [R_IN - 1, 0], [R, 0], [R, 7.5], [R - 3, 9], [R - 7, 9],
        [R - 9, 7.2], [R - 13, 7.2], [R - 15, 5.6], [R_IN + 1.5, 5.6], [R_IN - 1, TR_H]]);
}

module tracery() {
    difference() {
        union() {
            linear_extrude(TR_H) difference() { circle(r = R_IN, $fn = 240); openings2d(); }
            moulding();
            // 60 minute beads on the moulding's inner step
            for (m = [0:59]) rotate(ca(m * 6)) translate([R - 11, 0, 7.2])
                cylinder(r = m % 5 == 0 ? 1.4 : 0.8, h = m % 5 == 0 ? 1.2 : 0.6, $fn = 16);
        }
        // hub land is lowered to FACE_Z so the nut clamps on 3.0 mm
        translate([0, 0, FACE_Z]) cylinder(r = HUB_R - 6, h = 10, $fn = 96);
        translate([0, 0, FACE_Z + 0.6]) linear_extrude(5) ring2d(HUB_R - 2, HUB_R - 4.2);
        movement_cut(FACE_Z, pocket = false);
        feet_sockets(110, 3, 0);
    }
}

module hour_hand()   { hand("needle", "hour",   58, 4.6); }
module minute_hand() { hand("needle", "minute", 90, 3.4); }
module second_hand() { hand("needle", "second", 92, 1.2, t = 0.8); }

if (PART == "tracery")  tracery();
if (PART == "hour")     hour_hand();
if (PART == "minute")   minute_hand();
if (PART == "second")   second_hand();
if (PART == "foot")     foot(false);
if (PART == "foot_key") foot(true);
if (PART == "assembly") {
    color("#ECE6D8") tracery();
    color("#1E1E1E") place_hand(304.75, FACE_Z + HOUR_Z) hour_hand();
    color("#1E1E1E") place_hand(57, FACE_Z + MIN_Z) minute_hand();
    color("#8E1B1B") place_hand(180, FACE_Z + SEC_Z) second_hand();
}
