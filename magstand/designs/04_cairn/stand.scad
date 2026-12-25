// 04 CAIRN: the stand as a moment of balance.
// Three domed superellipse stones stacked on pins, topped by a standing
// stone whose cut face carries the head. Every stone prints flat side down.
include <../../lib/magstand.scad>

PART = "base_stone";  // base_stone | middle_stone | top_stone | standing_stone | head | pin | none

// ---- parameters
C       = [0, -6, 140];
RECLINE = 22;
LAND    = 0.72;       // landing cut at this share of each dome's height
// stones: [a, b, n, H, profile p, centre x, centre y, turn]
S1 = [70, 56, 2.6, 32, 2.6,  0,  2,  -8];
S2 = [56, 44, 2.4, 28, 2.6, -9, -3,  24];
S3 = [46, 34, 2.8, 24, 2.8,  8, -1, -19];
// standing stone, head frame: [a, b, n, depth T, p, centre y]
SS = [49, 76, 2.3, 38, 1.9, -30];
SS_TURN = 9;          // standing stone outline turned in its own plane
DOWEL = 6.5;          // pin depth each side
DOWEL_X = 12;
J = [0, -4, -16];     // joint y: 1-2, 2-3, 3-standing
CABLE_HOLE = 7.5;
GROOVE = [6.5, 6];    // cable groove in the standing stone's face: width, depth

// ---- derived
n  = head_normal(RECLINE);
up = head_up(RECLINE);
Z1 = LAND * S1[3];  Z2 = Z1 + LAND * S2[3];  Z3 = Z2 + LAND * S3[3];   // landings
// cable: notch -> short groove under the head -> straight through the
// standing stone to its back -> down behind it through the three stones
HOLE_Y = -47;
P_BACK = head_pt(C, RECLINE, [0, HOLE_Y, -HEAD_T - SS[3] - 4]);
CABLE_Y = P_BACK[1];
CABLE = [head_pt(C, RECLINE, [0, -32, -1.4]), head_pt(C, RECLINE, [0, -40, -1.8]),
         head_pt(C, RECLINE, [0, HOLE_Y, -HEAD_T - 3]), P_BACK,
         [0, CABLE_Y, 2.6], [0, CABLE_Y + 70, 2.6]];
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
            place_head(C, RECLINE) rotate([0, 0, SS_TURN]) translate([0, SS[5], -HEAD_T]) mirror([0, 0, 1])
                se_dome(SS[0], SS[1], SS[2], SS[3], SS[4], SS[3] - 0.4);
            translate([-500, -500, Z3]) cube(1000);
        }
        // pins from the head: blind holes into the face, drill point at the end
        place_head(C, RECLINE) for (sx = [-1, 1]) translate([sx * PIN_X, 0, -HEAD_T]) {
            translate([0, 0, -PIN_IN_BODY]) cylinder(d = PIN_D + 2 * PIN_CLR, h = PIN_IN_BODY + 0.01);
            translate([0, 0, -PIN_IN_BODY]) mirror([0, 0, 1]) cylinder(d1 = PIN_D + 2 * PIN_CLR, d2 = 0.2, h = 3.2);
        }
        // cable: short groove under the head flange, then straight through
        place_head(C, RECLINE) {
            translate([-GROOVE[0] / 2, HOLE_Y - GROOVE[0] / 2, -HEAD_T - GROOVE[1]])
                cube([GROOVE[0], -HOLE_Y + GROOVE[0] / 2 - 34, GROOVE[1] + 1]);
            translate([0, HOLE_Y, -HEAD_T - 60]) cylinder(d = CABLE_HOLE, h = 61);
        }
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
