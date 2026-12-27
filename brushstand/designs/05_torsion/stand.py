"""05 TORSION: Gaudi's double twist. A 12-point star turned clockwise and
anticlockwise at once, keeping only where both overlap, melts from a
sharp-edged base into a plain circle that rims the brush. The charger is
loaded from underneath and disappears completely. A gold crown ring sits
flush in the top. Two brushes: a mirrored pair of columns, twisting
towards each other."""
import numpy as np
import luxe

POINTS = 12
TWIST = 78.0          # degrees turned over the column height, each way
R_BASE, R_TOP = 39.5, 26.5
AMP_BASE, AMP_TOP = 0.16, 0.0
BASE_H = 5.0          # pedestal under the column
BORE = 20.0           # brush bore radius above the charger
ABOVE_SEAT = 74.0     # column top above the brush seat
RING_IN, RING_OUT, RING_T = BORE, 23.8, 2.0
GAP = 12.0            # between two columns
N = 216


def radius(phi, s, zs, turn, sign):
    """Column radius at angle phi, s = z / height in [0, 1]."""
    R = R_BASE if zs <= 0 else R_TOP + (R_BASE - R_TOP) * (1 - zs) ** 2
    amp = AMP_BASE + (AMP_TOP - AMP_BASE) * s ** 1.6
    th = np.radians(turn * s) * sign
    lobe = lambda a: (0.5 + 0.5 * np.cos(POINTS * a)) ** 0.8
    both = np.minimum(lobe(phi - th), lobe(phi + th))
    one = lobe(phi - th)
    return R * (1 + amp * (0.55 * both + 0.45 * one - 0.45))


def build(brand, n):
    f = luxe.iface(brand)
    H = f["seat"] + ABOVE_SEAT
    zp = f["ch"] + 8.0                       # taper starts above the charger
    pitch = 2 * R_BASE * (1 + AMP_BASE) + GAP
    xs = [0.0] if n == 1 else [-pitch / 2, pitch / 2]
    zs = np.linspace(BASE_H - 0.01, H, int((H - BASE_H) / 1.4) + 1)

    plinth_r = R_BASE * (1 + AMP_BASE / 2) + 5
    low = np.vstack([luxe.circle(plinth_r - 1.2, x, 0, 160) for x in xs])
    top = np.vstack([luxe.circle(plinth_r, x, 0, 160) for x in xs])
    body = luxe.hull((low, 0), (top, 1.2), (top, BASE_H - 1.2), (low, BASE_H))
    ring_parts = None
    for i, x in enumerate(xs):
        sign = 1 if i == 0 else -1
        col = luxe.polar_loft(
            zs, lambda p, z: radius(p, z / H, max(z - zp, 0) / (H - zp), TWIST, sign), x, 0, N)
        body += col
    for i, x in enumerate(xs):
        void, zr = luxe.pocket_from_below(f, x, 0, H, BORE)
        body -= void
        body -= luxe.extrude(luxe.circle(BORE, x, 0), zr - 0.2, H + 5)
        body -= luxe.cord_slot(f, x, 0, 0, 80)
        body -= luxe.extrude(luxe.circle(RING_OUT, x, 0), H - RING_T, H + 5,
                             holes=[luxe.circle(RING_IN - 0.3, x, 0)])
        r = luxe.extrude(luxe.circle(RING_OUT - 0.15, x, 0), H - RING_T, H + 0.4,
                         holes=[luxe.circle(RING_IN, x, 0)])
        ring_parts = r if ring_parts is None else ring_parts + r
    return {"parts": {"stand": body, "crown": ring_parts},
            "brushes": [[x, 0, 0] for x in xs], "removal": "up", "bays": []}
