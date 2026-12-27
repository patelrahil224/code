"""07 VEIL: the stand as a ruled-surface cage. A low drum swallows the
charger. From its rim, two families of 14 straight rods lean opposite
ways and cross into a hyperboloid that narrows around the brush handle,
ending in a slim crown whose underside is a run of tiny pointed arches
(so it prints without supports). Rods and crown are a gold filament
change above the drum. The brush lifts straight out through the crown."""
import numpy as np
import luxe

RODS = 14                 # per family
BAR = 3.6                 # square rod section
R_ROD = 34.0              # radius where rods start and end
TWIST = 7.5 * 360 / 14 / 2  # half-step offset: the two families interleave
CAGE_H = 60.0             # drum top to crown underside
CROWN_H = 8.0
PLINTH_H = 6.0


def square(r, a, dz=0.0):
    """Square section at radius r, angle a (degrees), aligned radially."""
    a = np.radians(a)
    u, v = np.array([np.cos(a), np.sin(a)]), np.array([-np.sin(a), np.cos(a)])
    c, h = r * u, BAR / 2
    return np.array([c + h * (u + v), c + h * (-u + v), c - h * (u + v), c + h * (u - v)])


def rod(x, a0, a1, z0, zb):
    p0 = R_ROD * np.array([np.cos(np.radians(a0)), np.sin(np.radians(a0))])
    p1 = R_ROD * np.array([np.cos(np.radians(a1)), np.sin(np.radians(a1))])
    def at(z):
        s = (z - z0) / (zb - z0)
        return p0 + (p1 - p0) * s
    top = at(zb + 1.5)
    lo = square(R_ROD, a0) + [x, 0]
    mid = square(R_ROD, a1) + [x, 0]
    hi = square(np.hypot(*top), np.degrees(np.arctan2(top[1], top[0]))) + [x, 0]
    return luxe.hull((lo, z0), (mid, zb)) + luxe.hull((mid, zb), (hi, zb + 1.5))


def build(brand, n):
    f = luxe.iface(brand)
    rmax = np.hypot(*luxe.coords(luxe.pocket_poly(f)).T).max()
    rd = max(R_ROD + 4.0, rmax + 4.0)
    pitch = 2 * rd + 12
    xs = [0.0] if n == 1 else [-pitch / 2, pitch / 2]
    _, zr = luxe.pocket_from_below(f, 0, 0, 0, 20.0)
    top = zr + 2.0                       # drum top
    zb = top + CAGE_H                    # crown underside

    pr = rd + 5
    low = np.vstack([luxe.circle(pr - 1.5, x, 0, 160) for x in xs])
    wide = np.vstack([luxe.circle(pr, x, 0, 160) for x in xs])
    body = luxe.hull((low, 0), (wide, 1.5), (wide, PLINTH_H - 1.5), (low, PLINTH_H))
    for x in xs:
        body += luxe.hull((luxe.circle(rd, x, 0, 160), 0), (luxe.circle(rd, x, 0, 160), top - 1.5),
                          (luxe.circle(rd - 1.5, x, 0, 160), top))
    for x in xs:
        void, zr = luxe.pocket_from_below(f, x, 0, 0, 20.0)
        body -= void
        body -= luxe.extrude(luxe.circle(20.0, x, 0), zr - 0.2, top + 1)
        body -= luxe.cord_slot(f, x, 0, 0, 80)

    step = 360 / RODS
    for x in xs:
        attach = []
        for i in range(RODS):
            a0 = i * step + 90
            for sign in (1, -1):
                body += rod(x, a0, a0 + sign * TWIST, top - 1.2, zb)
                attach.append((a0 + sign * TWIST) % 360)
        crown = luxe.extrude(luxe.circle(R_ROD + BAR / 2 - 0.12, x, 0, 224), zb, zb + CROWN_H,
                             holes=[luxe.circle(R_ROD - BAR / 2 + 0.12, x, 0, 224)])
        lip = luxe.hull((luxe.circle(R_ROD + BAR / 2 - 0.12, x, 0, 224), zb + CROWN_H - 3.0),
                        (luxe.circle(R_ROD + BAR / 2 + 0.8, x, 0, 224), zb + CROWN_H - 2.0),
                        (luxe.circle(R_ROD + BAR / 2 + 0.8, x, 0, 224), zb + CROWN_H))
        crown += lip - luxe.extrude(luxe.circle(R_ROD - BAR / 2 + 0.12, x, 0, 224), zb, zb + CROWN_H + 1)
        attach.sort()
        for k, a in enumerate(attach):
            b = attach[(k + 1) % len(attach)] + (360 if k == len(attach) - 1 else 0)
            gap = np.radians(b - a) * (R_ROD + BAR / 2) - BAR + 0.5
            if gap < 1.0:
                continue
            tri = np.array([(-gap / 2, -0.2), (gap / 2, -0.2), (0, gap / 2 * 1.2)])
            notch = luxe.extrude(tri, 0, 14).rotate([90, 0, 0]).translate([0, R_ROD + 7, zb])
            crown -= notch.rotate([0, 0, (a + b) / 2 - 90]).translate([x, 0, 0])
        body += crown
    return {"parts": {"stand": body}, "brushes": [[x, 0, 0] for x in xs],
            "removal": "up", "bays": [], "split_z": float(top + 0.05)}
