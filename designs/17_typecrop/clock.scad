// 17 · TYPECROP — "the clock as a poster"
// International Typographic Style: four oversized grotesque numerals run off
// the edges of a square sheet, so the crop — not the numeral — makes the
// composition. All type is a flush AMS inlay (the hands glide over it);
// the eight minor hours are small squares; printer's crop marks sit in
// the corners. One red: the 12.
include <../../lib/clock.scad>

PART   = "assembly";   // paper | ink | red | hour | minute | second | foot | foot_key
HALF   = 118;
PLATE  = HUB_T;
FACE_Z = PLATE;
INLAY  = 1.0;
FONT   = "Liberation Sans:style=Bold";
SZ     = 112;

module sheet2d() { square(2 * HALF, center = true); }
module numeral(s, pos, rot = 0) {
    intersection() {
        translate(pos) rotate(rot) text(s, size = SZ, font = FONT, halign = "center", valign = "center", spacing = 0.92);
        offset(delta = -0.01) sheet2d();
    }
}
module twelve2d() { numeral("12", [0, HALF - 32]); }
module others2d() {
    numeral("3", [HALF - 14, 0]);
    numeral("6", [0, -HALF + 20]);
    numeral("9", [-HALF + 14, 0]);
}
module minors2d() {
    difference() {
        for (h = [1,2,4,5,7,8,10,11]) rotate(hour_ang(h)) translate([92, 0]) square(5.2, center = true);
        offset(delta = 1.2) { twelve2d(); others2d(); }
    }
}
module cropmarks2d() {
    for (sx = [-1, 1], sy = [-1, 1]) translate([sx * (HALF - 9), sy * (HALF - 9)]) {
        square([10, 0.8], center = true); square([0.8, 10], center = true);
    }
}
module ink2d() {
    difference() {
        union() { others2d(); minors2d(); difference() { cropmarks2d(); offset(delta = 1) { twelve2d(); others2d(); } } }
        twelve2d();          // red wins where the 12 meets the 3 / 9
    }
}

module inlay(shape2d_id) {
    translate([0, 0, PLATE - INLAY]) linear_extrude(INLAY)
        difference() {
            if (shape2d_id == 0) twelve2d(); else ink2d();
            circle(r = 7, $fn = 48);
        }
}
module paper() {
    difference() {
        translate([-HALF, -HALF, 0]) cube([2 * HALF, 2 * HALF, PLATE]);
        translate([0, 0, PLATE - INLAY]) linear_extrude(2) { twelve2d(); ink2d(); }
        movement_cut(FACE_Z, pocket = false);
        feet_sockets(80, 3, 0);
    }
}

module hour_hand()   { hand("baton",  "hour",   62, 6.0); }
module minute_hand() { hand("baton",  "minute", 96, 4.2); }
module second_hand() { hand("needle", "second", 100, 1.4, t = 0.8); }

if (PART == "paper")    paper();
if (PART == "ink")      inlay(1);
if (PART == "red")      inlay(0);
if (PART == "hour")     hour_hand();
if (PART == "minute")   minute_hand();
if (PART == "second")   second_hand();
if (PART == "foot")     foot(false);
if (PART == "foot_key") foot(true);
if (PART == "assembly") {
    color("#F3F0E8") paper();
    color("#161616") inlay(1);
    color("#E1251B") inlay(0);
    color("#161616") place_hand(304.75, FACE_Z + HOUR_Z) hour_hand();
    color("#161616") place_hand(57, FACE_Z + MIN_Z) minute_hand();
    color("#E1251B") place_hand(180, FACE_Z + SEC_Z) second_hand();
}
