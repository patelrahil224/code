// =====================================================================
//  brushstand.scad: shared interface, process rules and parts for the
//  electric-toothbrush charging stands (collection "brushstand").
//
//  Every design includes this file. No interface number may be copied
//  into a design. All dimensions are in millimetres.
//  Coordinates: x = width, y = depth (front = -y), z = up.
//  Brush i stands on the charger at (BRUSH_X[i], BRUSH_DY).
//  Sources and reasoning: docs/SPEC-brushstand.md
// =====================================================================

$fn = 96;

// ---------- process rules (FDM, 0.4 mm nozzle, PETG) -----------------
WALL        = 2.4;    // bay walls = 6 perimeters at 0.4 mm
FLOOR       = 2.0;    // bay floors = 10 layers at 0.2 mm
FIT_CLR     = 0.75;   // charger pocket clearance per side (drop-in fit)
FOOT_CHAMF  = 0.6;    // elephant-foot chamfer on the first layers
OVERHANG    = 45;     // max overhang from vertical (enforced by tools/check.py)
SLOPE_K     = 1.05;   // collar slope: rise / run (>= 1 means <= 45 deg)

// ---------- the charger and brush interface --------------------------
// BRAND selects the charger. Override on the command line:
//   openscad -D 'BRAND="sonicare"' -D BRUSHES=2 stand.scad
//
// [ footprint W (x), footprint D (y), superellipse n (2 = ellipse,
//   larger = squarer), charger height, brush seat height, handle dia ]
//
// Oral-B / Braun Type 3757 inductive charger: 46.7 x 59.9 mm footprint
//   (third-party measurement, see docs/SPEC-brushstand.md). Height and
//   seat height are ASSUMED: measure yours and edit before printing.
// Philips Sonicare HX6100 charger: round. 52 mm diameter and height are
//   ASSUMED (no official figure found). Print calibration/fit_test first.
function charger(b) =
    b == "oralb"    ? [46.7, 59.9, 2.6, 34, 34, 31] :
    b == "sonicare" ? [52.0, 52.0, 2.0, 46, 40, 31] :
    undef;

BRUSH_DY    = 0;      // brush axis offset from the pocket centre (y)
CORD_W      = 7.0;    // cord channel under the rear rim (cable ~3.5-4.5)
CORD_H      = 6.0;
PLINTH_H    = 14;     // plinth height: charger stays >= 10 mm proud
LEAD_IN     = 1.2;    // chamfer at the pocket mouth
SPINE_W     = 26;     // rear spine width
SPINE_T     = 7;      // rear spine thickness (= rim behind pocket)
COLLAR_Z    = 95;     // collar centre height (handle mid-height)
COLLAR_RI   = 20;     // collar inner radius (handle 28-31 mm + play)
COLLAR_T    = 4.5;    // collar wall
COLLAR_BAND = 12;     // collar band height
COLLAR_WRAP = 0.35;   // arms end this * RI in front of the brush axis
LIFT        = 15;     // lift needed to clear the Oral-B pin before tilting

// ---------- accessory bays (organizer) --------------------------------
// inner [width, depth, wall height]; tube stands cap-down
BAY_FLOSS   = [58, 20, 34];   // floss dispensers ~45-55 x 15-20 mm
BAY_INTER   = [58, 24, 48];   // interdental brushes, picks, tongue cleaner
BAY_PASTE   = [58, 32, 76];   // toothpaste tube(s), cap down
BAY_R       = 2.0;            // inner corner radius
DRAIN_D     = 4.0;            // drain hole in each bay floor

// ---------- derived ---------------------------------------------------
function cw(b)   = charger(b)[0];
function cd(b)   = charger(b)[1];
function ch(b)   = charger(b)[3];
function seat(b) = charger(b)[4];
function pw(b)   = cw(b) + 2*FIT_CLR;          // pocket width
function pd(b)   = cd(b) + 2*FIT_CLR;          // pocket depth
function rear(b) = pd(b)/2;                    // pocket rear edge (y)
function back(b) = rear(b) + LEAD_IN + SPINE_T;  // back face of the spine
function collar_ro()  = COLLAR_RI + COLLAR_T;
// collar centre height on the brush axis: COLLAR_Z, or higher if the
// sloped band would otherwise come within 3 mm of the charger top
function collar_zc(b) = max(COLLAR_Z,
    ch(b) + 3 + COLLAR_BAND/2 + SLOPE_K*(rear(b) - BRUSH_DY));

function superellipse(w, d, n, N=120) =
    [for (i = [0:N-1]) let(t = 360*i/N, c = cos(t), s = sin(t))
        [w/2*sign(c)*pow(abs(c), 2/n), d/2*sign(s)*pow(abs(s), 2/n)]];

