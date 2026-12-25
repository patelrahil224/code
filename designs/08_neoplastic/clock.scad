// 08 · NEOPLASTIC — "the clock as a composition"
// De Stijl planes and lines. The shaft sits on the golden-section point of
// the square, not its centre (TRIZ 4 Asymmetry). Raised colour planes live
// only where the hands can never reach; inside the sweep the colours are
// flush inlays and the black lines rise just 1.6 mm. Only 12/3/6/9 are
// marked, each in a different primary. The red column breaks the outline.
include <../../lib/clock.scad>

PART   = "assembly";   // white | black | red | blue | yellow | hour | minute | second | foot | foot_key
S      = 240;
H      = S * 0.618 - S / 2;     // golden-section offset of the shaft (+28.3)
PLATE  = HUB_T;
FACE_Z = PLATE;
INLAY  = 1.0;                   // flush inlay depth
LINE_W = 4.2;
LINE_H = 1.6;

// everything is modelled with the SHAFT at the origin
module R2(x0, y0, x1, y1) { translate([x0 - H, y0 - H]) square([x1 - x0, y1 - y0]); }
X1 = -62; Y1 = -62; X2 = 96; Y2 = 96; X3 = 60;   // composition lines (square coords)

module outline2d() { R2(-120, -120, 120, 120); R2(-120, Y1, X1, 128); }
module lines2d() {
    R2(X1 - LINE_W/2, -120, X1 + LINE_W/2, 128);
    R2(-120, Y1 - LINE_W/2, 120, Y1 + LINE_W/2);
    R2(X3 - LINE_W/2, -120, X3 + LINE_W/2, Y1);
    R2(X2 - LINE_W/2, Y2, X2 + LINE_W/2, 120);
    R2(X2, Y2 - LINE_W/2, 120, Y2 + LINE_W/2);
}
module marks2d(i) {           // 0=12 red, 1=3 blue, 2=6 yellow, 3=9 black
    rotate(hour_ang(i * 3)) translate([79, 0]) square(7.5, center = true);
}

module plate() {
    difference() {
        linear_extrude(PLATE) outline2d();
        translate([0, 0, PLATE - INLAY]) linear_extrude(2) for (i = [0:2]) marks2d(i);
        movement_cut(FACE_Z, pocket = false);
        translate([-H, -H]) {      // feet under the raised planes
            translate([-91, 40, -0.01]) cylinder(d = FOOT_SOCKET_D, h = 2.4);
            translate([90, -91, -0.01]) cylinder(d = FOOT_SOCKET_D, h = 2.4);
            translate([-91, -91, -0.01]) cylinder(d = FOOT_SOCKET_D, h = 2.4);
        }
    }
}
module red()    { translate([0,0,PLATE]) linear_extrude(7)  offset(delta=-LINE_W/2) R2(-120, Y1, X1, 128);
                  translate([0,0,PLATE-INLAY]) linear_extrude(INLAY) marks2d(0); }
module blue()   { translate([0,0,PLATE]) linear_extrude(4.5) offset(delta=-LINE_W/2) R2(X3, -120, 120, Y1);
                  translate([0,0,PLATE-INLAY]) linear_extrude(INLAY) marks2d(1); }
module yellow() { translate([0,0,PLATE]) linear_extrude(3)  offset(delta=-LINE_W/2) R2(X2, Y2, 120, 120);
                  translate([0,0,PLATE-INLAY]) linear_extrude(INLAY) marks2d(2); }
module black()  {
    translate([0,0,PLATE]) {
        linear_extrude(LINE_H) lines2d();
        linear_extrude(9) offset(delta=-LINE_W/2) R2(-120, -120, X1, Y1);   // black plane
        linear_extrude(1.0) marks2d(3);
    }
}
module white() { difference() { plate(); } }

module hour_hand()   { hand("baton", "hour",   56, 6.0); }
module minute_hand() { hand("baton", "minute", 82, 4.2); }
module second_hand() { hand("needle","second", 86, 1.4, t = 0.8); }

if (PART == "white")    white();
if (PART == "black")    black();
if (PART == "red")      red();
if (PART == "blue")     blue();
if (PART == "yellow")   yellow();
if (PART == "hour")     hour_hand();
if (PART == "minute")   minute_hand();
if (PART == "second")   second_hand();
if (PART == "foot")     foot(false);
if (PART == "foot_key") foot(true);
if (PART == "assembly") {
    color("#F4F1EA") white();
    color("#151515") black();
    color("#D0312D") red();
    color("#1F4E9C") blue();
    color("#F2C12E") yellow();
    color("#151515") place_hand(304.75, FACE_Z + HOUR_Z) hour_hand();
    color("#151515") place_hand(57, FACE_Z + MIN_Z) minute_hand();
    color("#D0312D") place_hand(180, FACE_Z + SEC_Z) second_hand();
}
