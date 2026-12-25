// magstand.scad: the one shared library of the MAGSTAND collection.
//
// Every number that two designs share lives here and only here: the
// MagSafe puck, the pocket that holds it, the head, the pin joint, the
// phone envelope and the global rules. Designs `include` this file and
// place the head with place_head(); they never copy these numbers.
// Sources and status of every value: docs/SPEC-magstand.md.
//
// Head-local frame: the head face is at z = 0 and looks along +z (toward
// the phone); +y is "up" in the phone plane; 6 o'clock is -y.
// World frame: z up, the phone faces the viewer at -y.

$fn = 96;

// ------------------------------------------------------------ the puck
PUCK15_D = 55.9;   PUCK15_T = 5.5;   // Apple MagSafe Charger, original 15 W
PUCK25_D = 55.4;   PUCK25_T = 4.5;   // Apple MagSafe Charger, 25 W (2024/25)
PUCK_G   = 50;                       // grams, either model (incl. cable stub)

// ------------------------------------------------------------ the pocket
POCKET_D     = 56.2;   // community-proven; FDM holes print slightly small
POCKET_DEPTH = 3.5;    // 25 W puck stands 1.0 proud, 15 W 2.0 proud
RIB_N        = 6;      // crush ribs so the smaller 25 W puck grips too
RIB_ID       = 55.3;   // inner diameter across the ribs
RIB_W        = 1.2;
PROUD_MIN    = PUCK25_T - POCKET_DEPTH;   // 1.0: phone back plane, worst case
PROUD_MAX    = PUCK15_T - POCKET_DEPTH;   // 2.0

// ------------------------------------------------------------ the head
BOSS_R      = 30.0;    // face disc: 1.9 mm rim around the pocket
BOSS_H      = 3.7;     // flange sits 3.7 + 1.0 = 4.7 behind the phone back
FLANGE_R    = 38.0;
FLANGE_T    = 6.0;
HEAD_T      = BOSS_H + FLANGE_T;          // 9.7
PUSH_D      = 14;      // push-out hole through the floor
RELIEF_W    = 8.5;     // cable strain-relief notch at 6 o'clock
CABLE_W     = 4.6;     // cable channel width (cable Ø unconfirmed, ~3.5)
CABLE_D     = 4.0;     // checked cable tube
PIN_D       = 6.0;     // joint pins
PIN_X       = 31.0;    // pins at (+-PIN_X, 0) in the head frame
PIN_IN_HEAD = 5.0;     // pin depth into the head back
PIN_IN_BODY = 8.0;     // pin depth into the structure
PIN_L       = PIN_IN_HEAD + PIN_IN_BODY - 0.6;   // 12.4: printed pin length
PIN_CLR     = 0.15;    // per side, glued fit

// ------------------------------------------------------------ the phone
PHONE_H   = 167.2;     // iPhone 16 Pro Max 163 x 77.6 x 8.25 + 2.1 mm case
PHONE_W   = 81.8;
PHONE_T   = 11.4;
PHONE_G   = 270;       // 227 g + case
RING_TOL  = 5.0;       // ring centre vs chassis centre (unconfirmed)
R_SWEEP   = 98.0;      // ceil(half diagonal 93.1 + RING_TOL)
CAM_R     = 30.5;      // camera plateau assumed outside this radius
CAM_DEPTH = 4.5;       // plateau protrusion behind the phone back
DESK_CLR  = 3.0;       // phone never closer than this to the desk

// ------------------------------------------------------------ rules
RECLINE_MIN = 15;  RECLINE_MAX = 25;
MIN_TIP     = 15;      // degrees
TAP_N       = 1.0;     // newtons at puck-centre height

// ------------------------------------------------------------ helpers
// World transform of the head frame: centre of the face at c, face normal
// tilted back by `recline` degrees from horizontal-forward (-y).
module place_head(c, recline) {
    translate(c) rotate([90 - recline, 0, 0]) children();
}
function head_normal(recline) = [0, -cos(recline), sin(recline)];
function head_up(recline)     = [0,  sin(recline), cos(recline)];

