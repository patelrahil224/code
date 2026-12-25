// 01 ECLIPSE: the stand as a sunset.
// A gold ring (the sun) carries the puck at its centre and sinks into an
// ink-blue horizon block. Ring, hub and puck share one centre; the horizon
// is one chord. The ring prints flat; the horizon prints on its base.
include <../../lib/magstand.scad>

PART = "ring";            // ring | horizon | none

// ---- parameters
C        = [0, 0, 108];   // head face centre (world)
RECLINE  = 18;            // degrees back from vertical
R_OUT    = 104;            // sun: outer radius
R_IN     = 93;            //      inner radius
HUB_R    = 38;
RAYS     = 24;            // long rays (hub -> ring); 6 o'clock left free for the cable
RAY_W    = [2.2, 5.0];    // width at the hub, at the ring
SHORT_R0 = 58;            // short rays start here, between the long ones
RAY_Z1   = -9;            // rays sit 3 mm behind the ring and hub faces
PLATE_Z0 = -15;           // ring plate, head frame z (back)
PLATE_Z1 = -6;            //                         (front)
Z_HORIZON = 42;           // world height of the horizon (top of the block)
BLOCK_W  = 228;
BLOCK_D  = 78;            // from the front foot line backward
BLOCK_R  = 8;             // plan corner radius
LIP      = -4;            // block front face, head frame z (2 mm proud of the ring)
TENON    = [8, 6, 15];    // width (x), thickness (head z), length below the horizon
CLR      = 0.2;
CABLE_HOLE = 7.5;

// ---- derived
n  = head_normal(RECLINE);
up = head_up(RECLINE);
// head-frame y of the horizon at the ring plate's mid-thickness
zm = (PLATE_Z0 + PLATE_Z1) / 2;
Y_H = (Z_HORIZON - C[2] - zm * n[2]) / up[2];
X_T = sqrt(pow((R_OUT + R_IN) / 2, 2) - Y_H * Y_H);     // tenon x, on the band's midline
// world y of the lip plane at height z
function lip_y(z) = C[1] + (z - C[2] - LIP * n[2]) / up[2] * up[1] + LIP * n[1];
Y_FRONT = lip_y(0);
Y_BACK  = Y_FRONT + BLOCK_D;
// cable: notch -> down in front of the hub -> back through the 6 o'clock gap -> down
P_BEHIND = head_pt(C, RECLINE, [0, -47, -21]);
CABLE = [head_pt(C, RECLINE, [0, -33, -1.4]),
         head_pt(C, RECLINE, [0, -44, -1.6]),
         head_pt(C, RECLINE, [0, -47, -8]),
         P_BEHIND,
         [0, P_BEHIND[1], Z_HORIZON + 3],
         [0, P_BEHIND[1], 3.2],
         [0, Y_BACK + 12, 3.2]];

iface_echo(C, RECLINE, CABLE);

// ---- ring (head frame)
module ring_2d() {
    difference() { circle(R_OUT, $fn = 240); circle(R_IN, $fn = 240); }
    circle(HUB_R);
}
module ray(r0, w0) {
    polygon([[r0, -w0 / 2], [R_IN + 1, -RAY_W[1] / 2], [R_IN + 1, RAY_W[1] / 2], [r0, w0 / 2]]);
}
module rays_2d() {
    for (i = [0 : RAYS - 1]) {
        a = i * 360 / RAYS;
        if (a != 270) rotate(a) ray(HUB_R - 2, RAY_W[0]);
        rotate(a + 180 / RAYS) ray(SHORT_R0, RAY_W[0] + (RAY_W[1] - RAY_W[0]) * (SHORT_R0 - HUB_R) / (R_IN - HUB_R));
    }
}
module tenons_local(clr = 0) {
    for (s = [-1, 1])
        translate([s * X_T - TENON[0] / 2 - clr, Y_H - TENON[2] - clr, PLATE_Z0 - clr])
            cube([TENON[0] + 2 * clr, TENON[2] + 6, TENON[1] + 2 * clr]);
}
module ring() {
    difference() {
        union() {
            intersection() {
                place_head(C, RECLINE) {
                    translate([0, 0, PLATE_Z0]) linear_extrude(PLATE_Z1 - PLATE_Z0) ring_2d();
                    translate([0, 0, PLATE_Z0]) linear_extrude(RAY_Z1 - PLATE_Z0) rays_2d();
                    translate([0, 0, PLATE_Z1 - 0.01]) cylinder(r = BOSS_R, h = -PLATE_Z1 + 0.01);
                }
                translate([-500, -500, Z_HORIZON]) cube(1000);
            }
            intersection() {   // tenons below the horizon, cut to the band
                place_head(C, RECLINE) tenons_local();
                place_head(C, RECLINE) translate([0, 0, PLATE_Z0 - 1]) linear_extrude(20)
                    difference() { circle(R_OUT + 20); circle(R_IN - 20); }
            }
        }
        place_head(C, RECLINE) {
            head_cuts();
            translate([0, 0, PLATE_Z0 - 1]) cylinder(d = PUSH_D, h = 30);   // push-out through the plate
        }
    }
}

// ---- horizon (world)
module block_2d() {
    translate([-BLOCK_W / 2 + BLOCK_R, Y_FRONT - 40 + BLOCK_R])
        offset(r = BLOCK_R) square([BLOCK_W - 2 * BLOCK_R, Y_BACK - Y_FRONT + 40 - 2 * BLOCK_R]);
}
module horizon() {
    difference() {
        intersection() {
            hull() {   // 0.6 mm 45-degree chamfer at the bottom edge (elephant foot)
                linear_extrude(0.01) offset(delta = -0.6) block_2d();
                translate([0, 0, 0.6]) linear_extrude(Z_HORIZON - 0.6) block_2d();
            }
            // front face: the lip plane, leaning back with the ring
            place_head(C, RECLINE) translate([-500, -500, -500]) cube([1000, 1000, 500 + LIP]);
        }
        place_head(C, RECLINE) tenons_local(CLR);
        // cable: vertical hole, then a groove under the block to the back
        translate([0, P_BEHIND[1], -1]) cylinder(d = CABLE_HOLE, h = Z_HORIZON + 2);
        translate([-3.5, P_BEHIND[1], -1]) cube([7, Y_BACK - P_BEHIND[1] + 10, 7]);
    }
}

if (PART == "ring") ring();
if (PART == "horizon") horizon();
