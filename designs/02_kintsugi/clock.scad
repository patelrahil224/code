// 02 · KINTSUGI — "the clock as a repaired heirloom"
// A Voronoi fracture radiating from the impact point at the shaft
// (tools/gen_kintsugi.py). Charcoal "stoneware" shards stand on a gold
// base; the 1.8 mm seams between them are the gold repair. Shards near the
// impact are small and low, rim shards are large and stand proud (outside
// the hand sweep). Twelve gold inlay bars cut through the rim shards.
// TRIZ 1 Segmentation + 40 Composite; wabi-sabi / shibui.
include <../../lib/clock.scad>
include <shards.scad>

PART   = "assembly";   // shards | gold | hour | minute | second | foot | foot_key
R      = 120;
BASE   = 2.0;          // gold base plate
FACE_Z = BASE + 1.0;   // hub shards are 1.0 mm -> 3.0 at the shaft
SEAM   = 0.9;          // half seam width (seam = 1.8 mm)
BEVEL  = 0.6;
SLOT_R = 107;

module shard_solid(e) {
    p = e[0]; h = e[1];
    translate([0, 0, BASE]) {
        linear_extrude(h - BEVEL) offset(delta = -SEAM) polygon(p[0], p[1]);
        translate([0, 0, h - BEVEL - 0.001])
            linear_extrude(BEVEL) offset(delta = -SEAM - 0.55) polygon(p[0], p[1]);
    }
}
module all_shards() { for (e = SHARDS) shard_solid(e); }

module slots() {
    at_hours(SLOT_R) translate([0, 0, BASE - 0.5])
        linear_extrude(10) hull() {
            translate([-6, 0]) circle(d = 2.4, $fn = 16);
            translate([ 6, 0]) circle(d = 2.4, $fn = 16);
        }
}

module shards() {
    difference() { all_shards(); slots(); movement_cut(FACE_Z, pocket = false); }
}
module gold() {
    difference() {
        cylinder(r = R, h = BASE, $fn = 240);
        movement_cut(FACE_Z, pocket = false);
        feet_sockets(78, 3, 0);
    }
    intersection() { all_shards(); slots(); }
}

module hour_hand()   { hand("baton",  "hour",   62, 5.5); }
module minute_hand() { hand("baton",  "minute", 90, 3.6); }
module second_hand() { hand("needle", "second", 92, 1.6, t = 0.8); }

if (PART == "shards")   shards();
if (PART == "gold")     gold();
if (PART == "hour")     hour_hand();
if (PART == "minute")   minute_hand();
if (PART == "second")   second_hand();
if (PART == "foot")     foot(false);
if (PART == "foot_key") foot(true);
if (PART == "assembly") {
    color("#2E2C2B") shards();
    color("#B8892A") gold();
    color("#B8892A") place_hand(304.75, FACE_Z + HOUR_Z) hour_hand();
    color("#B8892A") place_hand(57, FACE_Z + MIN_Z) minute_hand();
    color("#EEE7D8") place_hand(180, FACE_Z + SEC_Z) second_hand();
}
