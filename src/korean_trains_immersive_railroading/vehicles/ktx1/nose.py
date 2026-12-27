"""Half sections from the coupler cover to the pantograph recess, in metres."""

from itertools import pairwise
from math import cos, pi, sin, sqrt

from korean_trains_immersive_railroading.geometry.mesh import SIDES

# Distance, crown, half width, drop, bottom, blue dart half width (fraction).
# The last section meets the flat windscreen sill and the cab side light.
HOOD = (
    (0, 1.042, 0.044, 0.004, 0.933, 0),
    (0.024, 1.103, 0.308, 0.04, 0.862, 0),
    (0.085, 1.227, 0.535, 0.124, 0.794, 0),
    (0.25, 1.424, 0.764, 0.255, 0.622, 0),
    (0.47, 1.58, 0.919, 0.363, 0.502, 0),
    (0.74, 1.746, 1.053, 0.456, 0.411, 0),
    (1, 1.88, 1.133, 0.484, 0.361, 0),
    (1.29, 2.024, 1.201, 0.51, 0.34, 0),
    (1.54, 2.14, 1.25, 0.517, 0.34, 0),
    (1.84, 2.27, 1.299, 0.495, 0.34, 0),
    (2, 2.337, 1.32, 0.47, 0.34, 0.19),
    (2.23, 2.426, 1.349, 0.437, 0.34, 0.31),
    (2.55, 2.534, 1.382, 0.373, 0.34, 0.55),
    (2.92, 2.637, 1.401, 0.322, 0.34, 0.805),
    (3.14, 2.694, 1.407, 0.272, 0.491, 0.915),
    (3.36, 2.75, 1.407, 0.225, 0.685, 1),
)


def deck(section, u):
    x, h, _w, drop, *_ = section
    # Flatten across the two panes as the bonnet meets the scuttle.
    roll = 1 - sqrt(max(0, 1 - u * u))
    blend = max(0, (x - 2.55) / 0.81)
    return h - drop * (roll * (1 - blend) + blend * max(0, (u - 0.76) / 0.24) ** 1.45)


def join(m, s, paint, p, q, r, t):
    m.face(paint, p, q, r, t, reverse=s < 0)


def bonnet(m, s):
    last = None
    for station in HOOD:
        x, h, w, drop, b, dart = station
        stripe = 0.941
        level = min(1.064, 1.023 + x * 0.38)
        edge = h - drop
        ring = [
            (b, 0),
            (b, 0.68),
            (b + (stripe - b) * 0.105, 0.832),
            (b + (stripe - b) * 0.31, 0.931),
            (b + (stripe - b) * 0.635, 0.984),
            (stripe, 1),
            (level, 1),
            (min(1.16, level + 0.4 * (edge - level)), 1),
            (edge, 1),
        ]
        ring = [(x, y, s * w * u) for y, u in ring]
        # Separate paint boundaries on the surface prevent a floating decal
        # across a changing cross-section.
        lower = "steel" if x <= 1.54 else "skirt"
        colors = ["keel", "keel", lower, lower, lower, "blue", "silver", "white"]
        for i in range(1, 13):
            u = 1 - (1 - dart) * (1 - cos(i * pi / 24))
            if i == 12:
                u = dart
            ring.append((x, deck(station, u), s * w * u))
            colors.append("pearl")
        for ratio in (0.956, 0.827, 0.76, 0.64, 0.51, 0.38, 0.25, 0.12, 0):
            u = dart * ratio
            ring.append((x, deck(station, u), s * w * u))
            colors.append("blue")
        if last is None:
            for a, c in pairwise(ring[1:]):
                m.face("silver", ring[0], a, c, reverse=s < 0)
        else:
            for j, paint in enumerate(colors):
                a, c, d, e = last[j], ring[j], ring[j + 1], last[j + 1]
                if a == e and c == d:
                    continue
                if a == e:
                    m.face(paint, a, c, d, reverse=s < 0)
                elif c == d:
                    m.face(paint, a, c, e, reverse=s < 0)
                else:
                    join(m, s, paint, a, c, d, e)
        last = ring
    for a, b in pairwise(ring[:6]):
        join(m, s, "skirt", a, (3.71, 0.941, a[2]), (3.71, 0.941, b[2]), b)


