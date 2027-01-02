// 05 · GROOVE — "the clock as a record of a sound"
// A single spiral land (27 turns, 2.6 mm pitch) whose WIDTH is modulated by a
// synthetic waveform — a variable-area soundtrack. Each turn carries a
// transient at every hour angle, so twelve radial rays emerge from the
// spiral by themselves. Vermilion label with flush cream print, tonearm
// minute hand in copper.
include <../../lib/clock.scad>

PART   = "assembly";    // disc | label | print | hour | minute | second | foot | foot_key
R      = 120;
PLATE  = 2.6;
LABEL_T= 0.4;
FACE_Z = PLATE + LABEL_T;   // 3.0 at the shaft (nut clamps on the label)
R0     = 46;  R1 = 115;
PITCH  = 2.6;
LAND_H = 0.8;
STEP   = 1.5;               // degrees per sample along the spiral

TURNS = (R1 - R0) / PITCH;
TMAX  = TURNS * 360;

function angd(a, b) = let(d = ((a - b) % 360 + 540) % 360 - 180) d;
function wave(t) =
      0.45 * sin(t * 7.3) * (0.6 + 0.4 * sin(t * 0.37))
    + 0.25 * sin(t * 17.9 + 40) + 0.15 * sin(t * 41.3)
    + 2.6 * max([for (h = [0:11]) exp(-pow(angd(t % 360, h * 30) / 2.2, 2))]);
function w(t) = min(2.3, max(0.75, 1.0 + 0.5 * wave(t)));          // land width
function rc(t) = R0 + PITCH * t / 360;
function cpt(t, d) = let(a = ca(t)) polar(rc(t) + d, a);    // clockwise spiral

module land2d() {
    n = floor(TMAX / STEP);
    polygon(concat(
        [for (i = [0:n]) cpt(i*STEP,  w(i*STEP)/2)],
        [for (i = [n:-1:0]) cpt(i*STEP, -w(i*STEP)/2)]));
}

module disc() {
    difference() {
        union() {
            cylinder(r = R, h = PLATE, $fn = 240);
            translate([0, 0, PLATE - 0.01]) linear_extrude(LAND_H) {
                land2d();
                ring2d(R, R - 2.2);          // lead-in rim
                ring2d(44.2, 43.2);          // run-out groove wall
            }
        }
        movement_cut(FACE_Z, pocket = false);
        feet_sockets(70, 3, 0, depth = 2.05);      // leaves 0.55 mm of the 2.6 mm disc above the pegs
    }
}
// flush cream print in the label, like a pressed centre label
module print2d() {
    difference() {
        union() {
            ring2d(39.0, 37.6); ring2d(36.4, 35.6);
            translate([0, 25]) text("TWELVE HOURS", size = 4.3, font = "Liberation Sans:style=Bold",
                                    halign = "center", valign = "center");
            translate([0, 18.4]) text("LONG PLAY", size = 2.9, font = "Liberation Sans:style=Bold",
                                      halign = "center", valign = "center");
            translate([-24, 0]) text("A", size = 8, font = "Liberation Sans:style=Bold", halign = "center", valign = "center");
            translate([24, 0]) text("33", size = 7, font = "Liberation Sans:style=Bold", halign = "center", valign = "center");
            for (y = [-17, -20, -23]) translate([0, y]) square([2 * sqrt(33*33 - y*y) * 0.86, 1.1], center = true);
        }
        circle(r = 12);
    }
}
module print() {
    translate([0, 0, FACE_Z - 0.3]) linear_extrude(0.3) print2d();
}
module label() {
    difference() {
        translate([0, 0, PLATE]) linear_extrude(LABEL_T) circle(r = 40, $fn = 180);
        translate([0, 0, FACE_Z - 0.3]) linear_extrude(1) print2d();
        movement_cut(FACE_Z, pocket = false);
    }
}

module hour_hand()   { hand("baton",  "hour",   52, 5.0); }
module minute_hand() { hand("arm",    "minute", 98, 3.4); }
module second_hand() { hand("needle", "second", 96, 1.4, t = 0.8); }

if (PART == "disc")     disc();
if (PART == "label")    label();
if (PART == "print")    print();
if (PART == "hour")     hour_hand();
if (PART == "minute")   minute_hand();
if (PART == "second")   second_hand();
if (PART == "foot")     foot(false);
if (PART == "foot_key") foot(true);
if (PART == "assembly") {
    color("#151515") disc();
    color("#D8412B") label();
    color("#F2E8D3") print();
    color("#F2E8D3") place_hand(304.75, FACE_Z + HOUR_Z) hour_hand();
    color("#B87333") place_hand(57, FACE_Z + MIN_Z) minute_hand();
    color("#F2E8D3") place_hand(180, FACE_Z + SEC_Z) second_hand();
}
