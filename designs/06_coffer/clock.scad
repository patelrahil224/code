// 06 · COFFER — "the clock as brutalist architecture"
// A square slab read as a ceiling plan: two rings of twelve stepped
// keystone coffers (Pantheon in plan, Kahn/Breuer in spirit) and four
// corner coffers. The structural ribs between coffers fall exactly on the
// hour angles, so the structure IS the index. Everything is cut DOWN into the
// slab, so the rib tops are the face datum and the hands sweep freely.
include <../../lib/clock.scad>

PART   = "assembly";    // slab | hour | minute | second | foot | foot_key
HALF   = 118;           // slab half-width (236 mm square)
T      = 12;            // slab thickness
FACE_Z = T;
RISER  = 2.5;           // each coffer step: 2.5 mm down, 2.5 mm in
STEPS  = 3;
RIB    = 2.5;           // half rib width
RINGS  = [[44, 76.5], [79, 116.5]];

module sector2d_ring(r0, r1, a0, a1) {
    difference() { sector2d(r1, a0, a1, 32); circle(r = r0, $fn = 120); }
}
module coffer_regions() {
    for (ring = RINGS, h = [0:11])
        offset(delta = -RIB) sector2d_ring(ring[0], ring[1], hour_ang(h) - 30, hour_ang(h));
    // corner coffers
    offset(delta = -RIB) difference() {
        square(2 * (HALF - 1.5), center = true);
        circle(r = RINGS[1][1] + 1.5, $fn = 180);
    }
}
module coffers() {
    for (k = [0 : STEPS - 1])
        translate([0, 0, T - (k + 1) * RISER])
            linear_extrude(RISER * (k + 1) + 1) offset(delta = -k * RISER) coffer_regions();
}

module slab() {
    difference() {
        translate([-HALF, -HALF, 0]) cube([2 * HALF, 2 * HALF, T]);
        coffers();
        // oculus ring engraved around the hub
        translate([0, 0, T - 1]) linear_extrude(2) ring2d(38, 36.6);
        movement_cut(FACE_Z, pocket = true);
        feet_sockets(97, 3, 15);
    }
}

module hour_hand()   { hand("baton", "hour",   64, 6.0); }
module minute_hand() { hand("baton", "minute", 100, 4.0); }
module second_hand() { hand("needle","second", 104, 1.6, t = 0.8); }

if (PART == "slab")     slab();
if (PART == "hour")     hour_hand();
if (PART == "minute")   minute_hand();
if (PART == "second")   second_hand();
if (PART == "foot")     foot(false);
if (PART == "foot_key") foot(true);
if (PART == "assembly") {
    color("#A7A39C") slab();
    color("#2A2A2A") place_hand(304.75, FACE_Z + HOUR_Z) hour_hand();
    color("#E8590C") place_hand(57, FACE_Z + MIN_Z) minute_hand();
    color("#2A2A2A") place_hand(180, FACE_Z + SEC_Z) second_hand();
}
