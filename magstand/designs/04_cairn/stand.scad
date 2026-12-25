// 04 CAIRN: the stand as a moment of balance.
// Three domed superellipse stones stacked on pins, topped by a standing
// stone whose cut face carries the head. Every stone prints flat side down.
include <../../lib/magstand.scad>

PART = "base_stone";  // base_stone | middle_stone | top_stone | standing_stone | head | pin | none

// ---- parameters
C       = [0, -6, 118];
RECLINE = 22;
LAND    = 0.72;       // landing cut at this share of each dome's height
// stones: [a, b, n, H, profile p, centre x, centre y, turn]
S1 = [62, 50, 2.6, 26, 2.6,  0,  0,  -8];
S2 = [50, 36, 2.4, 22, 2.6, -3, -6,  14];
S3 = [42, 26, 2.8, 18, 2.8,  2, -6, -12];
// standing stone, head frame: [a, b, n, depth T, p, centre y]
SS = [54, 72, 2.5, 26, 2.2, -22];
DOWEL = 6.5;          // pin depth each side
DOWEL_X = 12;
J = [-3, -6, -12];    // joint y: 1-2, 2-3, 3-standing
CABLE_HOLE = 7.5;
GROOVE = [6.5, 6];    // cable groove in the standing stone's face: width, depth

// ---- derived
n  = head_normal(RECLINE);
up = head_up(RECLINE);
Z1 = LAND * S1[3];  Z2 = Z1 + LAND * S2[3];  Z3 = Z2 + LAND * S3[3];   // landings
GZ = -HEAD_T - GROOVE[1] / 2 - 0.5;                       // cable centre in the groove
YB = (Z3 - C[2] - GZ * n[2]) / up[2];                       // head-frame y where the groove meets Z3
P_EXIT = head_pt(C, RECLINE, [0, YB, GZ]);
CABLE_Y = P_EXIT[1];
CABLE = [head_pt(C, RECLINE, [0, -32, -1.4]), head_pt(C, RECLINE, [0, -40, -1.8]),
         head_pt(C, RECLINE, [0, -52, GZ]), P_EXIT,
         [0, CABLE_Y, 2.6], [0, 80, 2.6]];
iface_echo(C, RECLINE, CABLE);

module stone(S, z0) {
    translate([S[5], S[6], z0]) rotate(S[7]) se_dome(S[0], S[1], S[2], S[3], S[4], LAND * S[3]);
}
module dowels(y, z, up_ = true) {   // pin holes at a joint plane z
    for (sx = [-1, 1]) translate([sx * DOWEL_X, y, z]) {
        if (up_) {   // hole going up from the plane, drill point on top
            translate([0, 0, -0.01]) cylinder(d = PIN_D + 2 * PIN_CLR, h = DOWEL + 0.01);
            translate([0, 0, DOWEL]) cylinder(d1 = PIN_D + 2 * PIN_CLR, d2 = 0.2, h = 3.2);
        } else translate([0, 0, -DOWEL]) cylinder(d = PIN_D + 2 * PIN_CLR, h = DOWEL + 0.01);
    }
}
module cable_hole(z0, z1) { translate([0, CABLE_Y, z0 - 1]) cylinder(d = CABLE_HOLE, h = z1 - z0 + 2); }

module base_stone() {
    difference() {
        stone(S1, 0);
        dowels(J[0], Z1, false);
        cable_hole(0, Z1);
        translate([-3.5, CABLE_Y, -1]) cube([7, 80, 6]);
    }
}
module middle_stone() {
    difference() { stone(S2, Z1); dowels(J[0], Z1, true); dowels(J[1], Z2, false); cable_hole(Z1, Z2); }
}
module top_stone() {
    difference() { stone(S3, Z2); dowels(J[1], Z2, true); dowels(J[2], Z3, false); cable_hole(Z2, Z3); }
}
module standing_stone() {
    difference() {
        intersection() {
            place_head(C, RECLINE) translate([0, SS[5], -HEAD_T]) mirror([0, 0, 1])
                se_dome(SS[0], SS[1], SS[2], SS[3], SS[4], SS[3] - 0.4);
            translate([-500, -500, Z3]) cube(1000);
        }
        // pins from the head: blind holes into the face, drill point at the end
        place_head(C, RECLINE) for (sx = [-1, 1]) translate([sx * PIN_X, 0, -HEAD_T]) {
            translate([0, 0, -PIN_IN_BODY]) cylinder(d = PIN_D + 2 * PIN_CLR, h = PIN_IN_BODY + 0.01);
            translate([0, 0, -PIN_IN_BODY]) mirror([0, 0, 1]) cylinder(d1 = PIN_D + 2 * PIN_CLR, d2 = 0.2, h = 3.2);
        }
        // cable groove down the face, from under the head flange to the cut
        place_head(C, RECLINE) translate([-GROOVE[0] / 2, YB - 20, -HEAD_T - GROOVE[1]])
            cube([GROOVE[0], -YB + 20 - 34, GROOVE[1] + 1]);
        // push-out hole straight through
        place_head(C, RECLINE) translate([0, 0, -HEAD_T - 60]) cylinder(d = PUSH_D, h = 61);
        // dowels to the top stone: vertical in the world, horizontal in the
        // print pose, so teardrops pointing to print-up (+y in the world)
        for (sx = [-1, 1]) translate([sx * DOWEL_X, J[2], Z3 - 0.01])
            teardrop(PIN_D + 2 * PIN_CLR, DOWEL + 0.01, 90);
    }
}

if (PART == "base_stone") base_stone();
if (PART == "middle_stone") middle_stone();
if (PART == "top_stone") top_stone();
if (PART == "standing_stone") standing_stone();
if (PART == "head") place_head(C, RECLINE) head();
if (PART == "pin") pin();