def fittings(m, s):
    # Project the grille, light bezels and hatch joints onto the same loft.
    def surface(x, u):
        for a, b in pairwise(HOOD):
            if x <= b[0]:
                t = (x - a[0]) / (b[0] - a[0])
                return deck(a, u) * (1 - t) + deck(b, u) * t, a[2] + t * (b[2] - a[2])
        raise ValueError(x)

    def top(x, z, lift):
        _, width = surface(x, 0)
        y, _ = surface(x, z / width)
        return x, y + lift, s * z

    def strip(color, points, lift):
        for (x, z, w), (xx, zz, ww) in pairwise(points):
            join(
                m,
                s,
                color,
                top(x, z + w, lift),
                top(xx, zz + ww, lift),
                top(xx, zz - ww, lift),
                top(x, z - w, lift),
            )

    # Split coupler hatch. Follow the shoulder down the flank, then tuck under
    # the waist stripe. The service hatch on the side is a separate pressing.
    strip("seam", [(row[0], 0.006, 0.006) for row in HOOD if row[0] <= 1.29], 0.009)

    def seam(x, y, z):
        return [(x + d * 0.011, y, s * z) for d in SIDES]

    line = []
    for x, u in (
        (1.29, 0),
        (1.29, 0.22),
        (1.29, 0.43),
        (1.32, 0.61),
        (1.37, 0.733),
        (1.45, 0.824),
        (1.54, 0.903),
        (1.61, 0.959),
        (1.666, 0.985),
        (1.70, 0.996),
        (1.73, 1),
    ):
        y, width = surface(x, u)
        line.append(seam(x, y + 0.013, u * (width + 0.014)))
    for x, y, z in (
        (1.76, 1.61, 1.301),
        (1.775, 1.48, 1.304),
        (1.749, 1.32, 1.300),
        (1.666, 1.16, 1.284),
        (1.54, 0.942, 1.263),
    ):
        line.append(seam(x, y, z))
    for (a, b), (c, d) in pairwise(line):
        join(m, s, "seam", a, c, d, b)
    for paint, x, y, w, h, z in (
        ("seam", 2.273, 1.379, 0.373, 0.268, 1.364),
        ("pearl", 2.273, 1.379, 0.342, 0.234, 1.368),
        ("steel", 2.158, 1.407, 0.063, 0.04, 1.372),
    ):
        join(
            m,
            s,
            paint,
            (x - w / 2, y - h / 2, (z - w * 0.049) * s),
            (x + w / 2, y - h / 2, (z + w * 0.049) * s),
            (x + w / 2, y + h / 2, (z + w * 0.049) * s),
            (x - w / 2, y + h / 2, (z - w * 0.049) * s),
        )
    strip("silver", [(1.39, 0.14, 0.14), (2.01, 0.131, 0.131)], 0.012)
    for j in range(6):
        z = 0.024 + j * 0.044
        strip(
            "ink",
            [(1.423, z, 0.012), (1.71, z * 0.97, 0.012), (1.958, z * 0.92, 0.01)],
            0.018,
        )
    eye = [
        (1.39, 0.319, 0.018),
        (1.47, 0.46, 0.144),
        (1.66, 0.636, 0.332),
        (1.88, 0.705, 0.372),
        (2.09, 0.753, 0.302),
        (2.22, 0.794, 0.225),
        (2.29, 0.83, 0.106),
        (2.30, 0.84, 0.01),
    ]
    for paint, k, lift in [
        ("steel", 1, 0.013),
        ("ink", 0.94, 0.024),
        ("lens", 0.804, 0.033),
    ]:
        strip(paint, [(x, z, r * k) for x, z, r in eye], lift)
    for i, (x, z, r, col) in enumerate(
        (
            (1.692, 0.498, 0.128, "lamp"),
            (1.854, 0.771, 0.095, "ruby"),
            (1.982, 0.949, 0.057, "ice"),
        )
    ):
        for paint, k, lift in [
            ("rubber", 1, 0.046),
            ("chrome", 0.812, 0.052),
            (col, 0.66, 0.059),
        ]:
            if i == 0 and paint == col:
                m.group = f"HEADLIGHT_{1 if s < 0 else 2}_0xFFF4DE"
            strip(
                paint,
                [
                    (
                        x + cos(j * pi / 12) * r * k,
                        z,
                        max(0.001, r * k * sin(j * pi / 12)),
                    )
                    for j in range(12, -1, -1)
                ],
                lift,
            )
            m.group = "SHELL_1"


