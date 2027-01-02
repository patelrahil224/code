// 13 · GNOMON — "the clock as light and shadow"
// Sixty blades sweep out of the hub like a turbine and rise into sails at the
// rim: the twelve hour blades tower (23 mm), the minutes fall away between
// them. They stand on an apricot floor that is only seen as reflected light,
// so the white blades glow from within and the glow moves with the sun
// (TRIZ 15 Dynamics; brise-soleil, sundial).
include <../../lib/clock.scad>

PART   = "assembly";   // floor | blades | hour | minute | second | foot | foot_key
R      = 120;
PLATE  = HUB_T;
FACE_Z = PLATE;
FIN_T  = 1.4;
R_IN   = 27;           // blades start here, ...
R_UP   = 87;           // ... stay under +2 mm up to here (hand sweep), then climb
SWIRL  = 26;           // degrees of sweep from hub to rim
N      = 18;           // segments per blade
function tall(i) = 5 + 18 * pow(0.5 + 0.5 * cos(360 * i / 5), 2.6);
function rs(k) = R_IN + (R - 1.2 - R_IN) * k / N;
function ease(t) = t * t * (3 - 2 * t);
function bh(i, r) = r <= R_UP ? 0.5 + 1.4 * (r - R_IN) / (R_UP - R_IN)
                              : 1.9 + (tall(i) - 1.9) * ease((r - R_UP) / (R - 1.2 - R_UP));
function ba(i, r) = ca(i * 6) + SWIRL * (1 - pow((r - R_IN) / (R - R_IN), 0.8));   // tip lands on its minute

module post(i, k) {
    r = rs(k);
    translate(concat(polar(r, ba(i, r)), [PLATE - 0.01])) cylinder(d = FIN_T, h = bh(i, r) + 0.01, $fn = 10);
}
module blades() {
    difference() {
        union() {
            for (i = [0:59], k = [0 : N - 1]) hull() { post(i, k); post(i, k + 1); }
            translate([0, 0, PLATE]) linear_extrude(0.6) ring2d(R_IN + 1, R_IN - 6);   // collar ties the blades
        }
        translate([0, 0, PLATE - 1]) cylinder(r = R + 5, h = 1);
    }
}
module floor() {
    difference() {
        cylinder(r = R, h = PLATE, $fn = 240);
        movement_cut(FACE_Z, pocket = false);
        feet_sockets(70, 3, 0);
    }
}

module hour_hand()   { hand("baton",  "hour",   54, 6.5); }
module minute_hand() { hand("baton",  "minute", 82, 4.6); }
module second_hand() { hand("needle", "second", 82, 1.8, t = 0.8); }

if (PART == "floor")    floor();
if (PART == "blades")   blades();
if (PART == "hour")     hour_hand();
if (PART == "minute")   minute_hand();
if (PART == "second")   second_hand();
if (PART == "foot")     foot(false);
if (PART == "foot_key") foot(true);
if (PART == "assembly") {
    color("#F08A3C") floor();
    color("#F8F2E7") blades();
    color("#2B2522") place_hand(304.75, FACE_Z + HOUR_Z) hour_hand();
    color("#2B2522") place_hand(57, FACE_Z + MIN_Z) minute_hand();
    color("#F08A3C") place_hand(180, FACE_Z + SEC_Z) second_hand();
}
