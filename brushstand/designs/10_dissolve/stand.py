"""10 DISSOLVE: a stone monolith that evaporates as it rises. Solid at the
foot, its walls open into diamond perforations that grow towards the top,
and a gold liner around each brush glows through them. Toothpaste stands
in its own chamber beside (or between) the brushes. Diamonds are taller
than wide, so every opening prints without supports."""
import numpy as np

import luxe

SKIN = 2.4             # shell wall
RIM = 14.0             # zone beyond the pocket
PASTE_W = 52.0
UP = 80.0              # height above the brush seat
CORNER = 14.0
PITCH_X, PITCH_Z = 11.0, 14.0
A_MIN, A_MAX, TALL = 0.9, 4.2, 1.25
LOW = 16.0             # first dimples


def diamonds(x0, x1, face, facing, zlo, zhi, zth, axis="y"):
    """Staggered diamonds on one face, growing with height. Below zth they
    are 1.0 mm dimples (1.4 mm of wall remains); above it they cut through."""
    out = []
    rows = int((zhi - zlo) / (PITCH_Z / 2)) + 1
    for r in range(rows):
        z = zlo + r * PITCH_Z / 2
        a = A_MIN + (A_MAX - A_MIN) * (r / max(rows - 1, 1)) ** 1.1
        depth = 1.0 if z - TALL * a < zth else 6.0
        offset = PITCH_X / 2 if r % 2 else 0.0
        k = int((x1 - x0) / PITCH_X) + 2
        for i in range(-k, k + 1):
            x = (x0 + x1) / 2 + offset + i * PITCH_X
            if x - a < x0 or x + a > x1:
                continue
            prof = np.array([(x - a, z), (x, z - TALL * a), (x + a, z), (x, z + TALL * a)])
            m = luxe.extrude(prof, -2, depth).rotate([90, 0, 0])     # y in [-depth, 2]
            if axis == "y":
                m = m.translate([0, face + depth - 2 if facing < 0 else face, 0])
            else:
                m = m.rotate([0, 0, 90])                             # x in [-2, depth]
                m = m.translate([face if facing < 0 else face - depth + 2, 0, 0])
            out.append(m)
    return out


def build(brand, n):
    f = luxe.iface(brand)
    seat = f["seat"]
    bw = f["pw"] + RIM
    d = max(f["pd"] + RIM, 56.0)
    H = seat + UP
    widths = [bw, PASTE_W] if n == 1 else [bw, PASTE_W, bw]
    kinds = ["brush", "paste"] if n == 1 else ["brush", "paste", "brush"]
    W = sum(widths)
    zones, x = [], -W / 2
    for k, w in zip(kinds, widths):
        zones.append((k, x, x + w))
        x += w

    outline = lambda g: luxe.rrect(-W / 2 - g, W / 2 + g, -d / 2 - g, d / 2 + g, CORNER + g)
    body = luxe.hull((outline(-2.4), 0), (outline(-2.4), 1.6), (outline(0), 1.6 + 2.9),
                     (outline(0), H - 1.0), (outline(-1.0), H))
    liners, brushes, bays, cuts = None, [], [], []
    through = 40.0
    for kind, x0, x1 in zones:
        left = x0 + (SKIN if x0 <= -W / 2 + 0.1 else SKIN / 2)
        right = x1 - (SKIN if x1 >= W / 2 - 0.1 else SKIN / 2)
        void = luxe.rrect(left, right, -d / 2 + SKIN, d / 2 - SKIN, CORNER - SKIN)
        cx = (x0 + x1) / 2
        if kind == "brush":
            pocket, zr = luxe.pocket_from_below(f, cx, 0, H, 20.0)
            z_led = zr + 2.0
            body -= pocket
            body -= luxe.extrude(luxe.circle(20.0, cx, 0), zr - 0.2, z_led + 0.1)
            body -= luxe.extrude(void, z_led, H + 2)
            body -= luxe.cord_slot(f, cx, 0, 0, d)
            tube = luxe.extrude(luxe.circle(21.8, cx, 0), z_led, H - 1.0, holes=[luxe.circle(20.0, cx, 0)])
            liners = tube if liners is None else liners + tube
            brushes.append([cx, 0, 0])
            through = max(through, z_led + 1.0)
        else:
            body -= luxe.extrude(void, f["floor"], H + 2)
            body -= luxe.extrude(luxe.circle(2.0, cx, 0), -1, f["floor"] + 1)
            bays.append(["toothpaste", cx, 0, 34, 30, f["floor"], float(H)])
    for face, facing in ((-d / 2, -1), (d / 2, 1)):
        cuts += diamonds(-W / 2 + 11, W / 2 - 11, face, facing, LOW, H - 8, through)
    for face, facing in ((-W / 2, -1), (W / 2, 1)):
        cuts += diamonds(-d / 2 + 12, d / 2 - 12, face, facing, LOW, H - 8, through, axis="x")
    for c in cuts:
        body -= c
    return {"parts": {"stand": body, "liner": liners}, "brushes": brushes, "removal": "up", "bays": bays}
