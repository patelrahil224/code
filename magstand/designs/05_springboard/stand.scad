// 05 SPRINGBOARD: the stand as one bent line, drawn twice.
// Two 7 mm PETG ribbons bent along the same clothoid chain (see
// tools/gen_springboard.py): foot on the desk, riser, over the top, and an
// arm that offers the phone forward. The coral head is pinned across both
// arms and a coral toe bar ties the feet. The cable falls through the gap.
include <../../lib/magstand.scad>
include <profile.scad>

PART = "strand_l";   // strand_l | strand_r | toe | head | pin | none

STRAND_W = 22;           // each ribbon (print height)
STRAND_X = PIN_X;        // ribbon centres under the head pins
TOE      = [STRAND_X * 2 + STRAND_W + 6, 14, 7];   // toe bar: x, y, z
TOE_Y    = FOOT_Y[0] + 6;                           // toe bar front edge
C        = [0, HEAD_C_YZ[0], HEAD_C_YZ[1]];
RECLINE  = RECLINE_GEN;

P_DROP = head_pt(C, RECLINE, [0, -42, -1.6]);
CABLE = [head_pt(C, RECLINE, [0, -32, -1.4]), P_DROP,
         [0, P_DROP[1], 2.2], [0, 175, 2.2]];
iface_echo(C, RECLINE, CABLE);

module strand(sx) {
    difference() {
        translate([sx * STRAND_X, 0, 0]) rotate([90, 0, 90]) linear_extrude(STRAND_W, center = true) polygon(PROFILE);
        // head pin and push-out holes through the arm: horizontal in the
        // print pose, teardrops pointing to print-up (world -x)
        place_head(C, RECLINE) translate([sx * PIN_X, 0, -HEAD_T - 20]) teardrop(PIN_D + 2 * PIN_CLR, 21, 180);
        // toe-bar pin hole into the top of the foot
        translate([sx * STRAND_X, TOE_Y + TOE[1] / 2, BAND_T - PIN_IN_BODY + 0.01]) teardrop(PIN_D + 2 * PIN_CLR, PIN_IN_BODY, 180);
    }
}
module toe() {
    difference() {
        translate([-TOE[0] / 2, TOE_Y, BAND_T]) hull() {
            translate([TOE[1] / 2, TOE[1] / 2, 0]) cylinder(d = TOE[1], h = TOE[2]);
            translate([TOE[0] - TOE[1] / 2, TOE[1] / 2, 0]) cylinder(d = TOE[1], h = TOE[2]);
        }
        for (sx = [-1, 1]) translate([sx * STRAND_X, TOE_Y + TOE[1] / 2, BAND_T - 1]) cylinder(d = PIN_D + 2 * PIN_CLR, h = TOE[2] + 2);
    }
}

if (PART == "strand_l") strand(-1);
if (PART == "strand_r") strand(1);
if (PART == "toe") toe();
if (PART == "head") place_head(C, RECLINE) head();
if (PART == "pin") pin();
