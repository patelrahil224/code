// 10 · ASTROLABE — "the clock as an instrument"
// Mater with a raised limb (72 graduations, Roman hours), a dark tympan
// engraved with almucantar circles and azimuth arcs, and a pierced brass
// rete (eccentric ecliptic ring + flame star pointers) laid on top
// (TRIZ 7 Nesting). The hour hand is a sun, the minute hand a moon.
include <../../lib/clock.scad>

PART   = "assembly";   // mater | tympan | rete | hour | minute | second | foot | foot_key
R      = 118;
MATER  = 2.0;
TYMP   = 1.0;
FACE_Z = MATER + TYMP; // 3.0 — the nut clamps on the tympan
RETE_T = 1.6;
LIMB_R = 99;

module mater() {
    difference() {
        union() {
            cylinder(r = R, h = MATER, $fn = 240);
            // limb: chamfered ring standing 6 mm proud
            rotate_extrude($fn = 240) polygon([[LIMB_R, 0], [R, 0], [R, 7], [R - 2, 8], [LIMB_R + 1.5, 8], [LIMB_R, 6.5]]);
            // the "throne" (kursi) at 12 o'clock, as on real astrolabes
            translate([0, R - 4, 0]) linear_extrude(8) hull() {
                translate([-14, 0]) square([28, 1]);
                translate([0, 12]) circle(r = 8, $fn = 48);
            }
        }
        // graduations: 72 x 5°, long at hours
        for (i = [0:71]) rotate(ca(i * 5)) translate([LIMB_R + 2, -0.45, 7.4])
            cube([i % 6 == 0 ? 6.5 : 3.2, 0.9, 2]);
        for (h = [1:12]) rotate(hour_ang(h)) translate([LIMB_R + 13, 0, 7.4]) rotate(-90)
            linear_extrude(2) text(["I","II","III","IV","V","VI","VII","VIII","IX","X","XI","XII"][h-1],
                                   size = 4.2, font = "Liberation Serif:style=Bold", halign = "center", valign = "center");
        // suspension hole in the throne (decorative shackle)
        translate([0, R + 8, -1]) cylinder(r = 4, h = 12, $fn = 48);
        movement_cut(FACE_Z, pocket = false);
        feet_sockets(84, 3, 0);
    }
}

// stereographic-ish almucantars: circles whose centres slide toward 12
module tympan() {
    translate([0, 0, MATER]) difference() {
        cylinder(r = LIMB_R - 0.15, h = TYMP, $fn = 240);
        translate([0, 0, TYMP - 0.45]) linear_extrude(1) {
            for (k = [0:8]) let(rr = 22 + k * 8.5, cy = 4 + k * 3.2)
                translate([0, cy]) ring2d(rr + 0.35, rr - 0.35);
            for (a = [-75 : 15 : 75]) let(c = 160 / cos(a))
                intersection() {
                    circle(r = LIMB_R - 2, $fn = 180);
                    translate([tan(a) * 160, 30]) ring2d(c + 0.3, c - 0.3);
                }
            ring2d(LIMB_R - 2, LIMB_R - 2.7);     // horizon rim
        }
        movement_cut(FACE_Z, pocket = false);
    }
}

// flame-shaped star pointer from p (on the rete) to tip q
module flame(p, q, w = 4) {
    d = q - p; L = norm(d); a = atan2(d[1], d[0]);
    translate(p) rotate(a) polygon([for (t = [0:0.1:1]) [L*t, w/2*(1-t)*(1 + 0.6*sin(t*360))],
                                    for (t = [1:-0.1:0]) [L*t, -w/2*(1-t)]]);
}
STARS = [[[0,66],[14,82]], [[-40,52],[-55,66]], [[52,30],[72,36]], [[-62,-8],[-84,-14]],
         [[38,-46],[54,-64]], [[-30,-58],[-40,-80]], [[66,-14],[88,-20]], [[-58,32],[-78,46]],
         [[12,-66],[16,-88]], [[60,52],[70,70]]];
module rete() {
    translate([0, 0, FACE_Z]) difference() {
        linear_extrude(RETE_T) union() {
            ring2d(LIMB_R - 0.3, LIMB_R - 4.5);                      // rim
            translate([0, 20]) ring2d(64, 60.5);                      // ecliptic (eccentric)
            ring2d(17, 10);                                           // hub ring (around the nut)
            for (a = [0, 90, 180, 270]) rotate(a) translate([12, -1.3]) square([LIMB_R - 15, 2.6]);  // equatorial bars
            translate([0, 20]) for (i = [0:71]) rotate(i * 5)      // ecliptic zodiac teeth
                translate([60.5, -0.45]) square([2.2, 0.9]);
            for (s = STARS) flame(s[0], s[1]);
        }
        movement_cut(RETE_T + 1, pocket = false);
    }
}

module hour_hand()   { hand("sun",  "hour",   62, 6.5); }
module minute_hand() { hand("moon", "minute", 90, 5.0); }
module second_hand() { hand("needle","second", 92, 1.2, t = 0.8); }

if (PART == "mater")    mater();
if (PART == "tympan")   tympan();
if (PART == "rete")     rete();
if (PART == "hour")     hour_hand();
if (PART == "minute")   minute_hand();
if (PART == "second")   second_hand();
if (PART == "foot")     foot(false);
if (PART == "foot_key") foot(true);
if (PART == "assembly") {
    color("#B08D57") mater();
    color("#1C2B4A") tympan();
    color("#C9A45C") rete();
    color("#D4AF37") place_hand(304.75, FACE_Z + HOUR_Z) hour_hand();
    color("#D9D9D9") place_hand(57, FACE_Z + MIN_Z) minute_hand();
    color("#D4AF37") place_hand(180, FACE_Z + SEC_Z) second_hand();
}
