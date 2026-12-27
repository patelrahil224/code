// =====================================================================
//  04 ARCADE: the stand as a small loggia.
//  One low monolith holds the charger(s) flush and the bays sunk into
//  it; behind it rise arch-topped panels, each with an engraved V-line
//  arch, that frame every brush and the toothpaste like niches. The
//  block floats on a shadow gap.
//
//  openscad -D 'BRAND="sonicare"' -D BRUSHES=2 stand.scad
// =====================================================================
include <../../lib/brushstand.scad>

BRAND   = "oralb";     // "oralb" | "sonicare"
BRUSHES = 1;           // 1 | 2
PART    = "stand";     // "stand" | "fit_test"

PANEL_T   = 8;         // arch panel thickness
PANEL_GAP = 3;         // pocket rear edge to panel front face
RIM       = 9;         // block margin around a pocket (sides, front)
GAP       = 8;         // pocket to bay block
CORNER_R  = 18;        // block corner radius (soft, pebble-like block)
BRUSH_ARCH_H = 168;    // arch behind a brush (brush is ~250 mm tall)
PASTE_ARCH_H = 126;    // arch behind the toothpaste
ARCH_INSET   = 6;      // engraved line, from the panel edge
CAP_LINE     = 10;     // engraved line below the block top: base + cap stone

H       = flush_h(BRAND);
BACK    = rear(BRAND) + PANEL_GAP + PANEL_T;     // back face of block + panels
PANEL_Y = BACK - PANEL_T;                        // panel front face

// bays, front to back, sunk into the block in front of the panels
ROWS    = [BAY_FLOSS, BAY_INTER, BAY_PASTE];
BW      = max([for (r = ROWS) r[0]]) + 2*WALL;
ROWS_D  = ROWS[0][1] + ROWS[1][1] + ROWS[2][1] + 2*WALL;   // inner run incl. 2 dividers
BY_IN0  = PANEL_Y - ROWS_D;                                  // inner front of the bays
function row_y(k) = BY_IN0 + (k == 0 ? 0 : k == 1 ? ROWS[0][1] + WALL
                              : ROWS[0][1] + ROWS[1][1] + 2*WALL);

XOFF    = BW/2 + GAP + pw(BRAND)/2;
XS      = BRUSHES == 1 ? [-XOFF] : [-XOFF, XOFF];
X0      = XS[0] - pw(BRAND)/2 - RIM;
X1      = BRUSHES == 1 ? BW/2 + WALL + 2 : XS[1] + pw(BRAND)/2 + RIM;
Y0      = min(BY_IN0 - WALL - 3, -pd(BRAND)/2 - RIM);

module block_outline() {
    translate([X0, Y0]) offset(r = CORNER_R) offset(delta = -CORNER_R)
        square([X1 - X0, BACK - Y0]);
}

// one continuous screen: the three arches rise from a common wall whose
// top is the springing line of the middle arch
module panels() {
    w  = pw(BRAND) + 6;
    for (x = XS) translate([x, 0, 0]) arch_panel(w, BRUSH_ARCH_H, PANEL_T, PANEL_Y);
    arch_panel(BW, PASTE_ARCH_H, PANEL_T, PANEL_Y);
    xa = min(XS[0] - w/2, -BW/2);
    xb = max(XS[len(XS) - 1] + w/2, BW/2);
    translate([xa, PANEL_Y, 0]) cube([xb - xa, PANEL_T, PASTE_ARCH_H - BW/2]);
}

module grooves() {
    for (x = XS) let(w = pw(BRAND) + 6)
        translate([x, 0, 0]) arch_groove(PANEL_Y, BRUSH_ARCH_H - w/2, w/2 - ARCH_INSET, H + ARCH_INSET);
    arch_groove(PANEL_Y, PASTE_ARCH_H - BW/2, BW/2 - ARCH_INSET, H + ARCH_INSET);
}

module bay_cuts() {
    for (k = [0:2]) {
        r = ROWS[k];
        translate([-r[0]/2, row_y(k), FLOOR])
            linear_extrude(H + 10) offset(r = BAY_R) offset(delta = -BAY_R) square([r[0], r[1]]);
        translate([0, row_y(k) + r[1]/2, -1]) cylinder(d = DRAIN_D, h = FLOOR + 2);
    }
    // finger notch in front of the floss bay
    translate([0, row_y(0) - 20, H]) rotate([-90, 0, 0]) cylinder(r = 11, h = 21);
}

module stand() {
    difference() {
        union() {
            floating_slab(H, 3.0) block_outline();
            // panels follow the block's rounded corners
            intersection() {
                panels();
                linear_extrude(BRUSH_ARCH_H + 1) block_outline();
            }
        }
        for (x = XS) station_cut_h(BRAND, x, H);
        bay_cuts();
        grooves();
        band_groove(H - CAP_LINE) block_outline();
    }
}

report(BRAND, XS, bays = [for (k = [0:2])
    [["floss", "interdental", "toothpaste"][k], 0, row_y(k) + ROWS[k][1]/2,
     ROWS[k][0], ROWS[k][1], FLOOR, H]]);
if (PART == "stand") stand();
if (PART == "fit_test") fit_test(BRAND);
