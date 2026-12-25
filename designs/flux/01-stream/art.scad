// FLUX 01 · STREAM — the panel as a riverbed seen from above.
// Curl-noise flow field, Jobard–Lefer evenly spaced streamlines as raised
// ridges; the four longest streamlines are the accent colour.
// Geometry data: data.scad, written by tools/flux/gen_stream.py (seeded).
include <../../../lib/wallart.scad>
include <data.scad>

PART     = "assembly";        // "base" | "accent" | "assembly"
W        = 240;               // panel width  (mm)
H        = 240;               // panel height (mm)
CORNER_R = 2;                 // outline corner radius
BASE_T   = 8;                 // slab thickness (>= KH_MIN_T)
RIDGE_H  = 2.2;               // ridge height above the slab
KEYHOLES = [[-70, 60], [70, 60]];

module outline() offset(r = CORNER_R) offset(delta = -CORNER_R) square([W, H], center = true);
module ridges(list) for (p = list) polygon(p[0], p[1]);

module base() with_keyholes(KEYHOLES) union() {
    linear_extrude(BASE_T) outline();
    translate([0, 0, BASE_T - 0.01]) linear_extrude(RIDGE_H + 0.01) ridges(STREAM_PLAIN);
}
module accent() translate([0, 0, BASE_T]) linear_extrude(RIDGE_H) ridges(STREAM_ACCENT);

if (PART == "base") base();
else if (PART == "accent") accent();
else { color("#EDE7DA") base(); color("#B4563B") accent(); }
