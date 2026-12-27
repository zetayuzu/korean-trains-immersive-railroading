"""Continuous half sections from the central hatch split to the first window."""

from itertools import pairwise
from math import sqrt

from korean_trains_immersive_railroading.geometry.mesh import SIDES
from korean_trains_immersive_railroading.parts.itx import glass

# x, crown, half breadth at sill, drop from crown to shoulder, underside
STATIONS = (
    (0, 1.19, 0.13, 0.02, 0.52),
    (0.024, 1.243, 0.365, 0.068, 0.48),
    (0.065, 1.29, 0.55, 0.117, 0.462),
    (0.12, 1.34, 0.72, 0.16, 0.44),
    (0.34, 1.49, 0.99, 0.26, 0.38),
    (0.72, 1.66, 1.176, 0.34, 0.32),
    (1.25, 1.86, 1.285, 0.405, 0.30),
    (1.86, 2.23, 1.376, 0.435, 0.30),
    (2.32, 2.53, 1.427, 0.425, 0.30),
    (3.62, 3.46, 1.517, 0.48, 0.33),
    (4.22, 3.765, 1.552, 0.50, 0.34),
    (4.92, 3.89, 1.575, 0.487, 0.33),
    (5.8, 3.94, 1.575, 0.47, 0.31),
    (8, 3.94, 1.575, 0.47, 0.31),
)
N = 32


def section(x):
    if x >= JOIN:
        return STATIONS[-1][1:]
    for a, b in pairwise(STATIONS):
        if x <= b[0]:
            t = (x - a[0]) / (b[0] - a[0])
            return tuple(left + t * (right - left) for left, right in zip(a[1:], b[1:]))
    raise ValueError(x)


BELT = 60 / N
STRIPE = 97 / N
TRIM = 2 / N
JOIN = STATIONS[-1][0]
EAVES = STATIONS[-1][1] - STATIONS[-1][3]


def ease(t):
    u = min(1, max(0, t))
    return u * u * (3 - 2 * u)


def belt(x):
    top = STRIPE - (STRIPE - 2) * (max(0, (5.28 - x) / 3.06) ** 1.68)
    bottom = (
        2 + 0.535 * ease((x - 2.22) / 3.38) - (2.535 - BELT) * ease((x - 6.31) / 1.48)
    )
    return bottom, top


# The half-width of the windshield and the outer edge of its black surround.
# Insert intermediate sections at the radiused corners of the glazing.
WINDSCREEN = {
    2.14: 0.72,
    2.17: 0.82,
    2.22: 0.883,
    2.30: 0.92,
    2.4: 0.937,
    2.7: 0.952,
    3.1: 0.972,
    3.46: 0.977,
    3.62: 0.965,
    3.71: 0.929,
    3.79: 0.865,
    3.84: 0.765,
    3.86: 0.66,
}
# Cab side light. Leave an opaque mullion between the two panes.
SIDE_LIGHT = {
    3.83: (2.407, 2.488),
    3.90: (2.379, 2.57),
    4.04: (2.39, 2.659),
    4.22: (2.425, 2.75),
    4.55: (2.517, 2.85),
    4.70: (2.562, 2.890),
    4.75: (2.576, 2.90),
    5.14: (2.623, 2.934),
    5.24: (2.651, 2.908),
    5.28: (2.688, 2.861),
}


def crown(x, z):
    y, w, drop, _ = section(x)
    return y - drop * (1 - sqrt(max(0, 1 - (z / w) ** 4)))


def hood(x):
    """Matching transverse edges through the hatch, windscreen and roof."""
    _, w, _, _ = section(x)
    half = WINDSCREEN.get(x, min(0.83, w * 0.59))
    lip = min(half + 0.061, w * 0.75)
    mask = min(w * 0.85, 1.065 + 0.068 * ease((x - 1.25) / 1.9))
    if x >= 3.86:
        mask -= 0.19 * ease((x - 3.86) / 0.96)
    return [
        min(0.011, w * 0.1),
        half * 0.43,
        half * 0.77,
        half,
        lip,
        mask,
        *(mask + (w - mask) * t for t in (0.31, 0.56, 0.76, 0.9, 0.975, 1)),
    ]


