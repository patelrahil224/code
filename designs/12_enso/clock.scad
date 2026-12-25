// 12 · ENSŌ — "the clock as a single breath"
// One brush circle. It starts heavy just right of twelve, swells as the ink
// pools, and frays into five dry-brush bristle strands before it closes:
// the gap where the brush lifted IS twelve o'clock. No other markers.
// The hub floats on three thin spokes printed in the wall colour, so the
// ensō appears to hang in space. A vermilion seal (hanko) sits at five.
include <../../lib/clock.scad>

PART   = "assembly";   // ink | spokes | seal | hour | minute | second | foot | foot_key
RC     = 97;           // stroke centre-line radius
FACE_Z = HUB_T;
A0     = 16;  A1 = 338;  // stroke start / end (clock degrees)
STEP   = 2;

function wid(t) =                      // t in 0..1 along the stroke
      let(swell = 15 + 4 * sin(t * 300 + 20) + 3 * sin(t * 760))
      t < 0.05 ? swell * (0.75 + 5 * t) : swell * (t > 0.78 ? 1 - 1.4 * (t - 0.78) : 1);
function hgt(t) = 6.5 + 2.5 * sin(t * 220 + 40) + 1.2 * sin(t * 900);
function rcl(t) = RC + 2.5 * sin(t * 400) + 1.5 * sin(t * 1100 + 30);
function P(t, d) = polar(rcl(t) + d, ca(A0 + (A1 - A0) * t));

// one layer of the stroke, shrunk by k (rounded brush edge via stacked offsets)
module stroke2d(k, t_end = 0.80) {
    n = floor((A1 - A0) * t_end / STEP);
    polygon(concat(
        [for (i = [0:n]) let(t = i * STEP / (A1 - A0)) P(t,  max(wid(t)/2 - k, 0.3))],
        [for (i = [n:-1:0]) let(t = i * STEP / (A1 - A0)) P(t, -max(wid(t)/2 - k, 0.3))]));
    translate(P(0, 0)) circle(r = max(wid(0) * 0.62 - k, 0.5), $fn = 48);   // loaded start
}
// dry-brush tail: five strands of different lengths
STRANDS = [[-0.36, 0.97], [-0.17, 1.0], [0.0, 0.93], [0.18, 0.99], [0.36, 0.88]];
module strands2d(k) {
    for (s = STRANDS) let(t0 = 0.78, t1 = s[1], n = floor((t1 - t0) * (A1 - A0) / STEP))
        polygon(concat(
            [for (i = [0:n]) let(t = t0 + i * STEP / (A1 - A0), c = s[0] * wid(t),
                                 w = max(2.2 * (1 - (t - t0) / (t1 - t0)) + 0.9 - k*0.4, 0.6)) P(t, c + w/2)],
            [for (i = [n:-1:0]) let(t = t0 + i * STEP / (A1 - A0), c = s[0] * wid(t),
                                 w = max(2.2 * (1 - (t - t0) / (t1 - t0)) + 0.9 - k*0.4, 0.6)) P(t, c - w/2)]));
}
SEAL_C = polar(RC + 21, hour_ang(5));
module seal2d() { translate(SEAL_C) rotate(hour_ang(5) - 90 + 8) square(15, center = true); }

module ink() {
    difference() {
        union() for (k = [0:3]) linear_extrude(5.5 + k * 1.1) { offset(delta = -k * 0.9) stroke2d(0); strands2d(k); }
        translate([0, 0, -1]) linear_extrude(20) seal2d();
        spokes_solid();                 // the spokes run under the stroke
        feet_sockets(RC, 3, 0);
    }
}
module spokes_solid() {
    cylinder(r = 15, h = FACE_Z, $fn = 96);
    for (a = [60, 180, 300]) rotate(ca(a)) translate([0, -2.2, 0]) cube([RC, 4.4, 2.4]);
}
module spokes() { difference() { spokes_solid(); movement_cut(FACE_Z, pocket = false); } }
module seal() {
    difference() {
        linear_extrude(7.5) seal2d();
        // engraved seal: a border and a stylised "time" glyph made of strokes
        translate([0, 0, 7.0]) linear_extrude(1) translate(SEAL_C) rotate(hour_ang(5) - 90 + 8) {
            difference() { square(12.2, center = true); square(10.8, center = true); }
            translate([-3.2, 0]) square([1.2, 8], center = true);
            translate([1.6, 0]) square([1.2, 8], center = true);
            translate([1.6, 2.6]) square([5.2, 1.1], center = true);
            translate([1.6, -1.2]) square([5.2, 1.1], center = true);
            translate([-3.2, 0]) square([3.4, 1.0], center = true);
        }
    }
}

module hour_hand()   { hand("brush", "hour",   54, 6.0); }
module minute_hand() { hand("brush", "minute", 80, 4.4); }
module second_hand() { hand("needle","second", 84, 1.2, t = 0.8); }

if (PART == "ink")      ink();
if (PART == "spokes")   spokes();
if (PART == "seal")     seal();
if (PART == "hour")     hour_hand();
if (PART == "minute")   minute_hand();
if (PART == "second")   second_hand();
if (PART == "foot")     foot(false);
if (PART == "foot_key") foot(true);
if (PART == "assembly") {
    color("#141414") ink();
    color("#ECE8E0") spokes();
    color("#D2381F") seal();
    color("#141414") place_hand(304.75, FACE_Z + HOUR_Z) hour_hand();
    color("#141414") place_hand(57, FACE_Z + MIN_Z) minute_hand();
    color("#D2381F") place_hand(180, FACE_Z + SEC_Z) second_hand();
}
