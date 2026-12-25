// 09 · VIBRATION — "the clock as an optical event"
// After Soto's vibration works: a field of concentric rings on the back
// plate and a radial grille floating 3.7 mm in front of it. Their moiré
// shimmers as you walk past (TRIZ 17 Another dimension: the second layer
// adds depth = parallax). Twelve wider grille bars carry the hours.
// The grille's top is the face datum; a hollow square platform lifts the
// hub to it while keeping exactly 3.0 mm of material at the shaft.
include <../../lib/clock.scad>

PART    = "assembly";  // plate | rings | grille | hour | minute | second | foot | foot_key
R       = 120;
PLATE   = 3.0;
GAP_TOP = 7.5;         // underside of the grille
GR_T    = 1.5;         // grille thickness
FACE_Z  = GAP_TOP + GR_T;   // 9.0
PLAT    = 64;          // hub platform (square) that carries the grille hub
POST_R  = 114;
RING_P  = 2.4;         // ring pitch
RING_W  = 1.0;

module plate() {
    difference() {
        union() {
            cylinder(r = R, h = PLATE, $fn = 240);
            translate([-PLAT/2, -PLAT/2, 0]) cube([PLAT, PLAT, GAP_TOP]);
            for (h = [0:11]) rotate(hour_ang(h) + 15) translate([POST_R, 0, 0]) {
                cylinder(d = 7, h = GAP_TOP, $fn = 32);
                cylinder(d = 2.8, h = GAP_TOP + 1.2, $fn = 20);      // locating peg
            }
        }
        movement_cut(FACE_Z, pocket = true);
        feet_sockets(96, 3, 0);
    }
}
module rings() {           // second colour, raised 0.8 on the plate
    translate([0, 0, PLATE - 0.01]) linear_extrude(0.8) difference() {
        union() for (r = [48 : RING_P : 110]) ring2d(r + RING_W/2, r - RING_W/2);
        offset(delta = 0.6) square(PLAT, center = true);
        for (h = [0:11]) rotate(hour_ang(h) + 15) translate([POST_R, 0]) circle(d = 8);
    }
}
module grille() {
    translate([0, 0, GAP_TOP]) difference() {
        linear_extrude(GR_T) union() {
            circle(r = 47, $fn = 180);                       // hub disc
            ring2d(118, 109.5);                              // outer ring
            for (i = [0:179]) rotate(i * 2) translate([46, -0.5]) square([64.5, 1.0]);
            for (h = [0:11]) rotate(hour_ang(h)) translate([46, -1.6]) square([64.5, 3.2]);
        }
        for (h = [0:11]) rotate(hour_ang(h) + 15) translate([POST_R, 0, -1]) cylinder(d = 3.1, h = 5, $fn = 20);
        movement_cut(GR_T + 1, pocket = false);
    }
}

module hour_hand()   { hand("baton",    "hour",   60, 6.0); }
module minute_hand() { hand("baton",    "minute", 96, 4.0); }
module second_hand() { hand("lollipop", "second", 100, 6, t = 0.8); }

if (PART == "plate")    plate();
if (PART == "rings")    rings();
if (PART == "grille")   grille();
if (PART == "hour")     hour_hand();
if (PART == "minute")   minute_hand();
if (PART == "second")   second_hand();
if (PART == "foot")     foot(false);
if (PART == "foot_key") foot(true);
if (PART == "assembly") {
    color("#141414") plate();
    color("#F5F5F2") rings();
    color("#F5F5F2") grille();
    color("#F5F5F2") place_hand(304.75, FACE_Z + HOUR_Z) hour_hand();
    color("#F5F5F2") place_hand(57, FACE_Z + MIN_Z) minute_hand();
    color("#E10600") place_hand(180, FACE_Z + SEC_Z) second_hand();
}
