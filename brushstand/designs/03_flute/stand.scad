// =====================================================================
//  03 FLUTE: the stand as a column base.
//  The charger disappears into a fluted drum whose top sits just below
//  the charger's own top; only the seat shows, ringed by a flush inlay
//  (separate part, silk gold). Drums stand on a stylobate that floats
//  on a shadow gap.
//
//  openscad -D 'BRAND="sonicare"' -D BRUSHES=2 -D 'PART="stand"' stand.scad
// =====================================================================
include <../../lib/brushstand.scad>

BRAND   = "oralb";     // "oralb" | "sonicare"
BRUSHES = 1;           // 1 | 2
PART    = "stand";     // "stand" | "bezel" | "assembly" | "fit_test"

RIM       = 9;         // drum wall: pocket to flute lands
FLUTE_P   = 7.5;       // flute pitch along the drum outline
FLUTE_R   = 2.9;       // flute radius
FLUTE_OUT = 1.0;       // flute centre outside the drum surface (depth 1.9)
BASE_H    = 7;         // stylobate height
BASE_RIM  = 7;         // stylobate margin around the drums
DRUM_GAP  = 10;        // between two drums
INLAY_IN  = 1.6;       // inlay inner edge, from the pocket
INLAY_OUT = 5.6;       // inlay outer edge, from the pocket
INLAY_T   = 1.6;       // inlay thickness = recess depth (sits flush)

H       = flush_h(BRAND);
c       = charger(BRAND);
DW      = pw(BRAND) + 2*RIM;               // drum width
DD      = pd(BRAND) + 2*RIM;               // drum depth
PITCH   = DW + DRUM_GAP;
XS      = BRUSHES == 1 ? [0] : [-PITCH/2, PITCH/2];

module drum_outline() polygon(superellipse(DW, DD, c[2], 240));

module drum() {
    path = superellipse(DW + 2*FLUTE_OUT, DD + 2*FLUTE_OUT, c[2], 720);
    n    = round(_cum(path)[len(path)] / FLUTE_P);
    difference() {
        linear_extrude(H) drum_outline();
        for (p = even_points(path, n))
            translate([p[0], p[1], BASE_H]) cylinder(r = FLUTE_R, h = H, $fn = 32);
    }
}

module base_outline() {
    hull() for (x = XS) translate([x, 0]) offset(r = BASE_RIM) drum_outline();
}

module inlay_ring(clr = 0) {
    difference() {
        offset(delta = INLAY_OUT + clr) pocket_outline(BRAND);
        offset(delta = INLAY_IN - clr) pocket_outline(BRAND);
    }
}

module stand() {
    difference() {
        union() {
            floating_slab(BASE_H, 1.0) base_outline();
            for (x = XS) translate([x, 0, 0]) drum();
        }
        for (x = XS) {
            station_cut_h(BRAND, x, H);
            translate([x, 0, H - INLAY_T]) linear_extrude(INLAY_T + 1) inlay_ring(ACC_CLR);
        }
    }
}

module bezel() {
    for (x = XS) translate([x, 0, H - INLAY_T]) linear_extrude(INLAY_T) inlay_ring();
}

report(BRAND, XS);
if (PART == "stand") stand();
if (PART == "bezel") bezel();
if (PART == "assembly") { color("#2E2D2B") stand(); color("#C9A45C") bezel(); }
if (PART == "fit_test") fit_test(BRAND);
