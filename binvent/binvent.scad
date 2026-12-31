// =====================================================================
//  BINVENT: holds a wheelie-bin (Muelltonne) lid open for air.
//  One clamp body + two screws of the same length and pitch:
//    clamp screw  (horizontal, inside the bin) grips the rim
//    height screw (vertical) carries the lid; 1 turn = 5 mm
//
//  Assembly coordinates: x = across the rim (0 = outer face of the rim,
//  + = into the bin), y = along the rim, z = up (0 = top of the rim).
//
//  openscad -D 'PART="plate"' -o plate.stl binvent.scad
// =====================================================================
$fn = 64;

PART    = "assembly";  // "assembly" | "body" | "height" | "clamp" | "plate" | "gauge"
RIM     = 25;          // preview only: rim width shown in the assembly
GAP     = 40;          // preview only: rim top to lid

// ---------- change these if your bin needs it ------------------------
RIM_MAX = 50;          // widest rim that fits the mouth
SCREW_L = 60;          // screw length under the head
CLR     = 0.40;        // thread clearance per side; 0.5 if too tight

// ---------- body ------------------------------------------------------
W       = 32;          // body width along the rim (= print height)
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
HEAD_H  = 8;
C_MAJ   = 8;           // clamp screw: 16 mm thread, 24 mm head
C_HEAD  = 12;
H_MAJ   = 10;          // height screw: 20 mm thread, 32 mm head
H_HEAD  = 16;

HX      = RIM_MAX + INNER_T + H_MAJ + 1;       // height screw axis (x)
CZ      = -(SCREW_L - BRIDGE) - C_HEAD - 1;    // clamp screw axis (z): the
                                               // screws can never touch
BLOCK_X = HX + H_MAJ + CLR + COVER;
LEG_Z   = CZ - C_MAJ - 5;

GAP_MIN = BRIDGE + HEAD_H;
GAP_MAX = GAP_MIN + SCREW_L - 15;              // 3 turns stay engaged
RIM_MIN = max(0, RIM_MAX + INNER_T - SCREW_L); // clamp screw fully in
echo(GAP_MIN = GAP_MIN);
echo(GAP_MAX = GAP_MAX);
echo(RIM_MIN = RIM_MIN);
echo(HX = HX);
echo(CZ = CZ);

module thread(maj, len, clr = 0)
    linear_extrude(height = len, twist = -360 * len / PITCH,
                   slices = ceil(len / PITCH * 30))
        translate([ECC, 0]) circle(r = maj - ECC + clr, $fn = 72);

module rcyl(r1, r2, h, z) translate([0, 0, z]) cylinder(r1 = r1, r2 = r2, h = h);

// Printed as modelled: head on the bed, thread up.
module screw(maj, head) {
    difference() {
        union() {
            rcyl(head - 1.2, head, 1.2, 0);
            rcyl(head, head, HEAD_H - 1.8, 1.2);
            rcyl(head, head - 0.6, 0.6, HEAD_H - 0.6);
        }
        for (a = [0:360 / round(head * 0.7):359]) rotate(a) translate([head + 1.6, 0, 1.2])
            cylinder(r = 3, h = HEAD_H);
    }
    intersection() {
        translate([0, 0, HEAD_H - 0.01]) thread(maj, SCREW_L + 0.01);
        rcyl(maj + SCREW_L - 1, maj - 2, SCREW_L + 1, HEAD_H - 1);   // 45 deg tip
    }
}

module height_screw() screw(H_MAJ, H_HEAD);
module clamp_screw()  screw(C_MAJ, C_HEAD);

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
            thread(H_MAJ, BLOCK_H + 10, CLR);
        // clamp screw
        translate([RIM_MAX - 5, CZ, W / 2]) rotate([0, 90, 0])
            thread(C_MAJ, INNER_T + 10, CLR);
    }
}

module body() translate([0, W / 2, 0]) rotate([90, 0, 0]) body_print();

module assembly() {
    color("#2f6b4f") body();
    color("#e8a33d") translate([HX, 0, GAP]) rotate([180, 0, 0]) height_screw();
    color("#e8a33d") translate([RIM + SCREW_L + HEAD_H, 0, CZ]) rotate([0, -90, 0]) clamp_screw();
}

module plate() {
    body_print();
    translate([RIM_MAX / 2, -23, 0]) height_screw();
    translate([RIM_MAX / 2, -58, 0]) clamp_screw();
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
if (PART == "height")   height_screw();
if (PART == "clamp")    clamp_screw();
if (PART == "plate")    plate();
if (PART == "gauge")    gauge();
