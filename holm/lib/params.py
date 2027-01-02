"""HOLM: every dimension of the system in one place (millimetres).

Change a number here, run tools/build.py, and every part follows.
"""
# ---- wood you buy ---------------------------------------------------------
ROD = 28.0        # round rod / broom handle
PLY = 6.0         # plywood for drawer boxes (boards may be any thickness)

# ---- the grip -------------------------------------------------------------
BORE = 28.6       # printed bore: 0.6 mm play, taken up by the KEY
OFFSET = 30.0     # axis-to-axis offset of two crossing rods: the grid number
WALL = 5.0        # sleeve wall at the root
R_OUT = BORE / 2 + WALL          # 19.3 sleeve radius
SLEEVE = 34.5     # half length of a KNOT sleeve

# ---- the KEY (triangular wedge) -------------------------------------------
CRUSH = 0.5       # how far the KEY bites into a rod of exactly ROD mm
KEY_TAPER = 0.06  # per face, mm/mm
KEY_TIP = -22.0   # from the contact point
KEY_HEAD = 40.0
KEY_R = (OFFSET / 2) * 2 ** 0.5 + BORE / 2 - ROD + CRUSH   # inradius at contact
KEY_ROUND = 4.0   # corner radius of the triangle
KEY_CLR = 0.35    # clearance where the KEY must not touch

# ---- lying parts (PERCH, ANCHOR, SPLICE, LEG) -----------------------------
HALF_W = R_OUT    # half thickness = print height / 2

# ---- snap parts -----------------------------------------------------------
CLIP_R = 13.85    # inner radius, slightly under the rod
CLIP_T = 3.6      # arm thickness
CLIP_WRAP = 232   # degrees of rod surface embraced
SADDLE_H = 9.0    # board floats this far above the rod
SCREW_D = 4.4     # clearance for the one system screw, 4 x 16 countersunk
SCREW_HEAD = 8.2

# ---- drawers --------------------------------------------------------------
RUN_FLOOR = 20.5  # drawer floor above the rail axis (clears the KNOT sleeve)
RUN_SLOT = PLY + 0.7
RUN_LEN = 105.0
RUN_OUT = 5.0     # drawer floor reaches this far past the rail axis
DRAWER_H = 96.0

BED = 256.0       # print volume edge
