// FLUX keyhole fit test + screw-depth shim. Print face up (~15 min).
// 1. Drive a Ø4 screw through the shim's slot until the head touches it,
//    pull the shim out: the head now sits SCREW_GAP off the wall.
// 2. Hang the test block on it. If the head binds, raise KH_HEAD_D / KH_CAV
//    in lib/wallart.scad; every FLUX design picks the new values up.
include <../lib/wallart.scad>
with_keyholes([[0, -4]])
    translate([-15, -14, 0]) cube([30, 32, KH_MIN_T + 0.8]);
// shim (fork), SCREW_GAP thick
translate([25, -14, 0]) difference() {
    cube([18, 32, SCREW_GAP]);
    translate([9 - (SCREW_D + 0.6) / 2, -0.01, -0.01]) cube([SCREW_D + 0.6, 20, SCREW_GAP + 0.02]);
}