// ---------- 2D outlines ----------------------------------------------
module charger_outline(b) {
    c = charger(b);
    polygon(superellipse(c[0], c[1], c[2]));
}
module pocket_outline(b) { offset(delta = FIT_CLR) charger_outline(b); }
// starts behind the lead-in chamfer, so the chamfer never undercuts it
module spine_rect(b) {
    translate([-SPINE_W/2, rear(b) + LEAD_IN]) square([SPINE_W, SPINE_T]);
}

// ---------- 3D parts --------------------------------------------------
// Soft-edged slab: chamfer at the foot, round-over at the top.
module plinth(h, top_r = 2) {
    hull() {
        linear_extrude(0.01) offset(delta = -FOOT_CHAMF) children();
        translate([0, 0, FOOT_CHAMF]) linear_extrude(h - top_r - FOOT_CHAMF)
            children();
        for (k = [1:4]) let(a = 90*k/4)
            translate([0, 0, h - top_r + top_r*sin(a) - 0.01])
                linear_extrude(0.01) offset(delta = -top_r*(1 - cos(a)))
                    children();
    }
}

// Cuts for one charger station at x: pocket, lead-in, cord channel.
module station_cut(b, x) {
    translate([x, 0, -1]) linear_extrude(PLINTH_H + 2) pocket_outline(b);
    translate([x, 0, 0]) hull() {
        translate([0, 0, PLINTH_H - LEAD_IN]) linear_extrude(0.01)
            pocket_outline(b);
        translate([0, 0, PLINTH_H + 0.01]) linear_extrude(0.01)
            offset(delta = LEAD_IN) pocket_outline(b);
    }
    translate([x - CORD_W/2, 0, -1]) cube([CORD_W, back(b) + 20, CORD_H + 1]);
}

// Rear spine plus a sloped collar for one brush at x.
// The collar is a band tilted at SLOPE_K (rise / run >= 1, i.e. <= 45 deg
// overhang): low where it joins the spine, rising towards the front, so
// it prints without supports. In plan it is the hull of the ring and the
// spine; the handle bore and the open front are cut from it.
module spine_collar(b, x) {
    zc = collar_zc(b);
    ro = collar_ro();
    y_back = back(b);
    z_spine = zlow(b, y_back) + COLLAR_BAND;     // spine top (back edge)
    translate([x, 0, 0]) {
        linear_extrude(z_spine) spine_shape(b);
        difference() {
            intersection() {
                linear_extrude(zc + 100) hull() {
                    translate([0, BRUSH_DY]) circle(r = ro);
                    spine_shape(b);
                }
                collar_slab(b);
            }
            translate([0, BRUSH_DY, -1]) cylinder(r = COLLAR_RI, h = zc + 100);
            translate([-100, BRUSH_DY - COLLAR_WRAP*COLLAR_RI - 200, -1])
                cube([200, 200, zc + 100]);
        }
    }
}

// band between zlow(y) and zlow(y) + COLLAR_BAND, zlow rising to the front
function zlow(b, y) = collar_zc(b) - COLLAR_BAND/2 + SLOPE_K*(BRUSH_DY - y);
module collar_slab(b) {
    y0 = back(b) + 1;
    y1 = BRUSH_DY - collar_ro() - 1;
    // polygon in the y-z plane, extruded along x
    rotate([90, 0, 90]) translate([0, 0, -100]) linear_extrude(200) polygon([
        [y0, zlow(b, y0)], [y1, zlow(b, y1)],
        [y1, zlow(b, y1) + COLLAR_BAND], [y0, zlow(b, y0) + COLLAR_BAND]]);
}

module spine_shape(b) {
    offset(r = 3) offset(delta = -3) spine_rect(b);
}

// Interface report, read by tools/build.py and tools/check.py.
module report(b, xs, bridges = [], bays = []) {
    c = charger(b);
    echo(IFACE = [b, c[0], c[1], c[2], c[3], c[4], c[5], pw(b), pd(b),
                  PLINTH_H, collar_zc(b), COLLAR_RI, COLLAR_WRAP, LIFT,
                  BRUSH_DY, FIT_CLR, WALL]);
    echo(BRUSH_X = xs);
    echo(BRIDGES = concat(
        [for (x = xs) [x - CORD_W/2, x + CORD_W/2, 0, back(b) + 20, CORD_H]],
        bridges));
    echo(BAYS = bays);
}

// Ring that matches the pocket: print it first to test the fit.
module fit_test(b) {
    difference() {
        linear_extrude(5) offset(r = 3) pocket_outline(b);
        translate([0, 0, -1]) linear_extrude(7) pocket_outline(b);
        translate([-CORD_W/2, 0, -1]) cube([CORD_W, 100, CORD_H + 1]);
    }
}

