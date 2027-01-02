// 07 · ROSE WINDOW — "the clock as a window"
// Gothic tracery with real glass: translucent panes sit in rebates behind the
// stone, so the window glows on a bright wall. Reading outward: twelve amber
// petals, twelve two-light cobalt lancets (one per hour) with a ruby oculus
// in each head, ruby roundels in the spandrels, and a ring of trefoils under
// a stepped moulding.
include <../../lib/clock.scad>

PART   = "assembly";   // tracery | cobalt | ruby | amber | hour | minute | second | foot | foot_key
R      = 120;
FACE_Z = HUB_T;        // hub land at 3.0
TR_H   = 4.6;          // tracery bar height (<= FACE_Z + 2 inside the sweep)
R_IN   = 99;           // tracery field / moulding boundary
PANE_T = 1.0;          // glass thickness, printed first, flat on the plate
REBATE = 0.5;          // glass tucks this far behind the stone
LW     = 17.6;         // lancet width
L0     = 42;  L1 = 85; // lancet foot and point

// pointed (equilateral) lancet opening, local x = radial
module lancet(r0, r1, w) {
    head = r1 - w * 0.866;
    translate([r0, -w/2]) square([head - r0, w]);
    intersection() {
        translate([head,  w/2]) circle(r = w, $fn = 72);
        translate([head, -w/2]) circle(r = w, $fn = 72);
        translate([head, -w/2]) square([w, w]);
    }
}
module trefoil(a) { for (i = [0:2]) rotate(i * 120) translate([a * 0.62, 0]) circle(r = a * 0.62, $fn = 40); circle(r = a*0.5, $fn = 32); }
module each_hour(off = 0) { for (h = [0:11]) rotate(hour_ang(h) + off) children(); }

OC = [L1 - LW * 0.866 + 1.2, 0];        // oculus centre in the lancet head
module oculi2d()  { each_hour() translate(OC) circle(r = 4.3, $fn = 40); }
module lights2d() {                     // two lights per lancet, round-headed under the oculus
    each_hour() difference() {
        lancet(L0, L1, LW);
        translate([L0 - 1, -0.9]) square([L1 - L0, 1.8]);
        translate(OC) circle(r = 5.8, $fn = 48);
    }
}
module petals2d() {                     // inner rose
    each_hour(15) hull() { translate([20.5, 0]) circle(r = 1.6, $fn = 24); translate([33.2, 0]) circle(r = 6.4, $fn = 48); }
}
module trefoils2d() { each_hour() translate([92.4, 0]) rotate(180) trefoil(4.6); }
module roundels2d() {
    each_hour(15) translate([86.5, 0]) for (i = [0:5]) rotate(i * 60 + 30) translate([5.6, 0]) circle(r = 3.5, $fn = 36);
    each_hour(15) translate([86.5, 0]) circle(r = 5, $fn = 36);
    each_hour(15) hull() { translate([73.2, 0]) circle(r = 1.4, $fn = 24); translate([66, 0]) circle(r = 0.5, $fn = 16); };
}
module openings2d() { lights2d(); oculi2d(); petals2d(); trefoils2d(); roundels2d(); }
module glass(id, under = 0) {
    translate([0, 0, -under]) linear_extrude(PANE_T + under) offset(r = REBATE, $fn = 24) {
        if (id == 0) lights2d();
        if (id == 1) { oculi2d(); roundels2d(); }
        if (id == 2) { petals2d(); trefoils2d(); }
    }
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
            // bars with a chamfered arris, like cut stone
            linear_extrude(TR_H - 0.5) difference() { circle(r = R_IN, $fn = 240); openings2d(); }
            linear_extrude(TR_H) difference() { circle(r = R_IN, $fn = 240); offset(delta = 0.4) openings2d(); }
            moulding();
            // 60 minute beads on the moulding's inner step
            for (m = [0:59]) rotate(ca(m * 6)) translate([R - 11, 0, 7.2])
                cylinder(r1 = m % 5 == 0 ? 1.9 : 0.9, r2 = m % 5 == 0 ? 1.0 : 0.6, h = m % 5 == 0 ? 1.6 : 0.6, $fn = 20);
        }
        for (i = [0:2]) glass(i, 1);
        // hub land is lowered to FACE_Z so the nut clamps on 3.0 mm
        translate([0, 0, FACE_Z]) cylinder(r = 16, h = 10, $fn = 96);
        movement_cut(FACE_Z, pocket = false);
        feet_sockets(110, 3, 0);
    }
}

module hour_hand()   { hand("sword",  "hour",   58, 7); }
module minute_hand() { hand("sword",  "minute", 90, 5.5); }
module second_hand() { hand("needle", "second", 92, 1.8, t = 0.8); }

if (PART == "tracery")  tracery();
if (PART == "cobalt")   glass(0);
if (PART == "ruby")     glass(1);
if (PART == "amber")    glass(2);
if (PART == "hour")     hour_hand();
if (PART == "minute")   minute_hand();
if (PART == "second")   second_hand();
if (PART == "foot")     foot(false);
if (PART == "foot_key") foot(true);
if (PART == "assembly") {
    color("#EFE6D3") tracery();
    color("#1F4FC4") glass(0);
    color("#C81E33") glass(1);
    color("#F2A81D") glass(2);
    color("#2A2320") place_hand(304.75, FACE_Z + HOUR_Z) hour_hand();
    color("#2A2320") place_hand(57, FACE_Z + MIN_Z) minute_hand();
    color("#F2A81D") place_hand(180, FACE_Z + SEC_Z) second_hand();
}
