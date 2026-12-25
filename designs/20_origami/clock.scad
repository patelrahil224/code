// 20 · ORIGAMI — "the clock as a folded sheet"
// A radial waterbomb / Yoshimura-style fold rendered as a faceted relief.
// The hour lines are valley folds radiating from the centre; between them
// each half-hour ridge zigzags up and down ring by ring, so every sector is
// a strip of triangular facets. One colour — the light makes ~200 tones.
// Each facet is an exact planar prism (polyhedron), so the slicer sees
// crisp folds.
include <../../lib/clock.scad>

PART   = "assembly";    // sheet | hour | minute | second | foot | foot_key
K      = 9;             // rings
J      = 24;            // angular divisions (hours + half hours)
R0     = 14;  R1 = 118;
FACE_Z = HUB_T;
LOW    = 1.4;           // valley height: folds go DOWN below the datum (free)
SWEEP  = 90;
function rr(k) = R0 + (R1 - R0) * k / K;
// ridge amplitude: <= FACE_Z + 2 - LOW inside the sweep, rising at the rim
function amp(k) = rr(k) < SWEEP ? 3.55 * (0.55 + 0.45 * k / K) : 3.55 + 8 * (rr(k) - SWEEP) / (R1 - SWEEP);
function zv(k, j) = j % 2 == 0 ? LOW : LOW + amp(k) * (k % 2 == 1 ? 1 : 0.2);
function V(k, j) = let(a = ca(j * 360 / J)) [rr(k) * cos(a), rr(k) * sin(a), zv(k, j % J)];

// prism under the planar triangle p,q,s down to z = 0 (winding auto-fixed:
// OpenSCAD wants faces clockwise seen from outside, i.e. a CCW base)
function ccw(p, q, s) = (q[0]-p[0])*(s[1]-p[1]) - (q[1]-p[1])*(s[0]-p[0]) > 0;
module tri_prism(p, q0, s0) {
    q = ccw(p, q0, s0) ? q0 : s0;
    s = ccw(p, q0, s0) ? s0 : q0;
    polyhedron(points = [[p[0],p[1],0],[q[0],q[1],0],[s[0],s[1],0], p, q, s],
               faces = [[0,1,2], [3,5,4], [0,3,4,1], [1,4,5,2], [2,5,3,0]]);
}
module facets() {
    for (k = [0 : K - 1], j = [0 : J - 1]) {
        a = V(k, j); b = V(k, j + 1); c = V(k + 1, j + 1); d = V(k + 1, j);
        if ((k + j) % 2 == 0) { tri_prism(a, d, c); tri_prism(a, c, b); }
        else                  { tri_prism(a, d, b); tri_prism(d, c, b); }
    }
}
module sheet() {
    difference() {
        union() { facets(); cylinder(r = R0 + 0.5, h = FACE_Z, $fn = 48); }
        movement_cut(FACE_Z, pocket = false);
        feet_sockets(74, 3, 15);
    }
}

module hour_hand()   { hand("baton",  "hour",   58, 5.5); }
module minute_hand() { hand("baton",  "minute", 86, 3.8); }
module second_hand() { hand("needle", "second", 90, 1.2, t = 0.8); }

if (PART == "sheet")    sheet();
if (PART == "hour")     hour_hand();
if (PART == "minute")   minute_hand();
if (PART == "second")   second_hand();
if (PART == "foot")     foot(false);
if (PART == "foot_key") foot(true);
if (PART == "assembly") {
    color("#F4F1EC") sheet();
    color("#2F3136") place_hand(304.75, FACE_Z + HOUR_Z) hour_hand();
    color("#2F3136") place_hand(57, FACE_Z + MIN_Z) minute_hand();
    color("#C8553D") place_hand(180, FACE_Z + SEC_Z) second_hand();
}
