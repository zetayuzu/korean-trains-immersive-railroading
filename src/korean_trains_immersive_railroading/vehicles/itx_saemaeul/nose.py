"""Class 210000 cab. Horizontal sections from the lower fairing to the crown."""

from itertools import pairwise
from math import cos, sin, tau

from korean_trains_immersive_railroading.geometry.mesh import SIDES
from korean_trains_immersive_railroading.parts.coach import sign
from korean_trains_immersive_railroading.parts.itx import glass
from korean_trains_immersive_railroading.parts.itx_shell import (
    DEPTH,
    EAVES,
    ROOF,
    WIDTH,
    panel,
    window,
)

JOIN = 5.72
CREW = 4.25

# The near-flat central screen widens at the top. Each key is a loft station.
SCREEN = {
    2.14: 0.701,
    2.16: 0.761,
    2.21: 0.808,
    2.27: 0.835,
    2.32: 0.848,
    2.37: 0.857,
    2.44: 0.871,
    2.51: 0.885,
    2.56: 0.895,
    2.63: 0.909,
    2.72: 0.927,
    2.92: 0.967,
    2.95: 0.971,
    2.98: 0.972,
    3.04: 0.96,
    3.09: 0.93,
    3.135: 0.872,
    3.15: 0.81,
}
# Inner and outer half-widths of the lamp recess. The pointed end wraps
# around the cheek towards the small cab window.
LIGHT = {
    1.77: (1.064, 1.18),
    1.80: (1.013, 1.284),
    1.86: (1.018, 1.399),
    1.94: (1.073, 1.48),
    2.02: (1.149, 1.518),
    2.085: (1.211, 1.529),
    2.14: (1.26, 1.532),
    2.16: (1.277, 1.533),
    2.21: (1.318, 1.534),
    2.27: (1.36, 1.531),
    2.32: (1.393, 1.529),
    2.37: (1.423, 1.525),
    2.44: (1.461, 1.517),
    2.51: (1.487, 1.504),
}


# The small side pane has three rounded corners. The front edge follows
# the rake of the windscreen, with a short flat at the top.
QUARTER = {
    2.32: (2.755, 3.423),
    2.37: (2.679, 3.492),
    2.44: (2.668, 3.511),
    2.51: (2.704, 3.511),
    2.56: (2.775, 3.511),
    2.63: (2.874, 3.511),
    2.72: (3.002, 3.511),
    2.92: (3.286, 3.497),
    2.95: (3.337, 3.478),
    2.98: (3.401, 3.433),
}


def front(y, z):
    """Longitudinal distance to the nose at a given height and lateral offset."""
    x = (
        0.06 + 0.58 * (y - 0.86) ** 2
        if y <= 1.54
        else 0.328192 + 1.42 * (y - 1.54) + 2.08 * max(0, y - 3.24) ** 2
    )
    return x + 0.145 * z * z + (0.58 + 0.24 * max(0, 1.7 - y)) * (abs(z) / WIDTH) ** 9


def stations(y, w):
    # Keep eight panels across each half screen, a rubber seal, and an
    # identical number of panels on each side of the headlight cutout.
    a = SCREEN.get(y, min(0.85, w * 0.67))
    if y <= 1.77:
        # Keep the columns aligned across the fairing and both paint edges.
        l, r = LIGHT[1.77]
    else:
        l, r = LIGHT.get(y, (w * 0.73, w * 0.93))
    return [
        0,
        0.009,
        *(a * i / 7 for i in range(1, 8)),
        a + 0.045,
        (a + 0.045 + l) / 2,
        *(l + (r - l) * i / 6 for i in range(7)),
        *(r + (w - r) * fraction for fraction in (0.34, 0.62, 0.84, 1)),
    ]


