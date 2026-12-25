// 02 DERRICK: the stand as a crane lifting the phone.
// Cream outrigger base, red diamond-lattice mast and Warren-truss jib,
// graphite counterweight, hook block and head. The phone hangs on the hook.
include <../../lib/magstand.scad>

PART = "base";   // base | mast | jib | counterweight | hook | head | pin | none

// ---- parameters
C        = [0, 0, 112];
RECLINE  = 15;
MAST_Y   = 85;           // mast axis (x = 0)
MAST_W   = 24;  MAST_WALL = 3;
WIN_W    = 13;  WIN_H = 26;   WIN_PITCH = 30;   // diamond windows: sides 26.6 deg from vertical
HUB      = [44, 44, 14];
ARM_W    = 14;  ARM_H = 10;  PAD_D = 26;
PADS     = [[-75, -35], [75, -35], [-60, 172], [60, 172]];
SOCKET   = 6;            // mast socket depth in the hub
JIB_Z    = 200;          // jib bottom
JIB_H    = 30;  JIB_T = 12;  CHORD = 6;  DIAG = 5;
JIB_Y    = [28, 190];
CAP      = [30, 24];     // mast cap: width, height (top at JIB_Z + 12)
CW       = [44, 36, 52]; CW_Y = 150;   // counterweight box, front y
PLATE_T  = 6;            // hook plate
HANGER_W = 12;  HANGER_TOP_Z = 226;
CLR      = 0.2;
TUNNEL   = [7, 6];

// ---- derived
n  = head_normal(RECLINE);
up = head_up(RECLINE);
PZ0 = -HEAD_T - PLATE_T;  PZ1 = -HEAD_T;          // hook plate, head frame z
PZM = (PZ0 + PZ1) / 2;
HANGER_TOP_Y = (HANGER_TOP_Z - C[2] - PZM * n[2]) / up[2];   // head-frame y of the hanger top
P_HANG = head_pt(C, RECLINE, [0, -42, -1.6]);
CABLE = [head_pt(C, RECLINE, [0, -32, -1.4]), P_HANG,
         [0, P_HANG[1], 2.6], [0, 215, 2.6]];
iface_echo(C, RECLINE, CABLE);

// ---- base: hub + four outrigger arms + pads, cable tunnel under the hub
module base() {
    difference() {
        union() {
            translate([-HUB[0] / 2, MAST_Y - HUB[1] / 2, 0]) cube(HUB);
            for (p = PADS) {
                hull() {
                    translate([0, MAST_Y, 0]) cylinder(d = ARM_W, h = ARM_H, $fn = 32);
                    translate([p[0], p[1], 0]) cylinder(d = ARM_W, h = ARM_H, $fn = 32);
                }
                translate([p[0], p[1], 0]) cylinder(d = PAD_D, h = ARM_H, $fn = 64);
            }
        }
        // mast socket
        translate([-MAST_W / 2 - CLR, MAST_Y - MAST_W / 2 - CLR, HUB[2] - SOCKET])
            cube([MAST_W + 2 * CLR, MAST_W + 2 * CLR, SOCKET + 1]);
        // cable tunnel along y under the hub
        translate([-TUNNEL[0] / 2, MAST_Y - 60, -1]) cube([TUNNEL[0], 120, TUNNEL[1] + 1]);
        // elephant-foot chamfer: 0.6 mm cut around the bottom edge
        translate([0, 0, -0.01]) linear_extrude(0.6, scale = 1) difference() {
            square(600, center = true);
            offset(delta = -0.6) projection() base_body();
        }
    }
}
module base_body() {
    translate([-HUB[0] / 2, MAST_Y - HUB[1] / 2, 0]) cube(HUB);
    for (p = PADS) {
        hull() {
            translate([0, MAST_Y, 0]) cylinder(d = ARM_W, h = 1, $fn = 32);
            translate([p[0], p[1], 0]) cylinder(d = ARM_W, h = 1, $fn = 32);
        }
        translate([p[0], p[1], 0]) cylinder(d = PAD_D, h = 1, $fn = 64);
    }
}

