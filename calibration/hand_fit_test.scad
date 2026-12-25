// Hand-bore fit test. Print once (0.12 mm layers, 100% infill) and try
// each tab on your movement. Copy the best values into lib/clock.scad
// (HOUR_BORE, MIN_BORE, MIN_FLAT). Labels are engraved: H<d> / M<d>x<flat>.
include <../lib/clock.scad>

PART = "test";

hour_vals = [4.95, 5.05, 5.15, 5.25, 5.35];
min_vals  = [[3.10,2.50],[3.20,2.50],[3.20,2.60],[3.30,2.70],[3.40,2.80]];

module tab(label) {
    difference() {
        hull() { circle(d=12); translate([0,14]) square([12,1], center=true); }
        translate([0,9]) rotate(90) text(label, size=2.4, font="Liberation Sans:style=Bold",
                                       halign="center", valign="center");
    }
}

for (i=[0:4]) translate([i*15, 0, 0]) difference() {
    linear_extrude(2) tab(str("H", hour_vals[i]));
    translate([0,0,-1]) cylinder(d=hour_vals[i], h=5, $fn=64);
}
for (i=[0:4]) translate([i*15, 26, 0]) difference() {
    linear_extrude(2) tab(str(min_vals[i][0]));
    translate([0,0,-1]) linear_extrude(5) intersection() {
        circle(d=min_vals[i][0], $fn=64);
        square([min_vals[i][1], 10], center=true);
    }
}
// shaft clearance checks
for (i=[0:2]) translate([i*20, 52, 0]) difference() {
    cylinder(d=16, h=3);
    translate([0,0,-1]) cylinder(d=[8.4,8.6,8.8][i], h=5);
}
