// 20 · ORIGAMI — "the clock as a folded sheet"
// A radial waterbomb / Yoshimura fold as a faceted relief. The hour lines are
// valley folds radiating from the centre; between them each half-hour ridge
// zigzags up and down ring by ring, so every sector is a strip of triangles.
// The face datum sits 9 mm up (the movement hides in a back pocket), so the
// valleys can cut 6 mm deep under the hands and the paper gets real shadows.
// The edge is left as the fold makes it: a 24-point star that lifts off the
// wall. One colour; the light makes the tones.
include <../../lib/clock.scad>

PART   = "assembly";    // sheet | hour | minute | second | foot | foot_key
K      = 8;             // rings
J      = 24;            // angular divisions (hours + half hours)
R0     = 15;  R1 = 119;
FACE_Z = 9;
SWEEP  = 90;
RIDGE  = FACE_Z + 1.9;  // highest fold inside the sweep
ROOF   = FACE_Z - HUB_T + 1.5;   // over the movement pocket: pocket top + 1.5 mm
function rr(k) = R0 + (R1 - R0) * k / K;
function lift(r) = r < SWEEP ? 0 : 11 * pow((r - SWEEP) / (R1 - SWEEP), 1.3);   // the edge curls up
function low(r) = r < 44 ? ROOF : 3.2;                                        // valley depth
function zv(k, j) = k == 0 ? FACE_Z
    : j % 2 == 0 ? low(rr(k)) + lift(rr(k)) * 0.45
    : k % 2 == 1 ? RIDGE + lift(rr(k))
    : low(rr(k)) + 0.42 * (RIDGE - low(rr(k))) + lift(rr(k)) * 0.8;
function rj(k, j) = j % 2 == 0 ? rr(k) - 7 * pow(k / K, 3) : rr(k);            // star outline
function V(k, j) = let(a = ca(j * 360 / J), r = rj(k, j % J)) [r * cos(a), r * sin(a), zv(k, j % J)];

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
        union() { facets(); cylinder(r = R0 + 0.3, h = FACE_Z, $fn = 72); }
        movement_cut(FACE_Z, pocket = true);
        feet_sockets(78, 3, 0);
    }
}

module hour_hand()   { hand("sword",  "hour",   56, 7.5); }
module minute_hand() { hand("sword",  "minute", 85, 6); }
module second_hand() { hand("needle", "second", 86, 1.8, t = 0.8); }

if (PART == "sheet")    sheet();
if (PART == "hour")     hour_hand();
if (PART == "minute")   minute_hand();
if (PART == "second")   second_hand();
if (PART == "foot")     foot(false);
if (PART == "foot_key") foot(true);
if (PART == "assembly") {
    color("#F4F1EC") sheet();
    color("#D9532C") place_hand(304.75, FACE_Z + HOUR_Z) hour_hand();
    color("#D9532C") place_hand(57, FACE_Z + MIN_Z) minute_hand();
    color("#2B3440") place_hand(180, FACE_Z + SEC_Z) second_hand();
}