// Teardrop hole along +z (for horizontal holes in the print pose: the
// point goes toward the print's +z after the design's print rotation;
// `tip` is the angle in the hole's xy plane where the point goes).
module teardrop(d, h, tip = 90) {
    rotate([0, 0, tip - 90])
    linear_extrude(h) hull() {
        circle(d = d);
        translate([0, d / 2 / sin(45) - 0.01]) circle(d = 0.02, $fn = 4);
    }
}

// The pocket, crush ribs, cable notch and push hole: subtract from a head.
module head_cuts() {
    // pocket minus ribs
    difference() {
        translate([0, 0, -POCKET_DEPTH]) cylinder(d = POCKET_D, h = POCKET_DEPTH + 1);
        for (i = [0 : RIB_N - 1]) rotate([0, 0, 30 + i * 360 / RIB_N])
            // ribs stop 0.8 below the face: the full-width mouth is the lead-in
            translate([RIB_ID / 2, -RIB_W / 2, -POCKET_DEPTH - 1])
                cube([2, RIB_W, POCKET_DEPTH + 1 - 0.8]);
    }
    // strain-relief notch at 6 o'clock, open to the face, through the boss
    // and 2 mm into the flange; cable channel on beyond it
    translate([-RELIEF_W / 2, -FLANGE_R - 1, -BOSS_H - 2]) cube([RELIEF_W, FLANGE_R - 20, BOSS_H + 3]);
    // push-out hole
    translate([0, 0, -HEAD_T - 1]) cylinder(d = PUSH_D, h = HEAD_T + 2);
}

module head_pin_holes(depth, d = PIN_D + 2 * PIN_CLR, from_z = -HEAD_T, dir = -1) {
    for (sx = [-1, 1]) translate([sx * PIN_X, 0, from_z])
        if (dir < 0) translate([0, 0, -depth]) cylinder(d = d, h = depth + 0.01);
        else cylinder(d = d, h = depth);
}

// The standard head, printed face up (flange flat on the plate).
module head(flange_r = FLANGE_R) {
    difference() {
        union() {
            translate([0, 0, -BOSS_H - 0.01]) cylinder(r = BOSS_R, h = BOSS_H + 0.01);
            translate([0, 0, -HEAD_T]) cylinder(r = flange_r, h = FLANGE_T);
        }
        head_cuts();
        // pin holes into the head back, with a 45-degree drill point so the
        // blind end prints without a flat ceiling
        for (sx = [-1, 1]) translate([sx * PIN_X, 0, -HEAD_T - 1]) {
            cylinder(d = PIN_D + 2 * PIN_CLR, h = PIN_IN_HEAD + 1);
            translate([0, 0, PIN_IN_HEAD + 1 - 0.01])
                cylinder(d1 = PIN_D + 2 * PIN_CLR, d2 = 0.2, h = (PIN_D + 2 * PIN_CLR) / 2);
        }
        // 0.5 mm chamfer on the flange's bottom edge (elephant foot)
        translate([0, 0, -HEAD_T - 0.01]) difference() {
            cylinder(r = flange_r + 1, h = 0.5);
            cylinder(r1 = flange_r - 0.5, r2 = flange_r, h = 0.5);
        }
    }
}

// Holes for the head's pins in a structure whose mounting face is the
// head back (head frame z = -HEAD_T). Teardrop when the hole is horizontal
// in the structure's print pose: `tip` points the drop to print-up.
module body_pin_holes(tear = false, tip = 90) {
    for (sx = [-1, 1]) translate([sx * PIN_X, 0, -HEAD_T - PIN_IN_BODY])
        if (tear) teardrop(PIN_D + 2 * PIN_CLR, PIN_IN_BODY + 0.01, tip);
        else cylinder(d = PIN_D + 2 * PIN_CLR, h = PIN_IN_BODY + 0.01);
}