def bow(m, s, rows):
    def skin(paint, pts):
        m.face(paint, *pts, reverse=s < 0)
        if 1.54 <= pts[0][1] < 3.6:
            # A twisted quad must use the same diagonal on both skins.
            # Rotating once compensates for the reversed winding of the liner.
            inside = [(x + DEPTH, t, z) for x, t, z in pts]
            m.face("rimlight", *inside[1:], inside[0], reverse=s > 0)

    for (y, w), (h, v) in pairwise(rows):
        a, b = stations(y, w), stations(h, v)
        for i in range(len(a) - 1):
            pts = [
                (front(t, z), t, s * z)
                for t, z in ((y, a[i]), (y, a[i + 1]), (h, b[i + 1]), (h, b[i]))
            ]
            if i < 8 and y in SCREEN and h in SCREEN:
                glass(m, "wind", pts)
                continue
            paint = "band"
            if y < 1.54:
                paint = "shut" if i == 0 else "scarlet"
            elif y == 1.54:
                # Follow one continuous paint line from the hatch to the lamps.
                # It meets the upper corner at full width, leaving a triangle.
                edge = []
                for z in (b[i], b[i + 1]):
                    t = 1.56 + (h - 1.56) * (z / WIDTH) ** 4
                    edge.append((front(t, z), t, s * z))
                skin("scarlet", [*pts[:2], *reversed(edge)])
                pts = [*edge, *pts[2:]]
                if b[i + 1] == WIDTH:
                    pts.pop(2)
            elif y in LIGHT and h in LIGHT and 11 <= i < 17:
                paint = (
                    "gasket" if i in (11, 16) or y == 1.77 or h == 2.51 else "screen"
                )
                if y in (1.86, 1.94, 2.02) and i in (12, 13, 14, 15):
                    paint = "rimlight"
            elif i < 9 and 2.085 <= y < 3.205:
                paint = "gasket"
            skin(paint, pts)

    # Return the lower fairing to the frame, and close the crown to the roof.
    for (y, w), (h, v) in pairwise(rows):
        if y >= 1:
            break
        x, u = skirt(y), skirt(h)
        m.face(
            "dark", (x, y, 0), (x, y, s * w), (u, h, s * v), (u, h, 0), reverse=s > 0
        )
    for (y, w), paint, back in [
        (rows[0], "dark", skirt(rows[0][0])),
        (rows[-1], "band", JOIN),
    ]:
        for a, b in pairwise(stations(y, w)):
            m.face(
                paint,
                (front(y, a), y, s * a),
                (front(y, b), y, s * b),
                (back, y, s * b),
                (back, y, s * a),
                reverse=(s < 0) ^ (y < 1),
            )


def skirt(y):
    return 2.16 + 1.6 * (y - 0.4)


def cheek(m, s, lo, hi):
    y, w = lo
    h, v = hi
    x, u = front(y, w), front(h, v)

    def strip(p, a, b, c, d):
        panel(m, p, s, (a, b, y, w), (c, d, h, v), "rimlight")

    if y < 1:
        strip("scarlet", x, skirt(y), u, skirt(h))
        return
    if y >= EAVES:
        if y >= ROOF[3][0]:
            strip("crown" if y < ROOF[6][0] else "steel", x, JOIN, u, JOIN)
        else:
            strip("band", x, 4.31, u, 4.31)
            strip("scarlet", 4.31, JOIN, 4.31, JOIN)
        return

    # Paint follows the sides of the car even across the crew door.
    def edges(t, start):
        top = {1.77: start, 1.80: 2.16, 1.86: 2.446, 1.94: 2.63}.get(
            t, min(4.31, min(2.78 + 2.8 * (t - 2.02), 3.62 + 0.81 * (t - 2.32)))
        )
        bottom = min(JOIN, skirt(1) + (JOIN - skirt(1)) * (t - 1) / 1.95)
        return top, bottom

    a, b = edges(y, x)
    c, d = edges(h, u)
    if y < 1.77:
        strip("scarlet", x, b, u, d)
        strip("band", b, JOIN, d, JOIN)
        return

    if y in QUARTER and h in QUARTER:
        l, r = QUARTER[y]
        q, t = QUARTER[h]
        strip("band", x, l - 0.044, u, q - 0.044)
        strip("gasket", l - 0.044, l, q - 0.044, q)
        glass(m, "smoke", [(l, y, s * w), (r, y, s * w), (t, h, s * v), (q, h, s * v)])
        strip("gasket", r, r + 0.044, t, t + 0.044)
        x, u = r + 0.044, t + 0.044
    elif y == 2.27 or h == 3.04:
        l, r = QUARTER[h if y == 2.27 else y]
        strip("band", x, l - 0.044, u, max(u, l - 0.044))
        strip("gasket", l - 0.044, r + 0.044, max(u, l - 0.044), r + 0.044)
        x = u = r + 0.044

    a, c = max(x, a), max(u, c)
    if 2.32 <= y < 3.09:
        strip("band", x, min(a, 4.05), u, min(c, 4.05))
        if a < 4.05 or c < 4.05:
            strip("scarlet", min(a, 4.05), 4.05, min(c, 4.05), 4.05)
        strip("scarlet", 4.45, b, 4.45, d)
    else:
        strip("band", x, a, u, c)
        strip("scarlet", a, b, c, d)
    if b < JOIN or d < JOIN:
        strip("band", b, JOIN, d, JOIN)


