// 19 · HARMONOGRAPH — "the clock as a pendulum's drawing"
// One continuous line traced by a decaying two-pendulum rotary harmonograph
// (tools/gen_harmonograph.py). The pendula beat twelve times per
// revolution, so the outermost turn has exactly twelve lobes — the hours —
// and a 0.045 detune makes the inner turns precess into a woven rosette.
// Openwork in silk copper: the line simply floats on the wall.
include <../../lib/clock.scad>
include <trace.scad>

PART   = "assembly";   // line | hour | minute | second | foot | foot_key
FACE_Z = HUB_T;
LINE_H = 3.0;

module line() {
    difference() {
        union() {
            linear_extrude(LINE_H) for (p = TRACE) polygon(p[0], p[1]);
        }
        // a gently dished medallion around the hub
        translate([0, 0, FACE_Z - 0.6]) linear_extrude(1) ring2d(27, 25.6);
        movement_cut(FACE_Z, pocket = false);
        for (p = PADS) translate([p[0], p[1], -0.01]) cylinder(d = FOOT_SOCKET_D, h = 2.4, $fn = 32);
    }
}

module hour_hand()   { hand("sword",  "hour",   58, 7); }
module minute_hand() { hand("sword",  "minute", 92, 5.5); }
module second_hand() { hand("needle", "second", 96, 1.2, t = 0.8); }

if (PART == "line")     line();
if (PART == "hour")     hour_hand();
if (PART == "minute")   minute_hand();
if (PART == "second")   second_hand();
if (PART == "foot")     foot(false);
if (PART == "foot_key") foot(true);
if (PART == "assembly") {
    color("#CF8A52") line();
    color("#F6EEDC") place_hand(304.75, FACE_Z + HOUR_Z) hour_hand();
    color("#F6EEDC") place_hand(57, FACE_Z + MIN_Z) minute_hand();
    color("#F6EEDC") place_hand(180, FACE_Z + SEC_Z) second_hand();
}
