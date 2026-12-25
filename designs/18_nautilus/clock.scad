// 18 · NAUTILUS — "the clock as growth by proportion"
// A golden logarithmic spiral r(θ) = a·φ^(2θ/π) — it grows by φ every
// quarter turn — with its pole on the shaft. The shell is everything inside
// the last whorl; each whorl is divided by S-curved septa that fall exactly
// on the hour angles, so the hours repeat inward at every scale. Chambers are
// recessed deeper the older they are. The asymmetric silhouette means the
// minute hand sometimes sweeps over shell, sometimes over the wall.
include <../../lib/clock.scad>

PART   = "assembly";   // shell | septa | hour | minute | second | foot | foot_key
PHI    = (1 + sqrt(5)) / 2;
B      = 2 * ln(PHI) / PI;          // per radian
TH_END = 3 * 360 - 60;              // spiral end angle: the big lobe hangs at 5 o'clock
A      = 148 / exp(B * TH_END * PI / 180);
function rs(th) = A * exp(B * th * PI / 180);   // th in math degrees
BASE   = 3.0;                        // shell thickness == HUB_T
FACE_Z = BASE;
SEPT_W = 1.6;
SEPT_H = 1.8;                        // septa rise to FACE_Z + 1.8 (< +2)
RIM_W  = 2.6;
STEPD  = 3;

module shell2d() {
    polygon([for (th = [TH_END - 360 : STEPD : TH_END]) polar(rs(th), th)]);
}
// band between whorl w (outer edge) and whorl w-1 (inner edge), over one turn
module whorl_band2d(w) {
    t1 = TH_END - 360 * w; t0 = t1 - 360;
    polygon(concat([for (th = [t0 : STEPD : t1]) polar(rs(th), th)],
                   [for (th = [t1 : -STEPD : t0]) polar(rs(th - 360), th)]));
}
// S-curved septum across whorl w at absolute direction dir (math degrees)
module septum2d(w, dir) {
    t1 = TH_END - 360 * w;
    th = dir + 360 * floor((t1 - dir) / 360);     // the angle within that whorl
    n = 16;
    pts = [for (i = [0:n]) let(s = i / n, r = rs(th - 360) + (rs(th) - rs(th - 360)) * s,
                                a = th - 9 * sin(180 * s) * (0.6 + 0.4 * s)) polar(r, a)];
    for (i = [0 : n - 1]) hull() {
        translate(pts[i]) circle(d = SEPT_W, $fn = 12);
        translate(pts[i + 1]) circle(d = SEPT_W, $fn = 12);
    }
}
module septa2d() {
    intersection() {
        union() for (w = [0:2], h = [0:11]) septum2d(w, hour_ang(h));
        offset(delta = -0.4) shell2d();
    }
}
// recess depth per whorl: older chambers are deeper
module chambers() {
    for (w = [0:2]) translate([0, 0, BASE - (0.5 + 0.45 * w)])
        linear_extrude(5) difference() { offset(delta = -RIM_W / 2) whorl_band2d(w); circle(r = 11, $fn = 64); }
}

module shell() {
    difference() {
        linear_extrude(BASE) shell2d();
        chambers();
        septa_solid();                 // septa are their own colour body
        movement_cut(FACE_Z, pocket = false);
        feet_sockets_xy();
    }
}
module feet_sockets_xy() {
    for (p = [polar(rs(TH_END - 30) - 12, TH_END - 30), polar(rs(TH_END - 150) - 10, TH_END - 150),
              polar(rs(TH_END - 260) - 9, TH_END - 260)])
        translate([p[0], p[1], -0.01]) cylinder(d = FOOT_SOCKET_D, h = 2.4, $fn = 32);
}
module septa_solid() {
    translate([0, 0, BASE - 1.5]) linear_extrude(SEPT_H + 1.5) septa2d();
    translate([0, 0, BASE - 0.01]) linear_extrude(1.2)
        difference() { shell2d(); offset(delta = -RIM_W) shell2d(); }
}
module septa() {
    difference() {
        union() {
            translate([0, 0, BASE - 1.5]) linear_extrude(SEPT_H + 1.5) septa2d();
            // the outer lip of the shell (aperture rim) in the same colour
            translate([0, 0, BASE - 0.01]) linear_extrude(1.2)
                difference() { shell2d(); offset(delta = -RIM_W) shell2d(); }
        }
        movement_cut(FACE_Z, pocket = false);
        cylinder(r = 8, h = 20, $fn = 48);                   // clear the nut
    }
}

module hour_hand()   { hand("leaf",   "hour",   56, 6.0); }
module minute_hand() { hand("needle", "minute", 92, 4.0); }
module second_hand() { hand("needle", "second", 96, 1.2, t = 0.8); }

if (PART == "shell")    shell();
if (PART == "septa")    septa();
if (PART == "hour")     hour_hand();
if (PART == "minute")   minute_hand();
if (PART == "second")   second_hand();
if (PART == "foot")     foot(false);
if (PART == "foot_key") foot(true);
if (PART == "assembly") {
    color("#F2EAE0") shell();
    color("#9A6B3F") septa();
    color("#3B2A1E") place_hand(304.75, FACE_Z + HOUR_Z) hour_hand();
    color("#3B2A1E") place_hand(57, FACE_Z + MIN_Z) minute_hand();
    color("#9A6B3F") place_hand(180, FACE_Z + SEC_Z) second_hand();
}