// ---- mast: square lattice tube + cap with the jib slot
MAST_Z0 = HUB[2] - SOCKET;
CAP_Z1  = JIB_Z + 12;
CAP_Z0  = CAP_Z1 - CAP[1];
module diamond(w, h) { polygon([[0, -h / 2], [w / 2, 0], [0, h / 2], [-w / 2, 0]]); }
module mast() {
    translate([0, MAST_Y, 0]) difference() {
        union() {
            translate([-MAST_W / 2, -MAST_W / 2, MAST_Z0]) cube([MAST_W, MAST_W, CAP_Z0 - MAST_Z0 + 0.01]);
            // cap: 45-degree flare from the tube to the cap block
            hull() {
                translate([-MAST_W / 2, -MAST_W / 2, CAP_Z0]) cube([MAST_W, MAST_W, 0.01]);
                translate([-CAP[0] / 2, -CAP[0] / 2, CAP_Z0 + (CAP[0] - MAST_W) / 2]) cube([CAP[0], CAP[0], 0.01]);
            }
            translate([-CAP[0] / 2, -CAP[0] / 2, CAP_Z0 + (CAP[0] - MAST_W) / 2]) cube([CAP[0], CAP[0], CAP_Z1 - CAP_Z0 - (CAP[0] - MAST_W) / 2]);
        }
        // hollow tube: solid in the socket (bed contact), pyramid roof (no bridge)
        hull() {
            translate([-MAST_W / 2 + MAST_WALL, -MAST_W / 2 + MAST_WALL, MAST_Z0 + SOCKET])
                cube([MAST_W - 2 * MAST_WALL, MAST_W - 2 * MAST_WALL, CAP_Z0 - MAST_Z0 - SOCKET - 4]);
            translate([0, 0, CAP_Z0 - 4 + (MAST_W - 2 * MAST_WALL) / 2]) cube(0.1, center = true);
        }
        // diamond windows on all four faces, staggered between x and y faces
        for (z = [MAST_Z0 + SOCKET + 22 : WIN_PITCH : CAP_Z0 - 26]) {
            translate([0, 0, z]) rotate([90, 0, 0]) linear_extrude(MAST_W + 2, center = true) diamond(WIN_W, WIN_H);
            translate([0, 0, z + WIN_PITCH / 2]) rotate([90, 0, 90]) linear_extrude(MAST_W + 2, center = true) diamond(WIN_W, WIN_H);
        }
        // jib slot through the cap along y
        translate([-JIB_T / 2 - CLR, -50, JIB_Z]) cube([JIB_T + 2 * CLR, 100, 50]);
    }
}

// ---- jib: Warren truss in the y-z plane, JIB_T thick in x
module jib_2d() {
    y0 = JIB_Y[0]; y1 = JIB_Y[1];
    translate([y0, JIB_Z]) square([y1 - y0, CHORD]);                      // bottom chord
    translate([y0, JIB_Z + JIB_H - CHORD]) square([y1 - y0, CHORD]);      // top chord
    translate([y0, JIB_Z]) square([22, JIB_H]);                            // tip block (hanger)
    translate([y1 - 40, JIB_Z]) square([40, JIB_H]);                       // rear block (counterweight)
    translate([MAST_Y - CAP[0] / 2, JIB_Z]) square([CAP[0], JIB_H]);      // over the mast
    // diagonals
    n_p = 6;
    for (i = [0 : n_p - 1]) {
        a = y0 + 22 + i * (y1 - 40 - y0 - 22) / n_p;
        b = a + (y1 - 40 - y0 - 22) / n_p;
        if (i % 2 == 0) hull() { translate([a, JIB_Z + 1]) square([DIAG, 1]); translate([b - DIAG, JIB_Z + JIB_H - 2]) square([DIAG, 1]); }
        else            hull() { translate([a, JIB_Z + JIB_H - 2]) square([DIAG, 1]); translate([b - DIAG, JIB_Z + 1]) square([DIAG, 1]); }
    }
}
module hanger_local(clr = 0) {   // hanger bar in the head frame
    translate([-HANGER_W / 2 - clr, 30, PZ0 - clr]) cube([HANGER_W + 2 * clr, HANGER_TOP_Y - 30, PLATE_T + 2 * clr]);
}
module jib() {
    difference() {
        intersection() {
            rotate([90, 0, 90]) linear_extrude(JIB_T, center = true) jib_2d();
            // tip cut parallel to the phone plane, 5 mm behind the head face
            place_head(C, RECLINE) translate([-500, -500, -505]) cube([1000, 1000, 500]);
        }
        // hanger slot, through in x
        place_head(C, RECLINE) translate([0, 0, 0]) scale([10, 1, 1]) hanger_local(CLR);
    }
}

// ---- counterweight: box hung over the rear of the jib (slot open at the top)
module counterweight() {
    z0 = JIB_Z + JIB_H + 2 - CW[2];
    difference() {
        translate([-CW[0] / 2, CW_Y, z0]) cube(CW);
        translate([-JIB_T / 2 - CLR, CW_Y - 1, JIB_Z]) cube([JIB_T + 2 * CLR, CW[1] + 2, 60]);
    }
}

// ---- hook block: plate behind the head + hanger, pins go through
module hook_2d() {
    circle(r = 36);
    hull() {
        translate([-30, 10]) square([60, 1]);
        translate([-14, 52]) square([28, 1]);
    }
    translate([-HANGER_W / 2, 30]) square([HANGER_W, HANGER_TOP_Y - 30]);
}
module hook() {
    place_head(C, RECLINE) difference() {
        translate([0, 0, PZ0]) linear_extrude(PLATE_T) hook_2d();
        for (sx = [-1, 1]) translate([sx * PIN_X, 0, PZ0 - 1]) cylinder(d = PIN_D + 2 * PIN_CLR, h = PLATE_T + 2);
        translate([0, 0, PZ0 - 1]) cylinder(d = PUSH_D, h = PLATE_T + 2);
        // a round "sheave" window in the hook block
        translate([0, 40, PZ0 - 1]) cylinder(d = 10, h = PLATE_T + 2);
    }
}

if (PART == "base") base();
if (PART == "mast") mast();
if (PART == "jib") jib();
if (PART == "counterweight") counterweight();
if (PART == "hook") hook();
if (PART == "head") place_head(C, RECLINE) head();
if (PART == "pin") pin();
