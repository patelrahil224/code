// 03 SHUKHOV: the stand as a structure made only of straight lines.
// A hyperboloid lattice tower (two families of 16 straight struts, top ring
// turned +-110 deg) on a round plinth; the head rides on a tilted plate
// above the top ring like a dish on a radio tower.
include <../../lib/magstand.scad>

PART = "tower";   // tower | head | pin | none

// ---- parameters
C       = [0, 0, 170];   // head face centre: the tall one (video-call height)
RECLINE = 20;
AXIS    = [0, 26];       // tower axis (behind the phone plane)
N       = 16;            // struts per family
TWIST   = 120;           // degrees
RB      = 46;            // base ring radius
RT      = 32;            // top ring radius
ZB      = 10;             // struts start (top of plinth)
ZT      = 118;            // top of the top ring
STRUT   = 4.4;
PLINTH_R = 80;  PLINTH_T = 10;
PLATE_T = 5;  TAB_W = 20;
CABLE_HOLE = 6.5;

// ---- derived
n  = head_normal(RECLINE);
up = head_up(RECLINE);
PZ0 = -HEAD_T - PLATE_T;  PZ1 = -HEAD_T;
ZS0 = ZB + 2;  ZS1 = ZT - 5;     // strut ends (inside the rings)
// head-frame y where the plate tab meets z = ZT - 5
TAB_Y0 = (ZT - 2.5 - C[2] - (PZ0 + PZ1) / 2 * n[2]) / up[2];
CABLE = [head_pt(C, RECLINE, [0, -32, -1.4]),
         head_pt(C, RECLINE, [0, -41, -1.6]),
         head_pt(C, RECLINE, [0, -41, -20]),
         [0, AXIS[1], head_pt(C, RECLINE, [0, -41, -20])[2]],
         [0, AXIS[1], 2.6],
         [0, AXIS[1] + PLINTH_R + 12, 2.6]];
iface_echo(C, RECLINE, CABLE);

function ringp(r, a, z) = [AXIS[0] + r * cos(a), AXIS[1] + r * sin(a), z];
module strut(p, q) {
    hull() {
        translate(p) cylinder(d = STRUT, h = 0.01, $fn = 18);
        translate(q) cylinder(d = STRUT, h = 0.01, $fn = 18);
    }
}
module lattice() {
    for (s = [-1, 1]) for (i = [0 : N - 1]) {
        a = 90 + i * 360 / N;
        strut(ringp(RB, a, ZS0), ringp(RT, a + s * TWIST, ZS1));
    }
}
module rings() {
    translate([AXIS[0], AXIS[1], 0]) {
        // base ring on the plinth
        translate([0, 0, PLINTH_T - 0.01]) difference() { cylinder(r = RB + 3, h = 4, $fn = 128); translate([0, 0, -1]) cylinder(r = RB - 3, h = 6, $fn = 128); }
        // top ring: V-bottomed (45 deg) so it prints on the strut tips
        rotate_extrude($fn = 128) polygon([[RT - 5, ZT - 4], [RT - 1, ZT - 8], [RT + 4.5, ZT - 2.5], [RT + 4.5, ZT], [RT - 5, ZT]]);
    }
}
module plinth() {
    translate([AXIS[0], AXIS[1], 0]) hull() {
        cylinder(r = PLINTH_R - 0.6, h = 0.01, $fn = 160);
        translate([0, 0, 0.6]) cylinder(r = PLINTH_R, h = PLINTH_T - 0.6, $fn = 160);
    }
}
// a diamond: its lower edges slope 51 deg so the tilted plate prints unsupported
module plate_2d() {
    polygon([[0, TAB_Y0], [37.5, 0], [0, 37], [-37.5, 0]]);
    translate([-TAB_W / 2, TAB_Y0]) square([TAB_W, -TAB_Y0 - 14]);
}
module plate() {
    place_head(C, RECLINE) difference() {
        translate([0, 0, PZ0]) linear_extrude(PLATE_T) plate_2d();
        // horizontal-ish holes: teardrops pointing to print-up (+y in the head frame)
        for (sx = [-1, 1]) translate([sx * PIN_X, 0, PZ0 - 1]) teardrop(PIN_D + 2 * PIN_CLR, PLATE_T + 2, 90);
        translate([0, 0, PZ0 - 1]) teardrop(PUSH_D, PLATE_T + 2, 90);
        translate([0, -41, PZ0 - 1]) teardrop(CABLE_HOLE, PLATE_T + 2, 90);
    }
}
module tower() {
    difference() {
        union() { plinth(); rings(); lattice(); plate(); }
        // cable: hole down through the plinth at the axis, groove underneath to the back
        translate([AXIS[0], AXIS[1], -1]) cylinder(d = 8, h = PLINTH_T + 6);
        translate([AXIS[0] - 3.5, AXIS[1], -1]) cube([7, PLINTH_R + 5, 6]);
    }
}

if (PART == "tower") tower();
if (PART == "head") place_head(C, RECLINE) head();
if (PART == "pin") pin();
