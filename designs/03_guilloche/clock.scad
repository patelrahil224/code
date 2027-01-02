// 03 · GUILLOCHÉ — "the clock as an engine-turned jewel"
// The rose engine's language in printable relief:
//   centre  — 24 interlaced 12-lobed ribbons (woven rosette)
//   middle  — clous de Paris: about 1400 pyramids on a conformal log-spiral
//             grid, so every stud is square and they grow toward the rim
//   chapter — polished silver minute track; 12 applied silver indices.
// All relief inside the sweep is under 1.3 mm (the rule allows 2).
include <../../lib/clock.scad>

PART   = "assembly";   // dial | silver | hour | minute | second | foot | foot_key
R      = 116;
PLATE  = HUB_T;
FACE_Z = PLATE;
LW     = 0.9;          // line width (>= 2 extrusion widths at 0.4 nozzle)
LH     = 0.7;          // line height
NSEG   = 720;
STUDS  = 72;           // pyramids per turn
R_IN   = 35;           // stud field from here ...
R_OUT  = 86;           // ... to here
STUD_K = 0.20;         // stud height / half diagonal

// closed ribbon following r(t) = r0 + amp·sin(lobes·t + ph)
function rr(t, r0, amp, lobes, ph) = r0 + amp * sin(lobes * t + ph);
module wave_ribbon(r0, amp, lobes, ph, w = LW) {
    polygon(concat(
        [for (i = [0:NSEG-1]) let(t = 360*i/NSEG) polar(rr(t,r0,amp,lobes,ph) + w/2, t)],
        [for (i = [NSEG-1:-1:0]) let(t = 360*i/NSEG) polar(rr(t,r0,amp,lobes,ph) - w/2, t)]),
        paths = [[for (i=[0:NSEG-1]) i], [for (i=[NSEG:2*NSEG-1]) i]]);
}

HA   = 180 / STUDS;                  // half angular pitch (deg)
HL   = HA * PI / 180;                // the same step in ln r: studs stay square
ROWS = floor(ln(R_OUT / R_IN) / HL);
function gp(a, j) = polar(R_IN * exp(HL * j), a);
module stud(a, j) {
    k = 0.94; c = gp(a, j);
    b = [gp(a - HA, j), gp(a, j - 1), gp(a + HA, j), gp(a, j + 1)];
    q = [for (p = b) c + (p - c) * k];
    h = min(1.3, STUD_K * norm(b[0] - c) * 1.6 + 0.35);
    polyhedron(points = [for (p = q) [p[0], p[1], -0.2], [c[0], c[1], h]],
               faces = [[0, 1, 2, 3], [1, 0, 4], [2, 1, 4], [3, 2, 4], [0, 3, 4]]);
}
module studs() {
    translate([0, 0, PLATE]) for (j = [1 : ROWS - 1], i = [0 : STUDS - 1])
        stud(i * 360 / STUDS + (j % 2) * HA, j);
}
module rosette() {
    translate([0, 0, PLATE - 0.01]) linear_extrude(LH) {
        for (k = [0:15]) wave_ribbon(12.5 + k * 1.15, 2.4, 12, k * 15);
    }
}

module index2d(h) {
    rotate(hour_ang(h)) translate([h % 3 == 0 ? 100 : 102, 0]) hull() {
        l = h % 3 == 0 ? 7.6 : 5.4; w = h % 3 == 0 ? 5 : 3.6;
        translate([-l, 0]) circle(d = w * 0.55, $fn = 24);
        translate([l, 0]) circle(d = w, $fn = 32);
    }
}
module dial() {
    difference() {
        union() { cylinder(r = R, h = PLATE, $fn = 240); rosette(); studs(); }
        movement_cut(FACE_Z, pocket = false);
        feet_sockets(70, 3, 0);
    }
}
module silver() {
    translate([0, 0, PLATE]) {
        linear_extrude(LH) {
            ring2d(34.4, 33.1); ring2d(89.0, 87.6);
            for (m = [0:59]) if (m % 5 != 0) rotate(ca(m*6)) translate([99, -LW/2]) square([5.5, LW]);
        }
        for (h = [0:11]) {                         // applied indices, chamfered
            linear_extrude(1.5) index2d(h);
            linear_extrude(2.1) offset(delta = -0.7) index2d(h);
        }
        rotate_extrude($fn = 240) polygon([[R - 4, 0], [R, 0], [R, 1.6], [R - 1, 2.6], [R - 2.4, 2.6], [R - 4, 0.8]]);
    }
}

module hour_hand()   { hand("dauphine", "hour",   60, 9); }
module minute_hand() { hand("dauphine", "minute", 88, 7); }
module second_hand() { hand("needle",   "second", 92, 1.8, t = 0.8); }

if (PART == "dial")     dial();
if (PART == "silver")   silver();
if (PART == "hour")     hour_hand();
if (PART == "minute")   minute_hand();
if (PART == "second")   second_hand();
if (PART == "foot")     foot(false);
if (PART == "foot_key") foot(true);
if (PART == "assembly") {
    color("#17367A") dial();
    color("#D5D8DC") silver();
    color("#D5D8DC") place_hand(304.75, FACE_Z + HOUR_Z) hour_hand();
    color("#D5D8DC") place_hand(57, FACE_Z + MIN_Z) minute_hand();
    color("#D9482B") place_hand(180, FACE_Z + SEC_Z) second_hand();
}