// =====================================================================
//  Luxe details (designs 03 FLUTE and 04 ARCADE)
// =====================================================================
FLUSH_DROP  = 2.0;   // stand top sits this far below the charger top
LUX_LEAD    = 0.8;   // smaller pocket lead-in, so the top edge stays crisp
REVEAL_H    = 1.6;   // floating shadow gap at the foot: inset part height
REVEAL_IN   = 2.4;   // shadow-gap inset
REVEAL_K    = 1.2;   // chamfer back out: rise / run (> 1, i.e. < 45 deg)
VG_W        = 3.0;   // engraved V-line: width at the surface
VG_D        = 1.1;   // depth (flank 36.3 deg from vertical: no overhang)
ACC_CLR     = 0.15;  // press-fit clearance for separate accent parts

function flush_h(b) = ch(b) - FLUSH_DROP;

// Pocket through height h, small lead-in, cord channel.
module station_cut_h(b, x, h, lead = LUX_LEAD) {
    translate([x, 0, -1]) linear_extrude(h + 2) pocket_outline(b);
    translate([x, 0, 0]) hull() {
        translate([0, 0, h - lead]) linear_extrude(0.01) pocket_outline(b);
        translate([0, 0, h + 0.01]) linear_extrude(0.01)
            offset(delta = lead) pocket_outline(b);
    }
    translate([x - CORD_W/2, 0, -1]) cube([CORD_W, 300, CORD_H + 1]);
}

// Slab on a CONVEX 2D outline: floating shadow gap at the foot, eased
// top edge. hull() is exact because the outline is convex.
module floating_slab(h, top_r = 1.0) {
    hull() {
        linear_extrude(REVEAL_H) offset(delta = -REVEAL_IN) children();
        translate([0, 0, REVEAL_H + REVEAL_K*REVEAL_IN])
            linear_extrude(h - top_r - REVEAL_H - REVEAL_K*REVEAL_IN) children();
        for (k = [1:3]) let(a = 90*k/3)
            translate([0, 0, h - top_r + top_r*sin(a) - 0.01])
                linear_extrude(0.01) offset(delta = -top_r*(1 - cos(a))) children();
    }
}

// Points spaced evenly by arc length along a closed polygon.
function _seg(p, i) = norm(p[(i + 1) % len(p)] - p[i]);
function _cum(p, i = 0, acc = 0) =
    i >= len(p) ? [acc] : concat([acc], _cum(p, i + 1, acc + _seg(p, i)));
function even_points(p, n) = let(c = _cum(p), L = c[len(p)])
    [for (k = [0:n-1]) let(t = L*k/n,
         i = max([for (j = [0:len(p)-1]) if (c[j] <= t) j]),
         f = (t - c[i]) / max(_seg(p, i), 1e-9))
        p[i] + f*(p[(i + 1) % len(p)] - p[i])];

// Engraved V-line arch on a panel face. Panel front face at y = yf
// (material at y > yf), arch centre at (0, zs), radius r, legs down to z0.
module arch_groove(yf, zs, r, z0) {
    prof = [[r - VG_W/2, 0.5], [r + VG_W/2, 0.5], [r + VG_W/2, 0], [r, -VG_D], [r - VG_W/2, 0]];
    translate([0, yf, zs]) rotate([90, 0, 0]) rotate_extrude(angle = 180, $fn = 160)
        polygon(prof);
    for (s = [-1, 1]) translate([0, 0, z0]) linear_extrude(zs - z0 + 0.01)
        polygon([[s*(r - VG_W/2), yf - 0.5], [s*(r + VG_W/2), yf - 0.5],
                 [s*(r + VG_W/2), yf], [s*r, yf + VG_D], [s*(r - VG_W/2), yf]]);
}

// Arch-topped panel: width w, total height h, thickness t, front at yf.
module arch_panel(w, h, t, yf) {
    zs = h - w/2;
    translate([0, yf, 0]) rotate([-90, 0, 0]) mirror([0, 1, 0])
        linear_extrude(t) union() {
            translate([-w/2, 0]) square([w, zs]);
            translate([0, zs]) circle(d = w, $fn = 160);
        }
}

// Engraved V-line around a CONVEX 2D outline at height z (a "cap stone"
// line). Subtract it from the slab. Flanks are 36 deg from vertical.
module band_groove(z) {
    difference() {
        translate([0, 0, z - VG_W/2]) linear_extrude(VG_W) offset(delta = 2) children();
        hull() {
            translate([0, 0, z - VG_W/2 - 0.01]) linear_extrude(0.01) children();
            translate([0, 0, z]) linear_extrude(0.01) offset(delta = -VG_D) children();
        }
        hull() {
            translate([0, 0, z]) linear_extrude(0.01) offset(delta = -VG_D) children();
            translate([0, 0, z + VG_W/2]) linear_extrude(0.01) children();
        }
    }
}
