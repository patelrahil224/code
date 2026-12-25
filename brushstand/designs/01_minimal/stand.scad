// =====================================================================
//  01 MINIMAL: the stand as a plinth.
//  One soft slab around the charger(s), one spine per brush that rises
//  into a cupped collar. Nothing else.
//
//  openscad -D 'BRAND="oralb"' -D BRUSHES=1 -o stand.stl stand.scad
// =====================================================================
include <../../lib/brushstand.scad>

BRAND   = "oralb";     // "oralb" | "sonicare"
BRUSHES = 1;           // 1 | 2
PART    = "stand";     // "stand" | "fit_test"

RIM     = 11;          // plinth rim around each pocket
GAP     = 16;          // material between two pockets
TOP_R   = 6;           // generous round-over: the pebble read

PITCH   = pw(BRAND) + GAP;
XS      = BRUSHES == 1 ? [0] : [-PITCH/2, PITCH/2];

module outline() {
    hull() {
        for (x = XS) translate([x, 0]) {
            offset(r = RIM) pocket_outline(BRAND);
            spine_rect(BRAND);
        }
    }
}

module stand() {
    difference() {
        union() {
            plinth(PLINTH_H, TOP_R) outline();
            for (x = XS) spine_collar(BRAND, x);
        }
        for (x = XS) station_cut(BRAND, x);
    }
}

report(BRAND, XS);
if (PART == "stand") stand();
if (PART == "fit_test") fit_test(BRAND);
