// Calibration parts: print these before any stand.
//   fit_test       the standard head alone: does your puck press in, and hold?
//   magnet_insert  non-charging puck stand-in carrying an N52 ring
//   pin            joint pin (2 per head)
include <../lib/magstand.scad>
PART = "fit_test";
if (PART == "fit_test") fit_test();
if (PART == "magnet_insert") magnet_insert();
if (PART == "pin") pin();
