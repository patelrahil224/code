// =====================================================================
//  clock.scad — shared movement interface, hands, feet and helpers
//  for 3D-printed wall clocks on a standard 56x56x16 mm quartz movement
//  (Amazon "12888" sweep class / Bambu Lab Clock Kit 011).
//
//  All dimensions in millimetres. See docs/MOVEMENT_AND_DFM.md.
// =====================================================================

// ---------- movement profile ----------------------------------------
MOVEMENT      = "12888";   // "12888" | "bambu011" | "hightorque"
MOV_W         = 56;        // body width/height
MOV_D         = 16;        // body depth
MOV_POCKET    = 57.5;      // square pocket (0.75 mm clearance per side)
SHAFT_HOLE    = 8.6;       // threaded bushing 7.7–8.0 -> 8.6 clearance
HUB_T         = 3.0;       // dial material clamped at the shaft
HUB_BOSS_D    = 62;        // flat clamping land behind the face

// ---------- hand bores (calibrate with calibration/hand_fit_test) ----
HOUR_BORE     = 5.15;
MIN_BORE      = 3.20;
MIN_FLAT      = 2.60;      // distance across the two flats
SEC_BORE      = 1.00;
HAND_T        = 1.2;       // printed hand blade thickness
COLLAR_H      = 1.0;       // extra collar height around the bore
SEC_CAP_D     = 8.4;       // closed cap on the second hand

// ---------- hand stack above the face datum (for previews) -----------
HOUR_Z        = 3.5;
MIN_Z         = 6.0;
SEC_Z         = 8.5;

// ---------- design-rule limits --------------------------------------
SWEEP_CLEAR   = 2.0;       // max relief above datum inside the hand sweep
MAX_MIN_HAND  = 120;       // printed minute hand length limit

// ---------- feet / hanging -------------------------------------------
FOOT_D        = 10;
FOOT_PEG_D    = 6.0;
FOOT_PEG_H    = 2.0;       // glued (CA) into a 2.4 mm socket
FOOT_SOCKET_D = 6.3;       // sliding fit for the peg
FOOT_H        = 18;        // stand-off: movement depth + 2 mm

$fn = $preview ? 48 : 96;

// ===================================================================
//  Helpers
// ===================================================================
function polar(r, a) = [r*cos(a), r*sin(a)];
// clock angle: 0 = 12 o'clock, clockwise positive, returns math angle
function ca(clock_deg) = 90 - clock_deg;
function hour_ang(h) = ca(h*30);

module at_hours(r, n=12, rot=true) {
    for (i = [0:n-1]) {
        a = ca(i*360/n);
        translate([r*cos(a), r*sin(a), 0])
            if (rot) rotate([0,0,a]) children(); else children();
    }
}

module ring2d(ro, ri) { difference() { circle(r=ro); circle(r=ri); } }

module sector2d(r, a0, a1, steps=24) {
    polygon(concat([[0,0]],
        [for (i=[0:steps]) polar(r, a0 + (a1-a0)*i/steps)]));
}

// ===================================================================
//  Movement interface — subtract from a dial whose front is at face_z
//  and whose back is at z = 0.
// ===================================================================
module movement_cut(face_z, pocket=true, anti_rot=false) {
    // shaft hole
    translate([0,0,-1]) cylinder(d=SHAFT_HOLE, h=face_z+50);
    // back pocket so exactly HUB_T remains at the shaft
    if (pocket && face_z > HUB_T + 0.01)
        translate([-MOV_POCKET/2, -MOV_POCKET/2, -1])
            cube([MOV_POCKET, MOV_POCKET, face_z - HUB_T + 1]);
    // optional anti-rotation slot (measure your movement first)
    if (anti_rot)
        translate([0, 12, -1]) cylinder(d=2.4, h=face_z+2);
}

// the solid land the movement clamps against (add to sparse dials)
module hub_boss(face_z, d=HUB_BOSS_D) {
    cylinder(d=d, h=face_z);
}

