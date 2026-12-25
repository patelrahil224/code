// FLUX 13 · FACET — The panel as a moon whose phase is set by the light in your room.
// Large piece assembled from tiles. Design parameters live at the top of
// tools/flux/gen_xl_facet.py, which writes data.scad (geometry clipped per tile + joint
// hardware); this file only assembles it. Joint numbers: lib/wallart.scad (XL section).
include <../../../lib/wallart.scad>
include <data.scad>

PART = "assembly";   // "tile" (choose TILE and COL) | "pins" | "keys" | "assembly"
TILE = 0;            // tile index, 0 .. XL_TILES - 1 (top row first, left to right)
COL  = 0;            // colour index (0 = base slab colour)

module polys(list) for (p = list) polygon(p[0], p[1]);
module colour_body(t, c) union() {
    for (L = TILE_LAYERS[t]) if (L[0] == c) translate([0, 0, L[1]]) linear_extrude(L[2] - L[1]) polys(L[3]);
    for (M = TILE_MESH[t]) if (M[0] == c) polyhedron(M[1], M[2]);
}
module tile_part(t, c) difference() {
    union() {
        if (c == 0) linear_extrude(XL_BASE_T) polys(TILE_FOOT[t]);
        colour_body(t, c);
    }
    xl_cuts(TILE_DOWELS[t], TILE_BOWTIES[t], TILE_KEYHOLES[t]);
}
module pins() for (i = [0 : max(0, N_PINS - 1)]) translate([(i % 12) * 8, floor(i / 12) * 8, 0]) pin();
module keys() for (i = [0 : max(0, N_KEYS - 1)]) translate([(i % 5) * 46, floor(i / 5) * 14, 0]) bowtie_key();

if (PART == "tile") tile_part(TILE, COL);
else if (PART == "pins") pins();
else if (PART == "keys") keys();
else for (t = [0 : XL_TILES - 1], c = [0 : len(COLOURS) - 1]) color(COLOURS[c]) tile_part(t, c);
