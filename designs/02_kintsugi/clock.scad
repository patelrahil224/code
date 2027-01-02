// 02 · KINTSUGI — "the clock as a repaired heirloom"
// A shallow glazed dish, broken by one off-centre blow (tools/gen_kintsugi.py)
// and mended with gold: the seams are raised 0.5 mm like lacquer, wider near
// the blow, pooled where cracks meet. Two shards were called in from another
// vessel (yobitsugi). Twelve gold drops on the coved rim are the hours.
// TRIZ 1 Segmentation + 40 Composite; wabi-sabi / shibui.
include <../../lib/clock.scad>
include <shards.scad>

PART   = "assembly";   // shards | patch | gold | hour | minute | second | foot | foot_key
R      = 120;
FACE_Z = HUB_T;        // flat of the dish
WELL   = 97;           // flat radius (outside the hand sweep the rim climbs)
RIM_H  = 11;           // rim height above the back
GLAZE  = 1.2;          // depth of the glaze colour; gold lies under it
SEAM_H = 0.5;          // the mend stands proud
DROP_R = 107;          // hour drops
DROP_D = 4.4;

// dish profile lifted by dz: flat well, coved rim, rounded lip
function cove(t) = [WELL + (R - 3 - WELL) * sin(t), FACE_Z + (RIM_H - 2 - FACE_Z) * (1 - cos(t))];
module dish(dz = 0) {
    rotate_extrude($fn = 240) polygon(concat([[0, 0], [R, 0], [R, RIM_H - 3.5 + dz]],
        [for (a = [0 : 15 : 90]) [R - 3 + 3 * cos(a), RIM_H - 3.5 + dz + 2.2 * sin(a)]],
        [for (t = [84 : -6 : 0]) cove(t) + [0, dz]], [[0, FACE_Z + dz]]));
}
module glaze(list) {       // the coloured skin of the dish inside the given shards
    difference() {
        intersection() { dish(0); translate([0, 0, 0.6]) linear_extrude(40) for (p = list) polygon(p[0], p[1]); }
        translate([0, 0, -GLAZE]) dish(0);
        drops2();
        movement_cut(FACE_Z, pocket = false);
        feet_sockets(78, 3, 0);       // the pegs reach 0.6 mm into the glaze skin
    }
}
module drops2() { at_hours(DROP_R) translate([0, 0, 0.6]) cylinder(d = DROP_D, h = 40, $fn = 32); }
module gold() {
    difference() {
        union() {
            dish(0);
            // raised seams: everything that is not shard, 0.5 mm proud
            difference() {
                dish(SEAM_H);
                linear_extrude(60) for (l = [SHARDS, PATCH], p = l) polygon(p[0], p[1]);
            }
            intersection() { dish(0.9); at_hours(DROP_R) cylinder(d = DROP_D, h = 40, $fn = 32); }
        }
        // room for the glaze skins
        glaze_room(SHARDS); glaze_room(PATCH);
        movement_cut(FACE_Z, pocket = false);
        translate([0, 0, FACE_Z]) cylinder(d = 15, h = 10);      // flat land for the nut
        feet_sockets(78, 3, 0);
    }
}
module glaze_room(list) {
    difference() {
        intersection() { dish(0); translate([0, 0, 0.6]) linear_extrude(40) for (p = list) polygon(p[0], p[1]); }
        translate([0, 0, -GLAZE]) dish(0);
        drops2();
    }
}

module hour_hand()   { hand("sword",  "hour",   60, 7.5); }
module minute_hand() { hand("sword",  "minute", 88, 6); }
module second_hand() { hand("needle", "second", 90, 1.8, t = 0.8); }

if (PART == "shards")   glaze(SHARDS);
if (PART == "patch")    glaze(PATCH);
if (PART == "gold")     gold();
if (PART == "hour")     hour_hand();
if (PART == "minute")   minute_hand();
if (PART == "second")   second_hand();
if (PART == "foot")     foot(false);
if (PART == "foot_key") foot(true);
if (PART == "assembly") {
    color("#17283F") glaze(SHARDS);
    color("#A9C4B4") glaze(PATCH);
    color("#D9A441") gold();
    color("#F3ECDD") place_hand(304.75, FACE_Z + HOUR_Z) hour_hand();
    color("#F3ECDD") place_hand(57, FACE_Z + MIN_Z) minute_hand();
    color("#D9A441") place_hand(180, FACE_Z + SEC_Z) second_hand();
}
