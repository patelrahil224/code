// 09 · VIBRATION — "the clock as an optical event"
// After Soto's vibration works, tuned like a radio. The back plate carries 180
// straight white rays on black; a grille with 180 bent rays floats 3.7 mm in
// front. The bend is 7° of twist plus a twelve-lobed ripple, so the moiré
// fringes settle into scalloped rings: the twelve lobes ARE the hours, and
// they crawl as you walk past (TRIZ 17 Another dimension = parallax).
// The grille's top is the face datum; a hollow square platform lifts the
// hub to it while keeping exactly 3.0 mm of material at the shaft.
include <../../lib/clock.scad>

PART    = "assembly";  // plate | rays | grille | pins | hour | minute | second | foot | foot_key
R       = 120;
PLATE   = 3.0;
GAP_TOP = 7.5;         // underside of the grille
GR_T    = 1.5;         // grille thickness
FACE_Z  = GAP_TOP + GR_T;   // 9.0
PLAT    = 64;          // hub platform (square) that carries the grille hub
POST_R  = 114;
NRAY    = 180;
RG0 = 45.5;  RG1 = 110; // bent field
TWIST   = 7.0;         // degrees over the field: 3.5 fringes
LOBE    = 1.5;         // ripple amplitude, degrees
BAR     = 1.08;        // bar width, degrees

module plate() {
    difference() {
        union() {
            cylinder(r = R, h = PLATE, $fn = 240);
            translate([-PLAT/2, -PLAT/2, 0]) cube([PLAT, PLAT, GAP_TOP]);
            for (h = [0:11]) rotate(hour_ang(h) + 15) translate([POST_R, 0, 0]) {
                cylinder(d = 7, h = GAP_TOP, $fn = 32);
                cylinder(d = 2.8, h = GAP_TOP + 1.2, $fn = 20);      // locating peg
            }
        }
        movement_cut(FACE_Z, pocket = true);
        feet_sockets(96, 3, 0);
    }
}
module rays() {            // second colour, raised 0.8 on the plate
    translate([0, 0, PLATE]) linear_extrude(0.8) difference() {
        for (i = [0 : NRAY - 1]) let(a = i * 360 / NRAY)
            polygon([polar(46, a - 0.5), polar(110, a - 0.5), polar(110, a + 0.5), polar(46, a + 0.5)]);
        offset(delta = 0.6) square(PLAT, center = true);
        for (h = [0:11]) rotate(hour_ang(h) + 15) translate([POST_R, 0]) circle(d = 8);
    }
}
function bent(a, s) = a + TWIST * s + LOBE * sin(12 * a) * sin(180 * s);
module bent_ray(a) {
    n = 20;
    polygon(concat(
        [for (k = [0:n]) let(s = k / n) polar(RG0 + (RG1 - RG0) * s, bent(a, s) + BAR / 2)],
        [for (k = [n:-1:0]) let(s = k / n) polar(RG0 + (RG1 - RG0) * s, bent(a, s) - BAR / 2)]));
}
module pins2d() { for (h = [0:11]) rotate(hour_ang(h)) translate([POST_R, 0]) circle(d = h % 3 == 0 ? 5.4 : 3.4, $fn = 32); }
module grille() {
    translate([0, 0, GAP_TOP]) difference() {
        linear_extrude(GR_T) union() {
            circle(r = 46.5, $fn = 180);                     // hub disc
            ring2d(118.5, 109.5);                            // outer ring
            for (i = [0 : NRAY - 1]) bent_ray(i * 360 / NRAY);
        }
        for (h = [0:11]) rotate(hour_ang(h) + 15) translate([POST_R, 0, -1]) cylinder(d = 3.1, h = 2.4, $fn = 20);
        translate([0, 0, GR_T - 0.6]) linear_extrude(2) pins2d();
        movement_cut(GR_T + 1, pocket = false);
    }
}
module pins() { translate([0, 0, FACE_Z - 0.6]) linear_extrude(0.6) pins2d(); }

module hour_hand()   { hand("baton",    "hour",   56, 7.0); }
module minute_hand() { hand("baton",    "minute", 96, 4.8); }
module second_hand() { hand("lollipop", "second", 100, 6, t = 0.8); }

if (PART == "plate")    plate();
if (PART == "rays")     rays();
if (PART == "grille")   grille();
if (PART == "pins")     pins();
if (PART == "hour")     hour_hand();
if (PART == "minute")   minute_hand();
if (PART == "second")   second_hand();
if (PART == "foot")     foot(false);
if (PART == "foot_key") foot(true);
if (PART == "assembly") {
    color("#141414") plate();
    color("#F5F5F2") rays();
    color("#F5F5F2") grille();
    color("#E3221B") pins();
    color("#E3221B") place_hand(304.75, FACE_Z + HOUR_Z) hour_hand();
    color("#E3221B") place_hand(57, FACE_Z + MIN_Z) minute_hand();
    color("#141414") place_hand(180, FACE_Z + SEC_Z) second_hand();
}
