// 01 · PHYLLO — "the clock as a seed head"
// Vogel's model of the sunflower: floret n at angle n·137.508°, radius c·√n.
// The head is a shallow bowl: florets are low near the centre (under the
// hands) and swell steeply at the rim. Twelve oversized saffron florets
// carry the hours. No rim, no numerals: the field simply ends (TRIZ 2).
include <../../lib/clock.scad>

PART    = "assembly";  // dial | hours | hour | minute | second | foot | foot_key
R       = 118;         // outer radius of the head
PLATE   = HUB_T;       // 3 mm plate == clamp thickness, no pocket needed
FACE_Z  = PLATE;
C       = 4.35;        // Vogel scale
GOLDEN  = 137.50776;
DZ      = 0.5;         // terrace height of each dome layer
MIN_LEN = 92;          // minute hand length
SWEEP   = MIN_LEN + 6;
HOUR_R  = 108;         // radius of the 12 hour florets
HOUR_DOME = [6.4, 13]; // radius, height

// floret height above the plate as a function of radius (bowl profile)
function fh(r) = r < SWEEP ? 0.6 + 1.35 * (r / SWEEP)
                           : 1.95 + 9.0 * pow((r - SWEEP) / (R - SWEEP), 1.4);
// floret footprint radius grows slightly outward
function fr(r) = 2.1 + 1.0 * (r / R);

N = floor(pow((R - 3) / C, 2));
florets = [for (n = [4:N])
    let(r = C * sqrt(n), a = n * GOLDEN, p = polar(r, a),
        near = min([for (h = [0:11]) norm(p - polar(HOUR_R, hour_ang(h)))]))
    if (near > HOUR_DOME[0] + fr(r) + 0.6) [p, fr(r), fh(r)]];

// terraced dome: layer k is a disc of radius rr·sqrt(1-(z/h)^2)
module dome_field(list, base_z) {
    hmax = max([for (f = list) f[2]]);
    for (k = [0 : ceil(hmax / DZ) - 1]) {
        z = k * DZ;
        translate([0, 0, base_z + z]) linear_extrude(DZ + 0.01)
            for (f = list) if (f[2] > z)
                translate(f[0]) circle(r = f[1] * sqrt(1 - pow(z / f[2], 2)), $fn = 20);
    }
}

module plate() {
    difference() {
        cylinder(r = R, h = PLATE, $fn = 180);
        movement_cut(FACE_Z, pocket = false);
        feet_sockets(80, 3, 0);
    }
}

module dial()  { plate(); dome_field(florets, PLATE); }
module hours() {
    dome_field([for (h = [0:11]) [polar(HOUR_R, hour_ang(h)), HOUR_DOME[0], HOUR_DOME[1]]], PLATE);
}

module hour_hand()   { hand("leaf",   "hour",   66, 7); }
module minute_hand() { hand("needle", "minute", MIN_LEN, 4.2); }
module second_hand() { hand("lollipop","second", 96, 5, t = 0.8); }

if (PART == "dial")     dial();
if (PART == "hours")    hours();
if (PART == "hour")     hour_hand();
if (PART == "minute")   minute_hand();
if (PART == "second")   second_hand();
if (PART == "foot")     foot(false);
if (PART == "foot_key") foot(true);
if (PART == "assembly") {
    color("#EDE6D6") dial();
    color("#E8A317") hours();
    color("#2B2B2B") place_hand(304.75, FACE_Z + HOUR_Z) hour_hand();
    color("#2B2B2B") place_hand(57, FACE_Z + MIN_Z) minute_hand();
    color("#C0392B") place_hand(180, FACE_Z + SEC_Z) second_hand();
}
