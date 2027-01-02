// 10 · ASTROLABE — "the clock as an instrument"
// Mater with a raised limb (72 graduations, Roman hours), a dark tympan
// engraved with almucantar circles and azimuth arcs, and a pierced brass
// rete (eccentric ecliptic ring + curling star tendrils) laid on top
// (TRIZ 7 Nesting). The hour hand is a sun, the minute hand a moon.
include <../../lib/clock.scad>

PART   = "assembly";   // mater | tympan | rete | marks | hour | minute | second | foot | foot_key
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
        marks(7.4, 2);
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

// star pointers as on Gothic astrolabes: a tendril grows out of the ecliptic
// ring, curls, and ends in a point that marks one star. Roots sit on the ring,
// so the rete is one connected piece.
EC = [0, 20];  ER = 62;                 // ecliptic centre and radius
function bez(p, c, q, t) = (1-t)*(1-t)*p + 2*t*(1-t)*c + t*t*q;
module tendril(f, tip, curl, w = 5.2) {  // f: root angle on the ring, tip: [x, y]
    p = EC + polar(ER, f); d = tip - p; L = norm(d);
    c = p + d * 0.45 + [-d[1], d[0]] * curl;
    n = 18;
    pts = [for (i = [0:n]) bez(p, c, tip, i / n)];
    nrm = [for (i = [0:n]) let(u = pts[min(i+1, n)] - pts[max(i-1, 0)]) [-u[1], u[0]] / norm(u)];
    wid = [for (i = [0:n]) let(t = i / n) w/2 * (1 - t) * (1 + 0.55 * sin(t * 250)) + 0.45];
    polygon(concat([for (i = [0:n]) pts[i] + nrm[i] * wid[i]], [for (i = [n:-1:0]) pts[i] - nrm[i] * wid[i]]));
    translate(p) circle(r = w * 0.62, $fn = 28);
}
// every tendril curls the same way round, like a wheel of flames: mirrored pairs read as a face
STARS = concat([for (f = [176, 206, 234, 262, 290, 318, 346]) [f, polar(89, f < 200 || f > 340 ? f + 14 : f + 17), 0.26]],
               [for (f = [15, 65, 115, 165, 215, 265, 315]) [f, EC + polar(33, f + 34), 0.30]]);
module rete() {
    translate([0, 0, FACE_Z]) difference() {
        union() {
            linear_extrude(RETE_T - 0.4) rete2d();
            linear_extrude(RETE_T) offset(delta = -0.35) rete2d();     // softened arris
        }
        movement_cut(RETE_T + 1, pocket = false);
    }
}
module rete2d() {
    ring2d(LIMB_R - 0.3, LIMB_R - 4.5);                       // rim
    translate(EC) ring2d(ER + 2, ER - 2);                      // ecliptic (eccentric)
    ring2d(17, 10);                                            // hub ring (around the nut)
    for (a = [0, 90, 180, 270]) rotate(a) translate([12, -1.3]) square([LIMB_R - 15, 2.6]);   // equatorial bars
    translate(EC) for (i = [0:71]) rotate(i * 5) translate([ER + 1.5, -0.45]) square([i % 6 == 0 ? 3.6 : 2.2, 0.9]);
    for (s = STARS) tendril(s[0], s[1], s[2]);
}

// graduations and hour numerals: a flush dark inlay in the brass limb
module marks(z = 7.4, h = 0.6) {
    translate([0, 0, z]) linear_extrude(h) {
        for (i = [0:71]) rotate(ca(i * 5)) translate([LIMB_R + 2.4, -0.5]) square([i % 6 == 0 ? 4.6 : 2.8, 1.0]);
        for (h = [1:12]) rotate(hour_ang(h)) translate([LIMB_R + 12, 0]) rotate(-90)
            text(["I","II","III","IV","V","VI","VII","VIII","IX","X","XI","XII"][h-1],
                 size = 5.6, font = "Liberation Serif:style=Bold", halign = "center", valign = "center");
    }
}

module hour_hand()   { hand("sun",  "hour",   62, 6.5); }
module minute_hand() { hand("moon", "minute", 90, 5.0); }
module second_hand() { hand("needle","second", 92, 1.2, t = 0.8); }

if (PART == "mater")    mater();
if (PART == "tympan")   tympan();
if (PART == "rete")     rete();
if (PART == "marks")    marks();
if (PART == "hour")     hour_hand();
if (PART == "minute")   minute_hand();
if (PART == "second")   second_hand();
if (PART == "foot")     foot(false);
if (PART == "foot_key") foot(true);
if (PART == "assembly") {
    color("#B08D57") mater();
    color("#1C2B4A") tympan();
    color("#E2BC68") rete();
    color("#1C2B4A") marks();
    color("#D4AF37") place_hand(304.75, FACE_Z + HOUR_Z) hour_hand();
    color("#D9D9D9") place_hand(57, FACE_Z + MIN_Z) minute_hand();
    color("#D4AF37") place_hand(180, FACE_Z + SEC_Z) second_hand();
}