// A printed pin, upright on the plate, with 0.5 mm chamfers.
module pin() {
    hull() {
        cylinder(d = PIN_D - 1, h = PIN_L);
        translate([0, 0, 0.5]) cylinder(d = PIN_D, h = PIN_L - 1);
    }
}

// Non-charging insert: a 25 W-sized puck that carries an N52 ring
// (54.1 x 46 x 2.55) behind a 0.6 mm skin. Printed skin down; the ring is
// glued in from the back. Fits the same pocket.
RINGMAG_OD = 54.1; RINGMAG_ID = 46.0; RINGMAG_T = 2.55; SKIN = 0.6;
module magnet_insert() {
    difference() {
        cylinder(d = PUCK25_D, h = PUCK25_T);
        translate([0, 0, SKIN]) difference() {
            cylinder(d = RINGMAG_OD + 0.3, h = PUCK25_T);
            translate([0, 0, -1]) cylinder(d = RINGMAG_ID - 0.3, h = PUCK25_T + 2);
        }
    }
}

// Fit test: just the head, about 20 min of print.
module fit_test() { translate([0, 0, HEAD_T]) head(); }

// Echo the interface for the build and check tools.
// HEAD = [cx, cy, cz, recline]; CABLE = world polyline from the notch to
// the desk (or to free air); PARTS meta lives in meta.json.
module iface_echo(c, recline, cable = [], bridges = [], ballast = []) {
    echo(LIB = [PUCK15_D, PUCK15_T, PUCK25_D, PUCK25_T, POCKET_D, POCKET_DEPTH,
                RIB_ID, BOSS_R, BOSS_H, FLANGE_R, HEAD_T, CABLE_D, R_SWEEP,
                PHONE_T, CAM_R, CAM_DEPTH, DESK_CLR, PHONE_G, PUCK_G,
                RECLINE_MIN, RECLINE_MAX, MIN_TIP, TAP_N, PIN_X, PIN_D]);
    echo(HEAD = [c[0], c[1], c[2], recline]);
    echo(CABLE = cable);
    echo(BALLAST = ballast);
}

// World point of a head-local point (for cable routes).
function head_pt(c, recline, p) =
    c + p[0] * [1, 0, 0] + p[1] * head_up(recline) + p[2] * head_normal(recline);

// ------------------------------------------------------------ organic helpers
// Superellipse |x/a|^n + |y/b|^n = 1 at parameter t, scaled by s.
function se_pt(a, b, n, s, t) =
    [a * s * sign(cos(t)) * pow(abs(cos(t)), 2 / n),
     b * s * sign(sin(t)) * pow(abs(sin(t)), 2 / n)];
// Profile of a superellipsoid dome: plan scale at height z of a dome H high.
function dome_s(z, H, p) = pow(max(0, 1 - pow(z / H, p)), 1 / p);
// A dome over a superellipse plan, cut flat at z_top (a landing), with a
// 0.6 mm 45-degree chamfer at the foot. Monotonic profile: no overhangs.
module se_dome(a, b, n, H, p, z_top, K = 28, M = 120) {
    zs = concat([0, 0.6], [for (k = [1 : K]) 0.6 + (z_top - 0.6) * k / K]);
    sc = concat([1 - 0.6 / min(a, b), dome_s(0.6, H, p)],
                [for (k = [1 : K]) dome_s(0.6 + (z_top - 0.6) * k / K, H, p)]);
    R = len(zs);
    pts = [for (k = [0 : R - 1]) for (j = [0 : M - 1])
              let(q = se_pt(a, b, n, sc[k], j * 360 / M)) [q[0], q[1], zs[k]]];
    faces = concat(
        [[for (j = [0 : M - 1]) j]],
        [for (k = [0 : R - 2]) for (j = [0 : M - 1])
            [k * M + j, (k + 1) * M + j, (k + 1) * M + (j + 1) % M, k * M + (j + 1) % M]],
        [[for (j = [M - 1 : -1 : 0]) (R - 1) * M + j]]);
    polyhedron(pts, faces, convexity = 4);
}
