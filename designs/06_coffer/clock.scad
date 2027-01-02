// 06 · COFFER — "the clock as brutalist architecture"
// A square slab read as a ceiling plan: two rings of twelve stepped
// keystone coffers (Pantheon in plan, Kahn/Breuer in spirit) and four
// corner coffers. The structural ribs between coffers fall exactly on the
// hour angles, so the structure IS the index. Everything is cut DOWN into the
// slab, so the rib tops are the face datum and the hands sweep freely.
// The deepest panels are an ember-orange inlay: light seems to come from
// inside the vault, as if each coffer were a lit room.
include <../../lib/clock.scad>

PART   = "assembly";    // slab | ember | hour | minute | second | foot | foot_key
HALF   = 118;           // slab half-width (236 mm square)
T      = 12;            // slab thickness
FACE_Z = T;
RISER  = 2.5;           // each coffer step: 2.5 mm down, 2.5 mm in
STEPS  = 3;
RIB    = 2.5;           // half rib width
RINGS  = [[44, 76.5], [79, 116.5]];
EMBER_T = 1.0;          // inlay depth in the coffer floors
FLOOR  = T - STEPS * RISER;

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

module ember() {
    translate([0, 0, FLOOR - EMBER_T]) linear_extrude(EMBER_T)
        offset(delta = -(STEPS - 1) * RISER) coffer_regions();
    translate([0, 0, T - 1.6]) linear_extrude(0.6) ring2d(38, 36.6);
}

module slab() {
    difference() {
        translate([-HALF, -HALF, 0]) cube([2 * HALF, 2 * HALF, T]);
        coffers();
        ember();
        // oculus ring engraved around the hub
        translate([0, 0, T - 1]) linear_extrude(2) ring2d(38, 36.6);
        movement_cut(FACE_Z, pocket = true);
        feet_sockets(97, 3, 15);
    }
}

module hour_hand()   { hand("baton", "hour",   62, 7.0); }
module minute_hand() { hand("baton", "minute", 98, 4.6); }
module second_hand() { hand("needle","second", 104, 1.6, t = 0.8); }

if (PART == "slab")     slab();
if (PART == "ember")    ember();
if (PART == "hour")     hour_hand();
if (PART == "minute")   minute_hand();
if (PART == "second")   second_hand();
if (PART == "foot")     foot(false);
if (PART == "foot_key") foot(true);
if (PART == "assembly") {
    color("#D9D0C1") slab();
    color("#DB5A22") ember();
    color("#2B2522") place_hand(304.75, FACE_Z + HOUR_Z) hour_hand();
    color("#2B2522") place_hand(57, FACE_Z + MIN_Z) minute_hand();
    color("#DB5A22") place_hand(180, FACE_Z + SEC_Z) second_hand();
}
