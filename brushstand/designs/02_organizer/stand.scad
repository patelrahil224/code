// =====================================================================
//  02 ORGANIZER: the stand as a small skyline.
//  Charger station(s) plus a block of three bays that step up from
//  front to back: floss (low), interdentals (middle), toothpaste (tall).
//  Two brushes flank the block; one brush sits to its left.
//  The block is reeded all round: half-round staves added OUTSIDE the
//  walls, so no wall gets thinner and the steps read as fluted columns.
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
REED_P  = 4.4;         // reed pitch
REED_R  = 2.2;         // reed radius (centres sit on the wall face)
FLUTE_D = 1.0;         // groove depth on the step faces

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

// closed rounded-rectangle path of the block, sampled for even reeds
function block_path(n = 12) = let(x = BW/2 - BLOCK_R, y0 = BY0 + BLOCK_R, y1 = BACK - BLOCK_R)
    concat([for (i = [0:n]) [ x + BLOCK_R*sin(90*i/n), y1 + BLOCK_R*cos(90*i/n)]],
           [for (i = [0:n]) [ x + BLOCK_R*cos(90*i/n), y0 - BLOCK_R*sin(90*i/n)]],
           [for (i = [0:n]) [-x - BLOCK_R*sin(90*i/n), y0 - BLOCK_R*cos(90*i/n)]],
           [for (i = [0:n]) [-x - BLOCK_R*cos(90*i/n), y1 + BLOCK_R*sin(90*i/n)]]);
// reeds on the front and the two sides; the back stays flat against the wall
module reeds2d() {
    path = block_path();
    n = round(_cum(path)[len(path)] / REED_P);
    for (p = even_points(path, n)) if (p[1] < BACK - BLOCK_R) translate(p) circle(r = REED_R, $fn = 28);
}
// one stepped row with its reeds: soft top, chamfered foot
module reeded(h) {
    linear_extrude(FOOT_CHAMF + 0.01) offset(delta = -FOOT_CHAMF) { block_outline(); reeds2d(); }
    translate([0, 0, FOOT_CHAMF]) linear_extrude(h - FOOT_CHAMF - TOP_R) { block_outline(); reeds2d(); }
    for (k = [1:4]) let(a = 90*k/4)
        translate([0, 0, h - TOP_R - 0.02]) linear_extrude(TOP_R*sin(a) + 0.02)
            offset(delta = -TOP_R*(1 - cos(a))*0.8) { block_outline(); reeds2d(); }
}

// three stepped rows, each one a slice of the block outline
module block() {
    for (k = [0:2]) {
        y0 = k == 0 ? BY0 - 1 : row_y(k) - WALL;
        y1 = k == 2 ? BACK + 1 : row_y(k) + ROWS[k][1] + WALL;
        intersection() {
            reeded(ROWS[k][2]);
            translate([-BW, k == 0 ? y0 - REED_R : y0, -1]) cube([2*BW, y1 - y0 + (k == 0 ? REED_R : 0), 200]);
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
    translate([0, BY0 - REED_R - 1, ROWS[0][2]]) rotate([-90, 0, 0])
        cylinder(r = NOTCH_R, h = WALL + REED_R + 2);
}

// the step faces above the lower rows carry the same rhythm as shallow grooves
// (reeds there would hang over the bay in front): 1.0 mm into a 2.4 mm wall
module step_flutes() {
    n = floor((BW/2 - BLOCK_R - 1) / REED_P);
    for (k = [1, 2], i = [-n:n])
        translate([i*REED_P, row_y(k) - WALL - (REED_R - FLUTE_D), ROWS[k-1][2] + 1.2])
            cylinder(r = REED_R, h = 100, $fn = 28);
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
        step_flutes();
    }
}

report(BRAND, XS, bays = [for (k = [0:2])
    [["floss", "interdental", "toothpaste"][k], 0, row_y(k) + ROWS[k][1]/2,
     ROWS[k][0], ROWS[k][1], FLOOR, ROWS[k][2]]]);
if (PART == "stand") stand();
if (PART == "fit_test") fit_test(BRAND);