def canopy(m, s, a, b):
    glazed = a >= min(WINDSCREEN) and b <= max(WINDSCREEN)

    def row(x):
        return [(x, crown(x, z), z * s) for z in (0, *hood(x))]

    A, B = row(a), row(b)
    for i in range(len(A) - 1):
        pts = A[i], A[i + 1], B[i + 1], B[i]
        if glazed and i < 4:
            glass(m, "wind", pts)
            continue
        paint = "azure" if i >= 9 else "sky"
        if 1.23 <= a < 4.77 and i < 6:
            paint = "visor"
            if (glazed and i == 4) or (a in (2.06, 3.86) and i < 5):
                paint = "rubber"
        elif a < 0.77:
            paint = "ink" if i == 0 or a == 0.74 else "steelblue"
        m.face(paint, *pts, reverse=s < 0)
        # Follow the same rows inside the cab so that neither A-pillar
        # projects across the windscreen or ends in mid-air.
        if 1.92 <= a < 6.31:
            m.face(
                "slate" if i >= 5 else "ink",
                *((x, y - 0.026, z) for x, y, z in pts),
                reverse=s > 0,
            )
            if i == 4 and glazed:
                (x, y, z), (u, h, v) = pts[0], pts[-1]
                m.face(
                    "rubber",
                    (x, y, z),
                    (u, h, v),
                    (u, h - 0.026, v),
                    (x, y - 0.026, z),
                    reverse=s < 0,
                )


def roof(m, a, b):
    for s in SIDES:
        # Intermediate cars start at 0.45 m. Both ends use the constant
        # saloon section, independent of the distance from the coupler.
        for i, (u, v) in enumerate(pairwise([0, *hood(JOIN)])):
            y, h = crown(JOIN, u), crown(JOIN, v)
            m.face(
                "azure" if i >= 9 else "sky",
                (a, y, s * u),
                (a, h, s * v),
                (b, h, s * v),
                (b, y, s * u),
                reverse=s < 0,
            )
            for x in (b,) if a == JOIN else (a, b):
                m.face(
                    "steel",
                    (x, EAVES, 0),
                    (x, y, s * u),
                    (x, h, s * v),
                    reverse=(x == a) == (s > 0),
                )


def side_section(x):
    y, w, drop, base = section(x)
    sill = min(1.125, y - drop - 0.006)
    edge = y - drop
    # The hatch is tucked under the nose. Above the bogie the lower edge
    # meets the cutout in the separate body-mounted skirt.
    base = max(base, base + (sill - base) * ease((x - 2.48) / 1.72))
    if x < 2.22:
        low = high = gold = edge
    else:
        low, high = belt(x)
        gold = min(edge, high + TRIM * min(1, (x - 2.22) / 0.38))
    u, v = SIDE_LIGHT.get(x, (low + 0.42 * (high - low), low + 0.73 * (high - low)))
    rim = min(0.038, (u - low) * 0.7, (high - v) * 0.7)
    return [
        (base, w * 0.78),
        (base + 0.12 * (sill - base), w * 0.92),
        (base + 0.31 * (sill - base), w * 0.98),
        (base + 0.55 * (sill - base), w),
        (sill, w),
        (low, w),
        (u - rim, w),
        (u, w),
        (v, w),
        (v + rim, w),
        (high, w),
        (gold, w),
        (edge, w),
    ]


def flank(m, s, a, b):
    A, B = side_section(a), side_section(b)
    m.face(
        "keel",
        (a, A[0][0], 0),
        (b, B[0][0], 0),
        (b, B[0][0], s * B[0][1]),
        (a, A[0][0], s * A[0][1]),
        reverse=s < 0,
    )
    for i, paint in enumerate(
        (
            "keel",
            "sill",
            "cobalt",
            "alloy",
            "steelblue",
            "visor",
            "visor",
            "visor",
            "visor",
            "visor",
            "champagne",
            "azure",
        )
    ):
        if a < 2.22 and i == 4:
            paint = "azure"
        if a == 0.74 and i < 5:
            paint = "ink"
        if i in (6, 8) and 3.83 <= a < 5.28:
            paint = "rubber"
        if i == 7 and a in (3.79, 4.70, 5.28):
            paint = "rubber"
        pts = [
            (x, y, s * z)
            for x, (y, z) in ((a, A[i]), (b, B[i]), (b, B[i + 1]), (a, A[i + 1]))
        ]
        if pts[0] == pts[3]:
            pts.pop()
        if pts[1] == pts[2]:
            pts.pop(2)
        if len(pts) < 3:
            continue
        if i == 7 and 3.83 <= a < 5.28 and a != 4.70:
            glass(m, "quarter", pts)
        else:
            m.face(paint, *pts, reverse=s < 0)


def seam(m, s, path, width=0.012):
    # Follow the actual side taper, including the sloping access panel.
    for (x, y), (xx, yy) in pairwise(path):
        dx, dy = (0, width) if abs(xx - x) > abs(yy - y) else (width, 0)
        m.face(
            "seam",
            *(
                (u, v, s * (section(u)[1] + 0.008))
                for u, v in (
                    (x - dx, y - dy),
                    (xx - dx, yy - dy),
                    (xx + dx, yy + dy),
                    (x + dx, y + dy),
                )
            ),
            reverse=s < 0,
        )


