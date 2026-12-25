// 04 · TERRAIN — "the clock as a landscape" (an atoll)
// A height field (tools/gen_terrain.py) cut into 1 mm contour terraces:
// lagoon at the centre (the hub sits in calm water), low islands under the
// hands, and a mountain ring whose twelve summits are the hours. Terraces
// are grouped into hypsometric AMS colour bands (TRIZ 32 Colour change).
include <../../lib/clock.scad>
include <terrain.scad>

PART   = "assembly";  // water | green | sand | snow | hour | minute | second | foot | foot_key
R      = 120;
PLATE  = HUB_T;
FACE_Z = PLATE;
STEP   = 1.0;
BANDS  = [[0, 2], [3, 6], [7, 11]];   // level index ranges per colour

module level(k) {
    translate([0, 0, PLATE + k * STEP]) linear_extrude(STEP)
        for (p = LEVELS[k]) polygon(p[0], p[1]);
}
module band(b) { for (k = [BANDS[b][0] : min(BANDS[b][1], len(LEVELS) - 1)]) level(k); }

module water() {
    difference() {
        union() {
            cylinder(r = R, h = PLATE, $fn = 240);
            // shoreline ripple rings in the lagoon (0.4 mm, under the hands)
            translate([0, 0, PLATE - 0.01]) linear_extrude(0.41) difference() {
                for (r = [36 : 5 : 52]) ring2d(r + 0.5, r - 0.5);
                for (p = LEVELS[0]) polygon(p[0], p[1]);     // islands sit on bare plate
            }
        }
        movement_cut(FACE_Z, pocket = false);
        feet_sockets(70, 3, 0);
    }
}

module hour_hand()   { hand("baton",    "hour",   58, 5.0); }
module minute_hand() { hand("baton",    "minute", 86, 3.4); }
module second_hand() { hand("lollipop", "second", 88, 4.5, t = 0.8); }

if (PART == "water")    water();
if (PART == "green")    band(0);
if (PART == "sand")     band(1);
if (PART == "snow")     band(2);
if (PART == "hour")     hour_hand();
if (PART == "minute")   minute_hand();
if (PART == "second")   second_hand();
if (PART == "foot")     foot(false);
if (PART == "foot_key") foot(true);
if (PART == "assembly") {
    color("#2F6F8F") water();
    color("#7FA36B") band(0);
    color("#C9B48A") band(1);
    color("#F2F0EA") band(2);
    color("#232323") place_hand(304.75, FACE_Z + HOUR_Z) hour_hand();
    color("#232323") place_hand(57, FACE_Z + MIN_Z) minute_hand();
    color("#D9502E") place_hand(180, FACE_Z + SEC_Z) second_hand();
}
