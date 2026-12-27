"""A faceted cab loft with inset lights and a continuous windscreen opening."""

from itertools import pairwise

from korean_trains_immersive_railroading.geometry.mesh import SIDES
from korean_trains_immersive_railroading.parts.coach import sign
from korean_trains_immersive_railroading.parts.itx import glass

from .surfaces import DEPTH, ROOF, WIDTH, panel, window

JOIN = 5.25
CREW = 3.875

# Heights and half-widths of the clear opening, not a decal over the shell.
WINDSCREEN = {
    2.085: 0.73,
    2.11: 0.82,
    2.18: 0.92,
    2.26: 0.96,
    2.4: 1,
    2.46: 1.01,
    2.5: 1.013,
    2.9: 1.08,
    2.96: 1.08,
    3.02: 1.06,
    3.10: 1.02,
    3.16: 0.945,
    3.18: 0.84,
}
# Leading and trailing edges of the white stripe in side elevation.
STRIPE = {
    1: (1.26, 1.26),
    1.24: (1.66, 1.89),
    1.5: (2.20, 2.66),
    1.53: (2.2672, 2.7528),
    1.56: (2.3344, 2.8456),
    1.60: (2.424, 2.969),
    1.6875: (2.62, 3.24),
    1.90625: (3.24, 3.24),
}


def front(y, z):
    """Distance from the front coupling plane. Mirror the same bow on both sides."""
    bow = 0.125 + (2.21 if y < 0.84 else 0.72) * (y - 0.84) ** 2
    if y >= 1.60:
        bow = 0.541 + 1.34 * (y - 1.60) + max(0, y - 3.36) ** 2 * 4
    return bow + 0.208 * z * z + 0.32 * max(0, (z - 1.12) / 0.455) ** 3


def section(y, width):
    """Matching stations across hatch, windshield seal, paint line and cheek."""
    if y < 2.085:
        edge = 0.44 + 0.09 * min(y, 1.5) + max(0, y - 1.7) * 1.45
        inside = edge - 0.062
    else:
        inside = WINDSCREEN.get(y, min(0.84, width - 0.18))
        edge = min(width - 0.01, max(inside + 0.10, 1.14 + (y - 2.085) * 0.93))
    return [
        0,
        0.011,
        *(inside * i / 7 for i in range(1, 8)),
        inside + 0.055,
        edge,
        *(edge + (width - edge) * i / 6 for i in range(1, 7)),
    ]


def bow_skin(m, s, rows):
    for (y, z), (h, w) in pairwise(rows):
        lo, hi = section(y, z), section(h, w)
        for i in range(len(lo) - 1):
            points = [
                (front(v, u), v, u * s)
                for v, u in ((y, lo[i]), (y, lo[i + 1]), (h, hi[i + 1]), (h, hi[i]))
            ]
            if i < 8 and y in WINDSCREEN and h in WINDSCREEN:
                glass(m, "wind", points)
                continue
            paint = "band"
            if 2.015 <= y < 3.25 and i < 9:
                paint = "gasket"
            elif y < 1.53 and i in (0, 9):
                paint = "rimlight"
            elif 1.53 <= y < 1.56 and i < 14:
                paint = "rubber"
            elif i >= 10 and y < 2.5:
                paint = "scarlet"
            m.face(paint, *points, reverse=s < 0)
            if 1.53 <= y < 3.53:
                m.face(
                    "rimlight",
                    *[(x + DEPTH, v, u) for x, v, u in points],
                    reverse=s > 0,
                )
    # Close the tapered underside where the skirt returns to the underframe.
    for (y, z), (h, w) in pairwise(rows):
        if y >= 1:
            break
        x = 2.58 + 1.48 * (y - 0.34)
        u = 2.58 + 1.48 * (h - 0.34)
        m.face(
            "dark", (x, y, 0), (x, y, s * z), (u, h, s * w), (u, h, 0), reverse=s > 0
        )
    for (y, z), paint in ((rows[0], "dark"), (rows[-1], "steel")):
        for a, b in pairwise(section(y, z)):
            pts = [(front(y, a), y, a * s), (front(y, b), y, b * s)]
            m.face(
                paint,
                *pts,
                (JOIN if y > 3 else 2.58, y, b * s),
                (JOIN if y > 3 else 2.58, y, a * s),
                reverse=(s < 0) ^ (y < 1),
            )


