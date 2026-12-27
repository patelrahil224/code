// Echoes the interface numbers of one charger so Python designs can read
// them (single source of truth: brushstand.scad). -D 'BRAND="sonicare"'
include <brushstand.scad>
BRAND = "oralb";
report(BRAND, [0]);
echo(PROC = [WALL, FLOOR, FIT_CLR, CORD_W, CORD_H, FLUSH_DROP]);
