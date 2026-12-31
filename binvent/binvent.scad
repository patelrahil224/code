// =====================================================================
//  BINVENT: holds a wheelie-bin (Muelltonne) lid open for air.
//  One clamp body + two IDENTICAL screws:
//    clamp screw  (horizontal, inside the bin) grips the rim
//    height screw (vertical) carries the lid; 1 turn = 5 mm
//
//  Assembly coordinates: x = across the rim (0 = outer face of the rim,
//  + = into the bin), y = along the rim, z = up (0 = top of the rim).
//
//  openscad -D 'PART="plate"' -o plate.stl binvent.scad
// =====================================================================
$fn = 64;

PART    = "assembly";  // "assembly" | "body" | "screw" | "plate" | "gauge"
RIM     = 25;          // preview only: rim width shown in the assembly
GAP     = 40;          // preview only: rim top to lid

// ---------- change these if your bin needs it ------------------------
RIM_MAX = 50;          // widest rim that fits the mouth
SCREW_L = 60;          // screw length under the head
CLR     = 0.40;        // thread clearance per side; 0.5 if too tight

// ---------- body ------------------------------------------------------
W       = 28;          // body width along the rim (= print height)
BRIDGE  = 12;          // thickness above the rim
OUTER_T = 7;           // outer leg
OUTER_L = 42;          // outer leg length below the rim top
INNER_T = 11;          // inner leg (holds the clamp screw)
BLOCK_H = 26;          // thread length for the height screw
COVER   = 4;           // material around the height screw
CHAMF   = 0.8;         // edge chamfer, also against elephant foot

// ---------- screw: a circle twisted off-centre, flanks 43 deg ---------
PITCH   = 5;
ECC     = 0.75;        // half the thread depth
CORE_R  = 7.25;        // major diameter = 2*(CORE_R + ECC) = 16
HEAD_R  = 12;
HEAD_H  = 8;

MAJ_R   = CORE_R + ECC;
HX      = RIM_MAX + INNER_T + MAJ_R + 1;       // height screw axis (x)
CZ      = -(SCREW_L - BRIDGE) - HEAD_R - 1;    // clamp screw axis (z): the
                                               // screws can never touch
BLOCK_X = HX + MAJ_R + CLR + COVER;
LEG_Z   = CZ - MAJ_R - 5;

GAP_MIN = BRIDGE + HEAD_H;
GAP_MAX = GAP_MIN + SCREW_L - 15;              // 3 turns stay engaged
RIM_MIN = max(0, RIM_MAX + INNER_T - SCREW_L); // clamp screw fully in
echo(GAP_MIN = GAP_MIN);
echo(GAP_MAX = GAP_MAX);
echo(RIM_MIN = RIM_MIN);
echo(HX = HX);
echo(CZ = CZ);

module thread(len, clr = 0)
    linear_extrude(height = len, twist = -360 * len / PITCH,
                   slices = ceil(len / PITCH * 30))
        translate([ECC, 0]) circle(r = CORE_R + clr, $fn = 72);

module rcyl(r1, r2, h, z) translate([0, 0, z]) cylinder(r1 = r1, r2 = r2, h = h);

// Printed as modelled: head on the bed, thread up.
module screw() {
    difference() {
        union() {
            rcyl(HEAD_R - 1.2, HEAD_R, 1.2, 0);
            rcyl(HEAD_R, HEAD_R, HEAD_H - 1.8, 1.2);
            rcyl(HEAD_R, HEAD_R - 0.6, 0.6, HEAD_H - 0.6);
        }
        for (a = [0:45:359]) rotate(a) translate([HEAD_R + 1.6, 0, 1.2])
            cylinder(r = 3, h = HEAD_H);
    }
    intersection() {
        translate([0, 0, HEAD_H - 0.01]) thread(SCREW_L + 0.01);
        rcyl(MAJ_R + SCREW_L - 2, 6, MAJ_R + SCREW_L - 8, HEAD_H + 8 - MAJ_R + 0);
    }
}

module profile() {
    difference() {
        outline();
        // the mouth: corners only 1 mm round, so a square rim edge seats flat
        offset(r = 1) offset(delta = -1) translate([0, -200]) square([RIM_MAX, 200]);
    }
}

module outline() {
    offset(r = -2.5) offset(r = 2.5)       // inner corners
    offset(r = 2.5) offset(r = -2.5)       // outer corners
    union() {
        translate([-OUTER_T, -OUTER_L]) square([OUTER_T, OUTER_L + BRIDGE]);
        translate([-OUTER_T, 0]) square([OUTER_T + BLOCK_X, BRIDGE]);
        translate([RIM_MAX, LEG_Z]) square([INNER_T, BRIDGE - LEG_Z]);
        translate([RIM_MAX, BRIDGE - BLOCK_H]) square([BLOCK_X - RIM_MAX, BLOCK_H]);
    }
}

// Print pose: the profile lies on the bed (x, z of the assembly -> x, y).
module body_print() {
    difference() {
        union() {
            translate([0, 0, CHAMF]) linear_extrude(height = W - 2 * CHAMF) profile();
            for (i = [0:3]) translate([0, 0, i * CHAMF / 4])
                linear_extrude(height = W - 2 * i * CHAMF / 4)
                    offset(delta = -CHAMF + i * CHAMF / 4) profile();
        }
        // height screw
        translate([HX, BRIDGE - BLOCK_H - 5, W / 2]) rotate([-90, 0, 0])
            thread(BLOCK_H + 10, CLR);
        // clamp screw
        translate([RIM_MAX - 5, CZ, W / 2]) rotate([0, 90, 0])
            thread(INNER_T + 10, CLR);
    }
}

module body() translate([0, W / 2, 0]) rotate([90, 0, 0]) body_print();

module assembly() {
    color("#2f6b4f") body();
    color("#e8a33d") translate([HX, 0, GAP]) rotate([180, 0, 0]) screw();
    color("#e8a33d") translate([RIM + SCREW_L + HEAD_H, 0, CZ]) rotate([0, -90, 0]) screw();
}

module plate() {
    body_print();
    translate([RIM_MAX / 2, -28, 0]) screw();
    translate([RIM_MAX / 2, -57, 0]) screw();
}

// 3 mm slice of the body to try on the real bin before printing the clamp.
// Notches every 10 mm: along the top = rim width, down the leg = lip depth.
module gauge() linear_extrude(height = 3) difference() {
    intersection() {
        profile();
        translate([-OUTER_T, LEG_Z]) square([OUTER_T + RIM_MAX + INNER_T, 200]);
    }
    for (x = [10:10:RIM_MAX - 5]) translate([x, 0]) rotate(45) square(2.4, center = true);
    for (z = [10:10:OUTER_L - 5]) translate([0, -z]) rotate(45) square(2.4, center = true);
}

if (PART == "assembly") assembly();
if (PART == "body")     body_print();
if (PART == "screw")    screw();
if (PART == "plate")    plate();
if (PART == "gauge")    gauge();