def pane(m, s, a, b, c, d, paint="glass"):
    m.group = "SHELL_2_ALPHA" if paint == "glass" else "SHELL_1"
    join(m, s, paint, a, b, c, d)
    m.group = "SHELL_1"


def cab_glass(m, s):
    # A pair of raked windscreens with a metal centre mullion and rubber seals.
    def glass(t, z):
        return (3.36 + 1.27 * t, 2.75 + 0.767 * t, z * s)

    for z0, z1, material in [
        (0, 0.038, "mask"),
        (0.038, 0.065, "rubber"),
        (0.065, 1.002, "glass"),
        (1.002, 1.033, "rubber"),
        (1.033, 1.06932, "roof"),
    ]:
        for t, u in pairwise((0, 0.092, 0.5, 0.924, 1)):
            paint = material if t in (0.092, 0.5) else "mask"
            pane(m, s, glass(t, z1), glass(u, z1), glass(u, z0), glass(t, z0), paint)

    # Fold from the edge of the windshield to the narrow triangular side pane.
    def corner(t, u):
        return (
            3.36 + t * 1.27,
            (1 - t) * deck(HOOD[-1], u)
            + t * (3.517 - 0.194 * ((u - 0.76) / 0.24) ** 1.45),
            1.407 * u * s,
        )

    for t, end in pairwise((0, 0.12, 0.86, 1)):
        for a, b in pairwise((1, 0.956, 0.827, 0.76)):
            paint = "glass" if t == 0.12 and a == 0.956 else "mask"
            pane(
                m, s, corner(t, a), corner(end, a), corner(end, b), corner(t, b), paint
            )
    for z in (0.21, 0.83):
        m.cylinder("steel", 3.375, 2.79, s * z, 0.037, 0.08, True, 10)
    m.box("rubber", 3.451, 2.843, s * 0.541, 0.038, 0.04, 0.819)
    m.box("iron", 3.425, 2.833, s * 0.584, 0.029, 0.022, 0.502)

    # Small fixed rear quarterlight and the inner reveal.
    def side(x, y):
        return (x, y, s * 1.407)

    def outline(x):
        y = min(3.323, 2.525 + 0.798 * (x - 3.36) / 1.27)
        return [
            side(x, 2.525),
            side(x, min(y, 2.687)),
            side(x, max(min(y, 2.687), y - 0.092)),
            side(x, y),
        ]

    for a, b, paint in [
        (3.36, 3.81, "mask"),
        (3.81, 4.63, "glass"),
        (4.63, 5.016, "glass"),
        (5.016, 5.155, "mask"),
    ]:
        p, q = outline(a), outline(b)
        for j, c in enumerate(("mask", paint, "mask")):
            if p[j] == p[j + 1]:
                if q[j] != q[j + 1]:
                    m.face(c, p[j], q[j], q[j + 1], reverse=s < 0)
            else:
                pane(m, s, p[j], q[j], q[j + 1], p[j + 1], c)