// back sockets for stand-off feet (blind, from the back)
module feet_sockets(r, n=3, start=0, depth=FOOT_PEG_H+0.4) {
    for (i=[0:n-1]) {
        a = ca(start + i*360/n);
        translate([r*cos(a), r*sin(a), -0.01])
            cylinder(d=FOOT_SOCKET_D, h=depth);
    }
}
// solid pads to add under the socket positions on sparse/openwork dials
module feet_pads(r, n=3, start=0, h=FOOT_PEG_H+1.6, d=FOOT_D+4) {
    for (i=[0:n-1]) {
        a = ca(start + i*360/n);
        translate([r*cos(a), r*sin(a), 0]) cylinder(d=d, h=h);
    }
}

// A printable stand-off foot. The top foot has a keyhole for a screw.
// Printed upright (peg up). Rubber bumper optional on the wall end.
module foot(keyhole=false, h=FOOT_H) {
    difference() {
        union() {
            cylinder(d=FOOT_D + (keyhole ? 6 : 0), h=h);
            translate([0,0,h-0.01]) cylinder(d=FOOT_PEG_D, h=FOOT_PEG_H);
        }
        if (keyhole) {
            // keyhole: 9.5 mm head, 4.8 mm slot, 3.5 mm behind the wall face
            translate([0,0,-0.01]) cylinder(d=9.5, h=3.5);
            translate([0,0,-0.01]) hull() {
                cylinder(d=4.8, h=7);
                translate([0,5.5,0]) cylinder(d=4.8, h=7);
            }
            translate([0,0,3.49]) hull() {
                cylinder(d=9.5, h=3.5);
                translate([0,5.5,0]) cylinder(d=9.5, h=3.5);
            }
        }
    }
}

// ===================================================================
//  Hands
//  All hands are drawn pointing +Y (12 o'clock), bore at the origin,
//  printed flat on the bed (z = 0 .. HAND_T + COLLAR_H).
// ===================================================================
module bore2d(kind) {
    if (kind == "hour") circle(d=HOUR_BORE, $fn=48);
    else if (kind == "minute")
        intersection() { circle(d=MIN_BORE, $fn=48);
                         square([MIN_FLAT, MIN_BORE+1], center=true); }
    else circle(d=SEC_BORE, $fn=24);
}
function collar_d(kind) = kind=="hour" ? 9 : kind=="minute" ? 7 : 3.6;

// generic tapered blade, width w0 at root, w1 at tip
module taper2d(len, w0, w1, tail=0, tw=0) {
    polygon([[-w0/2,0],[ -w1/2,len],[w1/2,len],[w0/2,0]]);
    if (tail > 0) polygon([[-w0/2,0],[-tw/2,-tail],[tw/2,-tail],[w0/2,0]]);
}