def details(m, s):
    seam(
        m,
        s,
        [
            (3.795, 1.125),
            (3.795, 1.245),
            (4.22, 1.595),
            (4.92, 2.17),
            (6.03, 3.08),
            (6.10, 3.47),
        ],
    )
    seam(m, s, [(2.22, 2), (2.32, 1.93), (3.38, 1.125)])
    for x, y, w, h in [(2.08, 1.45, 0.316, 0.176), (2.62, 0.914, 0.339, 0.162)]:
        seam(
            m,
            s,
            [
                (x - w, y - h),
                (x + w, y - h),
                (x + w + 0.03, y + h - 0.04),
                (x + w, y + h),
                (x - w + 0.05, y + h),
                (x - w, y + h - 0.05),
                (x - w, y - h),
            ],
        )
    # The number sits on the taper. Each stroke faces the platform.
    for j, row in enumerate(
        ("###..#..###", "#...##....#", "###..#...#.", "..#..#...#.", "###.###..#.")
    ):
        for k, bit in enumerate(row):
            if bit == "#":
                x = 4.42 + s * (k - 5) * 0.031
                m.face(
                    "ink",
                    *(
                        (u, 2.205 - 0.039 * (j + v), s * (section(u)[1] + 0.006))
                        for u, v in (
                            (x - 0.0155, 1),
                            (x + 0.0155, 1),
                            (x + 0.0155, 0),
                            (x - 0.0155, 0),
                        )
                    ),
                    reverse=s < 0,
                )


def fittings(m, s):
    def strip(paint, a, b, z0, z1, w, offset):
        pts = [
            (x, crown(x, z) + offset, s * z)
            for x, z in ((a, z0 - w), (a, z0 + w), (b, z1 + w), (b, z1 - w))
        ]
        m.face(paint, *pts, reverse=s < 0)

    # Split light wells, two bars per side, and a high central lamp.
    # A blue-grey panel between the lamp wells narrows below the glass.
    for a, b in pairwise([1.25, 1.35, 1.86, 1.92, 2.06]):
        strip("slate", a, b, 0.21, 0.21, 0.21, 0.012)
    strip("rubber", 1.35, 1.92, 0.687, 0.754, 0.192, 0.017)
    strip("frame", 1.38, 1.89, 0.687, 0.754, 0.161, 0.029)
    m.group = f"HEADLIGHT_{1 if s < 0 else 2}_0xFFF4DE"
    for dz in (-0.055, 0.055):
        for i in range(6):
            strip(
                "lamp",
                1.423 + i * 0.066,
                1.475 + i * 0.066,
                0.669 + dz + i * 0.009,
                0.677 + dz + i * 0.009,
                0.028,
                0.051,
            )
    m.group = "SHELL_1"
    strip("rubber", 4.03, 4.39, 0.177, 0.151, 0.15, 0.016)
    strip("ice", 4.095, 4.33, 0.177, 0.159, 0.11, 0.031)
    # Two parked wipers form a shallow V. Follow the crown rather than
    # intersecting the glass with a single straight box.
    for a, b in pairwise([2.20, 2.30, 2.40, 2.7, 2.96]):
        strip(
            "ink", a, b, 0.85 - (a - 2.20) * 0.39, 0.85 - (b - 2.20) * 0.39, 0.022, 0.04
        )
    for i in range(9):
        z = 0.054 + i * 0.092
        strip(
            "rubber",
            2.21 + 0.23 * z * z,
            2.249 + 0.23 * z * z,
            z + 0.046,
            z + 0.046,
            0.047,
            0.042,
        )
    m.box("steel", 2.16, 2.438, s * 0.863, 0.102, 0.059, 0.079)


def nose(m):
    m.group = "SHELL_1"
    xs = sorted(
        {x for x, *_ in STATIONS}
        | set(WINDSCREEN)
        | set(SIDE_LIGHT)
        | {
            0.74,
            0.77,
            1.23,
            1.35,
            1.92,
            2.06,
            2.48,
            3.46,
            4.03,
            4.39,
            4.77,
            5.44,
            5.6,
            6.31,
            6.46,
            6.61,
            6.8,
            7.05,
            7.3,
            7.5,
            7.66,
            7.79,
        }
    )
    for s in SIDES:
        for a, b in pairwise(xs):
            canopy(m, s, a, b)
            flank(m, s, a, b)
        profile = [
            (section(0)[-1], 0),
            *side_section(0),
            *((crown(0, z), z) for z in reversed([0, *hood(0)])),
        ]
        for (y, z), (h, w) in pairwise(profile):
            m.face(
                "steelblue",
                (0.012, 0.855, 0),
                (0, y, z * s),
                (0, h, w * s),
                reverse=s < 0,
            )
        details(m, s)
        fittings(m, s)
    m.box("ink", 0.004, 0.855, 0, 0.008, 0.67, 0.022)
    m.box("ink", 0.011, 0.607, 0, 0.02, 0.158, 0.19)
    m.box("steel", 0.006, 0.654, 0, 0.012, 0.041, 0.074)