def trim(m, s):
    # Narrow ribbons are projected onto the same bow as the surrounding paint.
    def ribbon(p, points, width, depth):
        for (y, z), (h, w) in pairwise(points):
            scale = width / ((y - h) ** 2 + (z - w) ** 2) ** 0.5
            dy, dz = (z - w) * scale, (h - y) * scale
            m.face(
                p,
                *[
                    (front(t, q) - depth, t, q * s)
                    for t, q in ((y, z), (h, w), (h + dy, w + dz), (y + dy, z + dz))
                ],
                reverse=s < 0,
            )

    ribbon(
        "rubber",
        [
            (0.4, 0.80),
            (0.54, 0.89),
            (0.68, 0.925),
            (0.86, 0.945),
            (1.05, 0.945),
            (1.23, 0.93),
            (1.4, 0.902),
            (1.54, 0.877),
            (1.67, 0.844),
            (1.77, 0.79),
            (1.83, 0.70),
            (1.86, 0.52),
            (1.87, 0.25),
            (1.87, 0),
        ],
        0.012,
        0.014,
    )
    for y, z in ((1.65, 0.46), (1.83, 0.39)):
        ribbon("gasket", [(y - 0.035, z), (y + 0.04, z)], 0.083, 0.022)
        ribbon("nickel", [(y - 0.02, z + 0.012), (y + 0.024, z + 0.012)], 0.055, 0.028)
    m.cylinder(
        "shut", 0.057, 0.86, s * 0.244, 0.161, 0.044, steps=20, longitudinal=True
    )
    for i in range(-3, 4):
        m.box(
            "rubber",
            0.03,
            0.86 + i * 0.036,
            s * 0.244,
            0.013,
            0.017,
            0.28 - 0.014 * i * i,
        )
    # The projectors are mounted on a swept surface. Keep the light groups
    # separate so IR positions both beams from the actual lens centres.
    for y, z, r, col in ((1.967, 1.265, 0.119, "lamp"), (2.218, 1.456, 0.07, "tail")):
        for i in range(16):
            a, b = (tau * j / 16 for j in (i, i + 1))

            def pt(t, rad, depth, y=y, z=z):
                v, u = y + rad * sin(t), z + 0.66 * rad * cos(t)
                return front(v, u) - depth, v, s * u

            m.face(
                "silver",
                pt(a, r, 0.035),
                pt(a, r + 0.016, 0.033),
                pt(b, r + 0.016, 0.033),
                pt(b, r, 0.035),
                reverse=s < 0,
            )
            if col == "lamp":
                m.group = f"HEADLIGHT_{1 if s < 0 else 2}_0xFFF4DE"
            m.face(col, pt(0, 0, 0.05), pt(a, r, 0.035), pt(b, r, 0.035), reverse=s < 0)
            m.group = "SHELL_1"
    if s == 1:
        for shift in (-0.048, 0.048):
            ribbon(
                "rubber",
                [(2.042 + 0.076 * i, 0.105 + shift - 0.079 * i) for i in range(10)],
                0.032,
                0.052,
            )
        ribbon(
            "gasket",
            [(2.29 + 0.08 * i, -0.552 - 0.016 * i) for i in range(11)],
            0.047,
            0.065,
        )
        ribbon("steel", [(2.02, 0.04), (2.072, 0.04)], 0.166, 0.063)


def nose(m):
    rows = [(0.4, 1.26), (0.54, 1.39), (0.68, 1.48), (0.86, 1.55)]
    rows.extend(
        (y, WIDTH)
        for y in sorted({1, 1.05, 1.23, 1.4, 1.54, *LIGHT, *SCREEN, 3.205, 3.28})
    )
    rows.extend(ROOF)
    for s in SIDES:
        bow(m, s, rows)
        for lo, hi in pairwise(rows):
            cheek(m, s, lo, hi)
        window(m, s, CREW, 2.705, 0.2, 0.385, 0.049, paint="band", tint="smoke")
        for d in SIDES:
            x = CREW + d * 0.354
            m.box("gasket", x, 2.259, s * 1.58, 0.029, 2.119, 0.022)
            m.box("silver", x + d * 0.046, 1.922, s * 1.619, 0.034, 0.95, 0.033)
            for y in (1.46, 2.39):
                m.box("steel", x + d * 0.046, y, s * 1.594, 0.047, 0.05, 0.08)
        for y in (1.22, 3.31):
            m.box("gasket", CREW, y, s * 1.58, 0.734, 0.032, 0.028)
        m.box("alloy", 4.41, 2.08, s * 1.611, 0.16, 0.04, 0.066)
        sign(m, "set", 2.407, 1.998, s * 1.58, 0.313, 0.185)
        trim(m, s)
    m.box("shut", 0.092, 1.175, 0, 0.081, 0.122, 0.117)
    m.box("nickel", 0.046, 1.175, 0, 0.018, 0.075, 0.071)
