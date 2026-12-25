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

// ===================================================================
//  FLUX XL — large pieces assembled from tiles (docs/SPEC-flux-xl.md)
// ===================================================================
XL_MAX        = 1000;  // assembly size per axis ("up to 1 meter")
XL_BASE_T     = 9;     // tile slab thickness (dowel hole + keyhole fit inside)
DOWEL_D       = 4.0;   // printed pin
DOWEL_HOLE    = 4.4;   // teardrop hole (round part), apex up -> prints unsupported
DOWEL_LEN     = 20;    // pin length
DOWEL_DEPTH   = 10.6;  // hole depth into each tile (2 x 10.6 > DOWEL_LEN)
DOWEL_Z       = 4.2;   // hole axis height
DOWEL_PITCH   = 100;   // max spacing of dowels along a seam
SEAM_MIN_DOWEL= 24;    // seams shorter than this get no dowel
SEAM_MIN_KEY  = 44;    // seams shorter than this get no bowtie
HW_CLEAR      = 18;    // hardware distance from seam ends, outline and other hardware
BOWTIE_L      = 40;    // bowtie key length (across the seam)
BOWTIE_W      = 10;    // width at the ends (= pocket bridge span <= BRIDGE_MAX)
BOWTIE_NECK   = 6;     // width at the seam
BOWTIE_DEPTH  = 3.0;   // pocket depth from the back
KEY_T         = 2.6;   // key thickness
KEY_CLEAR     = 0.2;   // key clearance per side
XL_MASS_PER_SCREW  = 1.5;  // kg, estimated printed mass (shell + infill model)
XL_SOLID_PER_SCREW = 3.0;  // kg, solid-PLA upper bound
SHELL_T       = 1.0;   // mass model: effective shell thickness (walls + top/bottom)
INFILL        = 0.12;  // mass model: infill fraction
KEYHOLE_SPACING = 300; // target spacing of keyholes along the top

module teardrop2d(r) {   // apex toward +y
    circle(r = r, $fn = 32);
    polygon([[0, r * sqrt(2)], [r / sqrt(2), r / sqrt(2)], [-r / sqrt(2), r / sqrt(2)]]);
}
// horizontal teardrop hole from the seam point (x, y) into the tile, direction ang (deg)
module dowel_cut(x, y, ang) translate([x, y, DOWEL_Z]) rotate([0, 0, ang]) rotate([90, 0, 90])
    translate([0, 0, -0.5]) linear_extrude(DOWEL_DEPTH + 0.5) teardrop2d(DOWEL_HOLE / 2);
module bowtie2d(inset = 0) offset(delta = -inset) polygon([
    [-BOWTIE_L / 2, -BOWTIE_W / 2], [0, -BOWTIE_NECK / 2], [BOWTIE_L / 2, -BOWTIE_W / 2],
    [BOWTIE_L / 2, BOWTIE_W / 2], [0, BOWTIE_NECK / 2], [-BOWTIE_L / 2, BOWTIE_W / 2]]);
// back pocket centred on the seam point, key axis along ang (across the seam)
module bowtie_cut(x, y, ang) translate([x, y, -0.01]) rotate(ang) linear_extrude(BOWTIE_DEPTH + 0.01) bowtie2d(0);
// all joint and hanging cuts of one tile: dowels [[x,y,ang]], bowties [[x,y,ang]], keyholes [[x,y]]
module xl_cuts(dowels, bowties, keyholes) {
    for (d = dowels) dowel_cut(d[0], d[1], d[2]);
    for (b = bowties) bowtie_cut(b[0], b[1], b[2]);
    for (k = keyholes) keyhole_cut(k[0], k[1]);
}
// printable hardware
module pin() { $fn = 32; hull() { cylinder(d = DOWEL_D - 0.6, h = DOWEL_LEN); translate([0, 0, 0.3]) cylinder(d = DOWEL_D, h = DOWEL_LEN - 0.6); } }
module bowtie_key() linear_extrude(KEY_T) bowtie2d(KEY_CLEAR);
