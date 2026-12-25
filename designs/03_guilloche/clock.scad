// 03 · GUILLOCHÉ — "the clock as an engine-turned jewel"
// The rose engine's language translated into printable line-work:
//   centre  — 24 interlaced 12-lobed hypotrochoid-like ribbons (woven rosette)
//   middle  — 120 "flinqué" sun-rays, each rippling radially
//   chapter — raised minute track; 12 hour apertures pierce the plate so the
//             wall shows through (negative-space indices).
// All relief inside the sweep is 0.7 mm (well under the +2 mm rule).
include <../../lib/clock.scad>

PART   = "assembly";   // dial | hour | minute | second | foot | foot_key
R      = 116;
PLATE  = HUB_T;
FACE_Z = PLATE;
LW     = 0.9;          // line width (>= 2 extrusion widths at 0.4 nozzle)
LH     = 0.7;          // line height
NSEG   = 720;

// closed ribbon following r(t) = r0 + amp·sin(lobes·t + ph)
function rr(t, r0, amp, lobes, ph) = r0 + amp * sin(lobes * t + ph);
module wave_ribbon(r0, amp, lobes, ph, w = LW) {
    polygon(concat(
        [for (i = [0:NSEG-1]) let(t = 360*i/NSEG) polar(rr(t,r0,amp,lobes,ph) + w/2, t)],
        [for (i = [NSEG-1:-1:0]) let(t = 360*i/NSEG) polar(rr(t,r0,amp,lobes,ph) - w/2, t)]),
        paths = [[for (i=[0:NSEG-1]) i], [for (i=[NSEG:2*NSEG-1]) i]]);
}
// a radial line that ripples sideways: angle offset = k·sin(2π r / λ)
module ray(a0, r0, r1, k = 0.9, lam = 9, w = LW) {
    n = 60;
    polygon(concat(
        [for (i=[0:n]) let(r = r0 + (r1-r0)*i/n) polar(r, a0 + k*sin(360*r/lam)) + polar(w/2, a0 + 90)],
        [for (i=[n:-1:0]) let(r = r0 + (r1-r0)*i/n) polar(r, a0 + k*sin(360*r/lam)) - polar(w/2, a0 + 90)]));
}

module linework() {
    // woven rosette
    for (k = [0:23]) wave_ribbon(13 + k * 1.15, 2.6, 12, k * 15);
    ring2d(41.2, 40.3); ring2d(43.4, 42.5);
    // sun-rays
    for (i = [0:119]) ray(i * 3, 45.5, 87);
    ring2d(89.6, 88.7);
    // minute track
    ring2d(91.6, 90.7); ring2d(114.6, 113.7);
    for (m = [0:59]) if (m % 5 != 0)
        rotate(ca(m*6)) translate([96.5, -LW/2]) square([5.5, LW]);
}

module apertures2d() {
    for (h = [0:11]) rotate(hour_ang(h)) translate([102, 0])
        hull() { translate([-6.5,0]) circle(d=4.2, $fn=24); translate([6.5,0]) circle(d=4.2, $fn=24); }
}
module aperture_frames() {
    for (h = [0:11]) rotate(hour_ang(h)) translate([102, 0]) difference() {
        hull() { translate([-6.5,0]) circle(d=4.2+2*LW+0.8, $fn=24); translate([6.5,0]) circle(d=4.2+2*LW+0.8, $fn=24); }
        hull() { translate([-6.5,0]) circle(d=4.2+0.8, $fn=24); translate([6.5,0]) circle(d=4.2+0.8, $fn=24); }
    }
}

module dial() {
    difference() {
        union() {
            cylinder(r = R, h = PLATE, $fn = 240);
            translate([0, 0, PLATE - 0.01]) linear_extrude(LH) { linework(); aperture_frames(); }
            // rolled edge bead
            translate([0, 0, PLATE - 0.01]) linear_extrude(1.4) ring2d(R, R - 1.8);
        }
        translate([0, 0, -1]) linear_extrude(PLATE + 5) apertures2d();
        movement_cut(FACE_Z, pocket = false);
        feet_sockets(70, 3, 0);
    }
}

module hour_hand()   { hand("leaf",   "hour",   60, 6.5); }
module minute_hand() { hand("leaf",   "minute", 86, 5.0); }
module second_hand() { hand("needle", "second", 92, 1.4, t = 0.8); }

if (PART == "dial")     dial();
if (PART == "hour")     hour_hand();
if (PART == "minute")   minute_hand();
if (PART == "second")   second_hand();
if (PART == "foot")     foot(false);
if (PART == "foot_key") foot(true);
if (PART == "assembly") {
    color("#C8CACC") dial();
    color("#1F3A93") place_hand(304.75, FACE_Z + HOUR_Z) hour_hand();
    color("#1F3A93") place_hand(57, FACE_Z + MIN_Z) minute_hand();
    color("#1F3A93") place_hand(180, FACE_Z + SEC_Z) second_hand();
}
