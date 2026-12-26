// =====================================================================
//  02 ORGANIZER: the stand as a small skyline.
//  Charger station(s) plus a block of three bays that step up from
//  front to back: floss (low), interdentals (middle), toothpaste (tall).
//  Two brushes flank the block; one brush sits to its left.
//
//  openscad -D 'BRAND="sonicare"' -D BRUSHES=2 -o stand.stl stand.scad
// =====================================================================
include <../../lib/brushstand.scad>

BRAND   = "oralb";     // "oralb" | "sonicare"
BRUSHES = 1;           // 1 | 2
PART    = "stand";     // "stand" | "fit_test"

RIM     = 7;           // plinth rim around each pocket
GAP     = 7;           // material between a pocket and the bay block
TOP_R   = 1.5;         // crisp, architectural edge
BLOCK_R = 5;           // outer corner radius of the bay block
NOTCH_R = 12;          // finger notch in front of the floss bay

// bay rows, front to back: [inner w, inner d, wall height]
ROWS    = [BAY_FLOSS, BAY_INTER, BAY_PASTE];
BW      = max([for (r = ROWS) r[0]]) + 2*WALL;              // block width
BD      = ROWS[0][1] + ROWS[1][1] + ROWS[2][1] + 4*WALL;     // block depth
BACK    = back(BRAND);             // back face of plinth and block
BY0     = BACK - BD;               // block front (y)

// brush axes
XOFF    = BW/2 + GAP + pw(BRAND)/2;
XS      = BRUSHES == 1 ? [-XOFF] : [-XOFF, XOFF];
// y of row k's inner front edge
function row_y(k) = BY0 + WALL + (k == 0 ? 0 : k == 1 ? ROWS[0][1] + WALL
                                  : ROWS[0][1] + ROWS[1][1] + 2*WALL);

module block_outline() {
    translate([-BW/2, BY0]) offset(r = BLOCK_R) offset(delta = -BLOCK_R)
        square([BW, BD]);
}

module outline() {
    hull() {
        for (x = XS) translate([x, 0]) {
            offset(r = RIM) pocket_outline(BRAND);
            spine_rect(BRAND);
        }
        block_outline();
    }
}

// three stepped rows, each one a slice of the block outline
module block() {
    for (k = [0:2]) {
        y0 = k == 0 ? BY0 - 1 : row_y(k) - WALL;
        y1 = k == 2 ? BACK + 1 : row_y(k) + ROWS[k][1] + WALL;
        intersection() {
            plinth(ROWS[k][2], TOP_R) block_outline();
            translate([-BW, y0, -1]) cube([2*BW, y1 - y0, 200]);
        }
    }
}

module bay_cuts() {
    for (k = [0:2]) {
        r = ROWS[k];
        translate([-r[0]/2, row_y(k), FLOOR])
            linear_extrude(200) offset(r = BAY_R) offset(delta = -BAY_R)
                square([r[0], r[1]]);
        translate([0, row_y(k) + r[1]/2, -1]) cylinder(d = DRAIN_D, h = FLOOR + 2);
    }
    // finger notch through the front wall of the floss bay
    translate([0, BY0 - 1, ROWS[0][2]]) rotate([-90, 0, 0])
        cylinder(r = NOTCH_R, h = WALL + 2);
}

module stand() {
    difference() {
        union() {
            plinth(PLINTH_H, TOP_R) outline();
            block();
            for (x = XS) spine_collar(BRAND, x);
        }
        for (x = XS) station_cut(BRAND, x);
        bay_cuts();
    }
}

report(BRAND, XS, bays = [for (k = [0:2])
    [["floss", "interdental", "toothpaste"][k], 0, row_y(k) + ROWS[k][1]/2,
     ROWS[k][0], ROWS[k][1], FLOOR, ROWS[k][2]]]);
if (PART == "stand") stand();
if (PART == "fit_test") fit_test(BRAND);