def cab_strip(m, s, lower, upper):
    y, z = lower
    h, w = upper
    a, b = front(y, z), front(h, w)

    def strip(p, l, r, u, v, lining="rimlight"):
        panel(m, p, s, (l, r, y, z), (u, v, h, w), lining)

    if y < 1:
        strip("scarlet", a, 1.26, b, 1.26)
        strip("band", 1.26, 2.58 + 1.48 * (y - 0.34), 1.26, 2.58 + 1.48 * (h - 0.34))
    elif y < 1.90625:
        l, r = STRIPE[y]
        u, v = STRIPE[h]
        strip("scarlet", a, l, b, u)
        if h <= 1.6875:
            strip("chalk", l, r, u, v)
            strip("band", r, JOIN, v, JOIN)
        else:
            strip("chalk", l, JOIN, u, JOIN)
    elif 2.26 <= y < 2.96:
        if y >= 2.4:
            strip("scarlet", a, a + 0.06, b, b + 0.06)
            if y == 2.4 or h == 2.96:
                strip("gasket", a + 0.06, 3.39, b + 0.06, 3.39)
            else:
                strip("gasket", a + 0.06, a + 0.108, b + 0.06, b + 0.108)
                glass(
                    m,
                    "wind",
                    [
                        (a + 0.108, y, z * s),
                        (3.325, y, z * s),
                        (3.325, h, w * s),
                        (b + 0.108, h, w * s),
                    ],
                )
                strip("gasket", 3.325, 3.39, 3.325, 3.39)
            strip("scarlet", 3.39, CREW - 0.20, 3.39, CREW - 0.20)
        else:
            strip("scarlet", a, CREW - 0.20, b, CREW - 0.20)
        strip("scarlet", CREW + 0.20, JOIN, CREW + 0.20, JOIN)
    elif y >= 3.25:
        edge = 3.85 + (y - 3.25) * 3.5
        top = 3.85 + (h - 3.25) * 3.5
        if y >= ROOF[3][0]:
            strip("steel" if y >= ROOF[6][0] else "crown", a, JOIN, b, JOIN)
        else:
            strip("band", a, edge, b, top)
            strip("scarlet", edge, JOIN, top, JOIN)
    else:
        strip("scarlet", a, JOIN, b, JOIN)


def cab_wall(m, s, rows):
    for lower, upper in pairwise(rows):
        cab_strip(m, s, lower, upper)
    window(m, s, CREW, 2.61, 0.20, 0.35, 0.071, tint="smoke")


def fittings(m, s):
    # Thin raised strips follow the bow, with independent IR light groups.
    def patch(p, y, z, h, w, depth, height):
        pts = [
            (front(v, u) - depth, v, u * s)
            for v, u in ((y, z), (h, w), (h + height, w), (y + height, z))
        ]
        m.face(p, *pts, reverse=s < 0)

    # Separate the closed coupler cover from the fixed side fairings.
    seam = [
        (0.34, 0.825),
        (0.465, 0.942),
        (0.56, 1.02),
        (0.68, 1.082),
        (0.84, 1.137),
        (1, 1.15),
        (1.24, 1.18),
        (1.5, 1.222),
        (1.53, 1.238),
    ]
    for (y, z), (h, w) in pairwise(seam):
        m.face(
            "shut",
            *[
                (front(v, u) - 0.016, v, u * s)
                for v, u in ((y, z), (y, z + 0.021), (h, w + 0.021), (h, w))
            ],
            reverse=s < 0,
        )
    for x in (1.62, 2.26):
        m.box("rimlight", x, 0.744, s * 1.58, 0.018, 0.334, 0.014)
    for y in (0.586, 0.902):
        m.box("rimlight", 1.94, y, s * 1.58, 0.654, 0.018, 0.014)
    m.box("alloy", 1.81, 0.785, s * 1.594, 0.069, 0.038, 0.02)
    for i in range(5):
        y = 1.71 + 0.046 * i
        patch("gasket", y, 0, y, 0.386 + i * 0.037, 0.024, 0.022)

    def lamp(u):
        t = (u - 0.744) / 0.654
        return 1.744 + 0.45 * t - 0.151 * t * t

    for i in range(6):
        z = 0.744 + 0.109 * i

        for col, offset, depth, height, length in (
            ("shut", -0.14, 0.032, 0.26, 0.109),
            ("gasket", -0.038, 0.044, 0.141, 0.109),
            ("tail", -0.115, 0.052, 0.044, 0.104),
            ("lamp", 0, 0.065, 0.068, 0.081),
        ):
            if col == "lamp":
                m.group = f"HEADLIGHT_{1 if s < 0 else 2}_0xFFF4DE"
            patch(
                col,
                lamp(z) + offset,
                z,
                lamp(z + length) + offset,
                z + length,
                depth,
                height,
            )
            m.group = "SHELL_1"
    for i in range(4):
        patch("gasket", 3.30, i * 0.103, 3.30, (i + 1) * 0.103, 0.032, 0.204)
        m.group = "HEADLIGHT_3_0xFFF4DE"
        patch("lamp", 3.36, i * 0.078, 3.36, i * 0.078 + 0.061, 0.062, 0.082)
        m.group = "SHELL_1"
    for off in (0, 0.056):
        for i in range(4):
            patch(
                "rubber",
                2.035 + i * 0.106,
                0.124 + off + i * 0.141,
                2.141 + i * 0.106,
                0.265 + off + i * 0.141,
                0.047,
                0.029,
            )
    for i in range(4):
        y = 2.21 + i * 0.18
        z = 0.675 + i * 0.04
        m.face(
            "gasket",
            *[
                (front(v, u) - 0.07, v, u * s)
                for v, u in (
                    (y, z),
                    (y, z + 0.034),
                    (y + 0.18, z + 0.074),
                    (y + 0.18, z + 0.04),
                )
            ],
            reverse=s < 0,
        )
    m.box("iron", front(2.02, 0.15) - 0.064, 2.02, 0.151 * s, 0.113, 0.074, 0.139)


