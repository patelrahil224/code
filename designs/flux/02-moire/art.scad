// FLUX 02 · MOIRÉ — the panel as two radio stations slightly out of tune.
// Grating A: concentric ivory ring walls standing WALL_H tall on the ground.
// Grating B: concentric black rings printed flush into the ground, same pitch,
// centre offset 8 mm from the walls' centre. Both centres sit off-centre, so the
// rings run out of the disc (a centred ring set would read as a vent). Seen through the slots, B beats against A into
// large moiré fringes; because A stands proud of B, the fringes slide as the
// viewer walks past (parallax). One plate, two colours, no loose parts.
include <../../../lib/wallart.scad>

PART    = "assembly";      // "ground" | "black" | "assembly"
D       = 240;             // panel diameter
BASE_T  = 8;               // ground thickness (>= KH_MIN_T)
INLAY_T = 0.8;             // depth of the flush black rings
PITCH   = 3.0;             // ring pitch of both gratings
DUTY    = 0.5;             // black ring width / pitch
WALL_W  = 1.2;             // ring wall width (>= MIN_WALL)
WALL_H  = 3.5;             // ring wall height (the parallax depth; taller walls hide the black rings)
CENTRE  = [-34, 22];       // centre of the wall grating (off-centre: rings run out of the disc)
OFFSET  = [-26, 22];       // centre of the flush grating (8 mm from CENTRE)
FIELD_R = [12, 112];       // gratings fill the disc inside this radius (about the panel centre)
HUB_R   = 10;              // solid ivory dot at CENTRE
KEYHOLES= [[-60, 40], [60, 40]];
$fn = 180;

module rings(c, w, r0, r1) translate(c)
    for (r = [ceil(r0 / PITCH) * PITCH : PITCH : r1]) difference() { circle(r = r + w / 2); circle(r = r - w / 2); }
// opening (erode, then dilate) drops the slivers where clipped rings graze the edge
module lines2d() offset(r = 0.5) offset(delta = -0.5) intersection() {
    rings(OFFSET, PITCH * DUTY, 0, 200);
    difference() { circle(r = FIELD_R[1]); translate(CENTRE) circle(r = HUB_R + 0.5); }
}
module walls2d() offset(r = 0.5) offset(delta = -0.5) intersection() {
    circle(r = FIELD_R[1]);
    union() { rings(CENTRE, WALL_W, HUB_R + 1.5, 200); translate(CENTRE) circle(r = HUB_R); }
}
module ground() with_keyholes(KEYHOLES) difference() {
    union() {
        cylinder(d = D, h = BASE_T);
        translate([0, 0, BASE_T - 0.01]) linear_extrude(WALL_H + 0.01) walls2d();
    }
    translate([0, 0, BASE_T - INLAY_T]) linear_extrude(INLAY_T + 0.001) lines2d();
}
// the black grating: rings printed flush into the top of the ground
module black() translate([0, 0, BASE_T - INLAY_T]) linear_extrude(INLAY_T) lines2d();

if (PART == "ground") ground();
else if (PART == "black") black();
else { color("#F1EFEA") ground(); color("#1E1E1E") black(); }
