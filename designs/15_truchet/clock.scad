// 15 · TRUCHET — "the clock as a labyrinth"
// Smith's quarter-arc Truchet tiles (10 mm) clipped to a circle: every tile
// is one of two orientations, chosen by a seeded random sequence, and the
// arcs join into endless meandering paths. Change SEED and every clock is
// unique, yet always reproducible. Twelve tiles at the hour positions are
// "closed" into solid discs; the hub is a quiet, tile-free centre.
include <../../lib/clock.scad>

PART   = "assembly";   // plate | paths | hour | minute | second | foot | foot_key
SEED   = 1704;         // Sébastien Truchet's memoir on tilings, 1704
R      = 118;
PLATE  = HUB_T;
FACE_Z = PLATE;
T      = 10;           // tile size
W      = 1.8;          // path width
RELIEF = 1.4;
N      = ceil(2 * R / T);
FLIP   = rands(0, 1, N * N, SEED);
HOUR_P = [for (h = [0:11]) polar(103, hour_ang(h))];

function near_hour(c) = min([for (p = HOUR_P) norm(c - p)]) < T * 0.75;

module tile(i, j) {
    c = [-R + (i + 0.5) * T, -R + (j + 0.5) * T];
    translate(c) rotate(FLIP[i * N + j] > 0.5 ? 90 : 0)
        intersection() {
            square(T, center = true);
            union() {
                translate([-T/2, -T/2]) ring2d(T/2 + W/2, T/2 - W/2);
                translate([ T/2,  T/2]) ring2d(T/2 + W/2, T/2 - W/2);
            }
        }
}
module paths2d() {
    intersection() {
        circle(r = R - 4, $fn = 240);
        difference() {
            union() for (i = [0:N-1], j = [0:N-1])
                let(c = [-R + (i + 0.5) * T, -R + (j + 0.5) * T])
                if (norm(c) > 22 && norm(c) < R + T && !near_hour(c)) tile(i, j);
            circle(r = 22, $fn = 96);
        }
    }
    ring2d(R, R - 2.4);                               // rim
    ring2d(23.2, 21.6);                               // quiet-centre boundary
    for (p = HOUR_P) translate(p) circle(d = 8.5, $fn = 48);   // closed tiles = hours
}

module plate() {
    difference() {
        cylinder(r = R, h = PLATE, $fn = 240);
        movement_cut(FACE_Z, pocket = false);
        feet_sockets(72, 3, 0);
    }
}
module paths() { translate([0, 0, PLATE - 0.01]) linear_extrude(RELIEF) paths2d(); }

module hour_hand()   { hand("baton",  "hour",   58, 5.5); }
module minute_hand() { hand("baton",  "minute", 92, 3.8); }
module second_hand() { hand("needle", "second", 94, 1.2, t = 0.8); }

if (PART == "plate")    plate();
if (PART == "paths")    paths();
if (PART == "hour")     hour_hand();
if (PART == "minute")   minute_hand();
if (PART == "second")   second_hand();
if (PART == "foot")     foot(false);
if (PART == "foot_key") foot(true);
if (PART == "assembly") {
    color("#B5523B") plate();
    color("#F3EBDD") paths();
    color("#1E1E1E") place_hand(304.75, FACE_Z + HOUR_Z) hour_hand();
    color("#1E1E1E") place_hand(57, FACE_Z + MIN_Z) minute_hand();
    color("#F3EBDD") place_hand(180, FACE_Z + SEC_Z) second_hand();
}
