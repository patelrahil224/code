// 05 SPRINGBOARD: the stand as one bent line.
// One 7 mm PETG band, 72 mm wide, bent along a clothoid chain (see
// tools/gen_springboard.py): foot on the desk, riser, over the top, and an
// arm that offers the phone forward. The head is pinned to the arm.
include <../../lib/magstand.scad>
include <profile.scad>

PART = "band";   // band | head | pin | none

W        = 72;           // band width (print height)
GROOVE   = [7, 4];       // cable groove across the top of the foot: width (y), depth
C        = [0, HEAD_C_YZ[0], HEAD_C_YZ[1]];
RECLINE  = RECLINE_GEN;

P_DROP = head_pt(C, RECLINE, [0, -42, -1.6]);
CABLE = [head_pt(C, RECLINE, [0, -32, -1.4]), P_DROP,
         [0, P_DROP[1], BAND_T - GROOVE[1] + 2.1],
         [W / 2 + 6, P_DROP[1], BAND_T - GROOVE[1] + 2.1],
         [W / 2 + 6, P_DROP[1], 2.2],
         [W / 2 + 6, 160, 2.2]];
iface_echo(C, RECLINE, CABLE);

module band() {
    difference() {
        rotate([90, 0, 90]) linear_extrude(W, center = true) polygon(PROFILE);
        // pin, push-out holes through the arm: horizontal in the print pose,
        // teardrops pointing to print-up (world -x)
        place_head(C, RECLINE) {
            for (sx = [-1, 1]) translate([sx * PIN_X, 0, -HEAD_T - 20]) teardrop(PIN_D + 2 * PIN_CLR, 21, 180);
            translate([0, 0, -HEAD_T - 20]) teardrop(PUSH_D, 21, 180);
        }
        // cable groove right across the foot (no end wall: it would face
        // down in the print pose); the cable leaves at the +x side
        translate([-W, P_DROP[1] - GROOVE[0] / 2, BAND_T - GROOVE[1]]) cube([2 * W, GROOVE[0], GROOVE[1] + 1]);
    }
}

if (PART == "band") band();
if (PART == "head") place_head(C, RECLINE) head();
if (PART == "pin") pin();