def shell(m):
    heights = (0.34, 0.465, 0.56, 0.68, 0.84, *STRIPE, 2.015, *WINDSCREEN, 3.25)
    rows = [(y, WIDTH - max(0, 0.56 - y) * 0.6) for y in heights] + ROOF
    m.group = "SHELL_1"
    for s in SIDES:
        bow_skin(m, s, rows)
        cab_wall(m, s, rows)
        fittings(m, s)


def nose(m):
    shell(m)
    # The cab cowl closes the gap below the windscreen and behind the dashboard.
    for start, end, half in (
        (1.358, 1.546, 0.58),
        (1.546, 1.753, 1.065),
        (1.753, 2.28, 1.258),
        (2.28, 3.222, 1.459),
    ):
        m.box("rimlight", (end + start) / 2, 1.909, 0, end - start, 0.282, 2 * half)
    m.box("slate", 2.395, 1.524, 0, 1.722, 0.629, 2.19)
    for s in SIDES:
        m.box("rimlight", 2.74, 1.99, 1.306 * s, 1.49, 0.36, 0.425)
        for d in SIDES:
            m.box("gasket", CREW + 0.353 * d, 2.255, 1.58 * s, 0.024, 1.97, 0.018)
        for y in (1.279, 3.229):
            m.box("gasket", CREW, y, 1.58 * s, 0.711, 0.03, 0.018)
        m.box("shut", 4.615, 2.08, 1.58 * s, 0.021, 1.94, 0.018)
        m.box("shut", 4.835, 3.04, 1.58 * s, 0.46, 0.022, 0.018)
        m.box("shut", 5.055, 3.209, 1.58 * s, 0.021, 0.355, 0.018)
        for d in SIDES:
            x = CREW + d * 0.556
            m.box("shut", x, 1.973, 1.585 * s, 0.102, 1.381, 0.029)
            m.box("steel", x, 1.663, 1.628 * s, 0.041, 0.617, 0.041)
            m.box("silver", x, 2.29, 1.628 * s, 0.041, 0.637, 0.041)
            for h in (1.352, 2.601):
                m.box("silver", x, h, 1.605 * s, 0.051, 0.054, 0.087)
        m.box("silver", CREW + 0.113, 1.579, 1.616 * s, 0.195, 0.036, 0.043, 0.053)
        m.box("gasket", CREW, 3.274, 1.611 * s, 0.792, 0.042, 0.076)
        for d in SIDES:
            m.box(
                "iron", CREW + 0.192 * d, 0.805, 1.505 * s, 0.038, 0.428, 0.067, -0.08
            )
        for h in (0.61, 0.81):
            m.box("steel", CREW, h, 1.505 * s, 0.411, 0.041, 0.117)
        sign(m, "set", 3.013, 2.326, 1.582 * s, 0.304, 0.189)


def desk_wings(m):
    # Angle the side consoles toward the seat. Keep IR's moving levers clear.
    m.group = "CAB_INTERIOR_1"
    for s in SIDES:
        m.box("slate", 3.674, 1.869, 1.237 * s, 0.542, 0.083, 0.422)
        m.box("rimlight", 3.46, 2.076, 1.216 * s, 0.16, 0.382, 0.443)

        def screen(col, a, b, lo, hi, offset, s=s):
            m.face(
                col,
                *[
                    (3.54 + 0.635 * (z - 0.94) + offset, y, z * s)
                    for z, y in ((a, lo), (b, lo), (b, hi), (a, hi))
                ],
                reverse=s > 0,
            )

        screen("mask", 0.94, 1.45, 1.901, 2.269, 0)
        screen("screen", 0.985, 1.404, 1.958, 2.218, 0.009)
        for n, col in enumerate(("green", "yellow", "ruby", "aqua")):
            a = 1.003 + 0.095 * n
            screen(col, a, a + 0.067, 1.92, 1.945, 0.012)
            screen(
                "iron",
                1.02,
                1.36 - 0.039 * n,
                2.01 + n * 0.044,
                2.027 + n * 0.044,
                0.02,
            )
        for j, col in enumerate(("red", "nickel", "yellow")):
            m.cylinder(
                col, 3.829, 1.939, s * (1.09 + j * 0.104), 0.035, 0.065, True, 10
            )
