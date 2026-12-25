// FLUX XL joint test (~25 min): two 60 x 50 x 9 mm blocks with a dowel hole and a
// half bowtie pocket each, plus 1 pin and 1 key. Push together with the pin and key
// (dry, no glue): faces flush, seam closed, key snug. Tune DOWEL_HOLE / KEY_CLEAR in
// lib/wallart.scad if not; every XL tile follows.
include <../lib/wallart.scad>
module block(side) difference() {
    translate([side < 0 ? -60 : 0, -25, 0]) cube([60, 50, XL_BASE_T]);
    dowel_cut(0, -10, side < 0 ? 180 : 0);
    bowtie_cut(0, 12, 0);
}
translate([-4, 0, 0]) block(-1);
translate([4, 0, 0]) block(1);
translate([0, 40, 0]) pin();
translate([-20, -45, 0]) bowtie_key();