module hand_profile(style, kind, len, w) {
    cd = collar_d(kind);
    union() {
        circle(d=cd + 2.4);
        if (style == "baton") {
            hull() { translate([0, len - w*0.35]) circle(d = w*0.7); circle(d = w); }
            hull() { circle(d = w); translate([0, -len*0.17]) circle(d = w*1.15); }
        } else if (style == "needle") {
            taper2d(len, w, w*0.25, len*0.22, w*0.9);
        } else if (style == "leaf") {
            hull() { circle(d=w*0.6); translate([0,len*0.55]) scale([1,3.2]) circle(d=w*1.6);
                     translate([0,len]) circle(d=0.8); }
        } else if (style == "skeleton") {
            difference() {
                hull() { circle(d=w*1.3); translate([0,len]) circle(d=1.2); }
                hull() { translate([0,cd*0.9]) circle(d=w*0.5); translate([0,len*0.82]) circle(d=0.4); }
            }
        } else if (style == "sun") {          // arm + pierced sun disc
            translate([-w*0.25,0]) square([w*0.5, len - w*1.4]);
            translate([0, len - w*1.4]) difference() {
                circle(d=w*2.8); circle(d=w*1.6);
            }
            for (i=[0:11]) translate([0,len - w*1.4]) rotate(i*30)
                translate([-0.6, w*1.4 - 0.2]) square([1.2, w*0.9]);
        } else if (style == "moon") {         // arm + crescent
            translate([-w*0.22,0]) square([w*0.44, len - w*1.5]);
            translate([0,len - w*1.5]) difference() {
                circle(d=w*3); translate([w*0.7, w*0.35]) circle(d=w*2.7);
            }
        } else if (style == "brush") {        // calligraphic tapered curve
            polygon(concat(
                [for (t=[0:0.05:1]) [ -w/2*(1-t*0.9) + 2*sin(t*180)*t, len*t ]],
                [for (t=[1:-0.05:0]) [  w/2*(1-t*0.95) + 2*sin(t*180)*t, len*t ]]));
            translate([0,-len*0.12]) circle(d=w*1.2);
        } else if (style == "arm") {          // tonearm with headshell
            translate([-w*0.2,-len*0.15]) square([w*0.4, len*0.9]);
            translate([0,-len*0.15]) circle(d=w*2.2);
            translate([0,len*0.75]) rotate(-18) translate([-w*0.6,0]) square([w*1.2, len*0.25]);
        } else if (style == "lollipop") {     // seconds: needle + disc
            translate([-0.6, -len*0.25]) square([1.2, len*1.25]);
            translate([0,len*0.78]) circle(d=w);
        } else {
            taper2d(len, w, w*0.5);
        }
    }
}

// faceted hands: a kite with a raised ridge, so each half catches the light
// differently. WB = widest point as a fraction of the length.
module faceted_blade(kind, len, w, t, wb) {
    tail = len * 0.20;
    module half(y0, y1, yw, wy, ridge) hull() {
        linear_extrude(t * 0.5) polygon([[0, y0], [-wy/2, yw], [0, y1], [wy/2, yw]]);
        translate([-0.15, y0 + 1.2, 0]) cube([0.3, max(y1 - y0 - 3.2, 1), t + ridge]);
    }
    half(-tail * 0.3, len, len * wb, w, 0.5);
    half(-tail, len * 0.25, -tail * 0.45, w * 0.8, 0.3);
}
// softened edge on every flat hand: the top 0.3 mm steps in by 0.3 mm
module soft_blade(style, kind, len, w, t) {
    linear_extrude(t - 0.3) hand_profile(style, kind, len, w);
    linear_extrude(t) offset(delta = -0.3) hand_profile(style, kind, len, w);
}

module hand(style="baton", kind="minute", len=100, w=5, t=HAND_T) {
    cd = collar_d(kind);
    difference() {
        union() {
            if (style == "dauphine")    faceted_blade(kind, len, w, t, 0.22);
            else if (style == "sword")  faceted_blade(kind, len, w, t, 0.72);
            else                        soft_blade(style, kind, len, w, t);
            if (kind == "second") {     // capped hub: hides the shaft and the minute collar
                cylinder(d = SEC_CAP_D, h = t + COLLAR_H);
                translate([0, 0, t + COLLAR_H - 0.01]) cylinder(d1 = SEC_CAP_D, d2 = SEC_CAP_D - 2, h = 0.6);
            } else {
                linear_extrude(t) circle(d = cd + 2.4);
                cylinder(d = cd, h = t + COLLAR_H);
            }
        }
        // the second-hand bore is blind (same 1.8 mm grip on the pin as before)
        translate([0,0,-1]) linear_extrude(kind == "second" ? t + COLLAR_H + 1 : t + COLLAR_H + 3) bore2d(kind);
    }
}

// preview helper: place a hand at clock angle (deg, 0 = 12) and height
module place_hand(clock_deg, z) {
    translate([0,0,z]) rotate([0,0,-clock_deg]) children();
}
