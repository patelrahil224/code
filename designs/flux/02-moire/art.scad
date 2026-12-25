// FLUX 02 · MOIRÉ — the panel as two radio stations slightly out of tune.
// Grating A: concentric ivory ring walls standing WALL_H tall on the ground.
// Grating B: concentric black rings printed flush into the ground, same pitch,
// centre offset by OFFSET. Seen through the slots, B beats against A into
// large moiré fringes; because A stands proud of B, the fringes slide as the
// viewer walks past (parallax). One plate, two colours, no loose parts.
include <../../../lib/wallart.scad>

PART    = "assembly";      // "ground" | "lines" | "assembly"
D       = 240;             // panel diameter
BASE_T  = 8;               // ground thickness (>= KH_MIN_T)
INLAY_T = 0.8;             // depth of the flush black rings
PITCH   = 3.0;             // ring pitch of both gratings
DUTY    = 0.5;             // black ring width / pitch
WALL_W  = 1.2;             // ring wall width (>= MIN_WALL)
WALL_H  = 6;               // ring wall height (the parallax depth)
OFFSET  = [6, 0];          // centre of the black grating
FIELD_R = [21, 112];       // radius range of both gratings
HUB_R   = 18;              // flat hub
KEYHOLES= [[-60, 40], [60, 40]];
$fn = 180;

module rings(c, w, r0, r1) translate(c)
    for (r = [ceil(r0 / PITCH) * PITCH : PITCH : r1]) difference() { circle(r = r + w / 2); circle(r = r - w / 2); }
// opening (erode, then dilate) drops the slivers where clipped rings graze the edge
module lines2d() offset(r = 0.5) offset(delta = -0.5) intersection() {
    rings(OFFSET, PITCH * DUTY, 0, 150);
    difference() { circle(r = FIELD_R[1]); circle(r = HUB_R + 0.5); }
}
module walls2d() union() {
    rings([0, 0], WALL_W, FIELD_R[0], FIELD_R[1]);
    circle(r = HUB_R);
}
module ground() with_keyholes(KEYHOLES) difference() {
    union() {
        cylinder(d = D, h = BASE_T);
        translate([0, 0, BASE_T - 0.01]) linear_extrude(WALL_H + 0.01) walls2d();
    }
    translate([0, 0, BASE_T - INLAY_T]) linear_extrude(INLAY_T + 0.001) lines2d();
}
module lines() translate([0, 0, BASE_T - INLAY_T]) linear_extrude(INLAY_T) lines2d();

if (PART == "ground") ground();
else if (PART == "lines") lines();
else { color("#F1EFEA") ground(); color("#1E1E1E") lines(); }