def aft(m, s):
    # Centre height, shoulder and blue waist flow into the long intake belt.
    sections = [
        (3.36, 0.941, 2.525),
        (3.71, 0.941, 2.525),
        (5.155, 0.941, 2.525),
        (5.37, 0.941, 2.656),
        (5.63, 0.941, 2.931),
        (5.89, 0.941, 3.044),
        (6.16, 0.941, 3.069),
        (22.42, 0.941, 3.069),
    ]
    for (x, b, h), (u, v, k) in pairwise(sections):
        for y, y2, t, t2, paint in [
            (b, v, 1.064, 1.064, "blue"),
            (1.064, 1.064, 1.16, 1.16, "silver"),
            (1.16, 1.16, h, k, "white"),
            (h, k, h + 0.109, k + 0.109, "blue"),
            (h + 0.109, k + 0.109, 3.323, 3.323, "roof"),
        ]:
            if x < 5.155 and y >= h:
                continue
            join(
                m,
                s,
                paint,
                (x, y, s * 1.407),
                (u, y2, s * 1.407),
                (u, t2, s * 1.407),
                (x, t, s * 1.407),
            )
    m.face(
        "skirt",
        (3.71, 0.941, 0),
        (22.42, 0.941, 0),
        (22.42, 0.941, s * 1.407),
        (3.71, 0.941, s * 1.407),
        reverse=s < 0,
    )

    def roof(x, h):
        if x == 4.63:
            return [
                (x, h - 0.194 * ((u - 0.76) / 0.24) ** 1.45, 1.407 * u * s)
                for u in (1, 0.956, 0.827, 0.76)
            ] + [(x, h, 0)]
        return [
            (x, 3.323, s * 1.407),
            (x, 3.323 + 0.52 * (h - 3.323), s * 1.298),
            (x, 3.323 + 0.853 * (h - 3.323), s * 1.148),
            (x, h, s * 1.06932),
            (x, h, 0),
        ]

    for (x, h), (xx, k) in pairwise(
        (
            (4.63, 3.517),
            (5, 3.662),
            (5.34, 3.778),
            (6, 3.914),
            (6.58, 3.978),
            (7.09, 4),
            (15.02, 4),
            (15.021, 3.532),
            (21.57, 3.532),
            (21.571, 4),
            (22.42, 4),
        )
    ):
        p, q = roof(x, h), roof(xx, k)
        for j in range(4):
            pane(
                m,
                s,
                p[j],
                q[j],
                q[j + 1],
                p[j + 1],
                "shadow" if h == k == 3.532 else "roof",
            )
        if xx == 22.42:
            for a, b in pairwise([(xx, 0.941, s * 1.407), *q]):
                m.face("shade", (xx, 0.941, 0), a, b, reverse=s > 0)
    m.box("edge", 18.29, 3.562, 0.54 * s, 6.52, 0.06, 1.08)


def access(m, s):
    def plate(x, y, w, h, r, z, material, slope=0):
        for a, b in pairwise(
            (
                (-h / 2, w / 2 - r),
                (r - h / 2, w / 2),
                (h / 2 - r, w / 2),
                (h / 2, w / 2 - r),
            )
        ):
            join(
                m,
                s,
                material,
                (x - a[1], y + a[0] - slope * a[1], s * z),
                (x + a[1], y + a[0] + slope * a[1], s * z),
                (x + b[1], y + b[0] + slope * b[1], s * z),
                (x - b[1], y + b[0] - slope * b[1], s * z),
            )

    for x, y, w, h, r, slope in [
        (3.348, 1.764, 0.926, 0.923, 0.127, 0.216),
        (6.303, 2.056, 0.824, 1.865, 0.226, 0),
    ]:
        plate(x, y, w, h, r, 1.409, "seam", slope)
        plate(x, y, w - 0.049, h - 0.049, r - 0.014, 1.412, "pearl", slope)
    for x in (5.854, 6.754):
        m.box("steel", x, 1.836, s * 1.444, 0.038, 1.03, 0.04)
        for y in (1.338, 2.333):
            m.box("ink", x, y, s * 1.43, 0.069, 0.056, 0.066)
    m.box("iron", 6.031, 1.532, s * 1.431, 0.073, 0.124, 0.05)
    for y in (0.67, 0.838, 1.116):
        m.box("steel", 6.303, y, s * 1.33, 0.584, 0.033, 0.194)
    for x in (6.04, 6.566):
        m.box("iron", x, 0.811, s * 1.252, 0.049, 0.334, 0.062)


def fairing(m):
    m.group = "SHELL_1"
    for s in SIDES:
        bonnet(m, s)
        fittings(m, s)
        cab_glass(m, s)
        aft(m, s)
        access(m, s)
