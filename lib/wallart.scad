// ===================================================================
//  lib/wallart.scad — FLUX wall-art collection: the ONE source of every
//  shared number. Designs `include` this file; tools/flux/lib.py parses
//  the `NAME = number;` lines below, so never copy these values elsewhere.
//  Sources: research_notes/flux/3_constraints.md, docs/SPEC-flux.md
// ===================================================================

// ---- printer (Bambu Lab P2S, 0.4 mm nozzle, AMS 2 Pro) -------------
BED          = 256;    // build volume per axis
MAX_PART     = 250;    // usable per axis (purge line / edge margin)
MAX_COLOURS  = 4;      // AMS slots per plate

// ---- design rules ---------------------------------------------------
MAX_DEPTH    = 25;     // relief depth cap, wall to front ("less sculpture")
MIN_FEATURE  = 0.8;    // min positive feature (2 extrusion lines)
MIN_WALL     = 1.2;    // free-standing fins / grille bars
MIN_GAP      = 0.6;    // min gap between features
OVERHANG_MAX = 45;     // degrees from vertical
BRIDGE_MAX   = 10;     // mm, declared bridges only (keyhole cavities)
BACK_CONTACT = 0.6;    // min fraction of footprint on the bed / wall
WIDE_PANEL   = 170;    // panels wider than this need >= 2 keyholes
MASS_PER_SCREW = 0.6;  // kg, solid-PLA upper bound
PLA_DENSITY  = 1.24;   // g/cm3
COM_TOL_SINGLE = 3;    // mm, centre of mass vs a single keyhole (x)

// ---- standard component: Ø4 pan/round-head wood screw ---------------
SCREW_D      = 4.0;
SCREW_HEAD_D = 8.5;
SCREW_HEAD_H = 3.2;
SCREW_GAP    = 2.4;    // underside of the head to the wall (set with a 2.4 mm shim)

// ---- keyhole slot (wall side, z = 0 is the wall) ---------------------
KH_HEAD_D    = 9.5;    // entry hole and head cavity width
KH_SLOT      = 4.8;    // slot width (shank 4.0 + 0.4 each side)
KH_TRAVEL    = 8;      // slide distance; screw seats at y + KH_TRAVEL
KH_LIP       = 2.0;    // lip the head bears on
KH_CAV       = 4.0;    // head cavity height (> SCREW_GAP - KH_LIP + SCREW_HEAD_H)
KH_SKIN      = 1.6;    // material above the cavity
KH_MIN_T     = 7.6;    // = KH_LIP + KH_CAV + KH_SKIN

$fn = 48;

// Negative volume of one keyhole, entry hole centred at (x, y).
module keyhole_cut(x, y) {
    translate([x, y, 0]) {
        translate([0, 0, -0.01]) linear_extrude(KH_LIP + 0.02) union() {
            circle(d = KH_HEAD_D);
            hull() { circle(d = KH_SLOT); translate([0, KH_TRAVEL]) circle(d = KH_SLOT); }
        }
        translate([0, 0, KH_LIP]) linear_extrude(KH_CAV) hull() {
            circle(d = KH_HEAD_D); translate([0, KH_TRAVEL]) circle(d = KH_HEAD_D);
        }
    }
}

// Cut every keyhole of a list [[x,y], ...] out of the children.
module with_keyholes(list) {
    difference() {
        children();
        for (k = list) keyhole_cut(k[0], k[1]);
    }
}

// Pad (2D) that a keyhole needs around it: designs keep the base at
// least KH_MIN_T thick inside this shape.
module keyhole_pad2d(x, y, margin = 4) {
    translate([x, y]) hull() {
        circle(d = KH_HEAD_D + 2 * margin);
        translate([0, KH_TRAVEL]) circle(d = KH_HEAD_D + 2 * margin);
    }
}
