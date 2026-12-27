from itertools import pairwise
from math import cos, pi, sin

from korean_trains_immersive_railroading.geometry.mesh import SIDES
from korean_trains_immersive_railroading.parts.coach import sign
from korean_trains_immersive_railroading.parts.high_speed import truck
from korean_trains_immersive_railroading.parts.seats import chair


def frame(m, car):
    h = car.half
    truck(m, -car.front, "FRONT", car.motor)
    if car.bridge:
        truck(m, h, "REAR", False)
    m.group = "FRAME_1"
    m.box("iron", 0, 1.067, 0, 2 * h - 0.78, 0.117, 2.531)
    m.box("dark", 0, 0.94, 0, 2 * h - 0.86, 0.148, 1.12)
    if car.motor:
        m.box("steel", -h + 0.30, 0.89, 0, 0.60, 0.22, 0.26)
        for s in SIDES:
            m.box("dark", -h + 0.226, 0.905, s * 0.808, 0.32, 0.232, 0.36)
    a, b = -car.front + 2.1, h - 2.1
    for i in range(8):
        step = (b - a) / 8
        x = a + step * (i + 0.5)
        m.box("dark", x, 0.671, 0, step, 0.624, 2.45)
        for s in SIDES:
            m.box("iron", x, 0.65, s * 1.294, step - 0.024, 0.62, 0.17)
            m.box("dark", x, 0.338, s * 1.258, step - 0.051, 0.067, 0.145)
            if i in (1, 4, 6):
                for j in range(5):
                    m.box(
                        "dark",
                        x,
                        0.484 + 0.071 * j,
                        s * 1.385,
                        step - 0.25,
                        0.032,
                        0.024,
                    )
            else:
                for d in SIDES:
                    m.box(
                        "steel",
                        x + d * (step / 2 - 0.11),
                        0.83,
                        s * 1.387,
                        0.072,
                        0.072,
                        0.026,
                    )
    m.group = "SHELL_1"
    for s in SIDES:
        # The air spring cutout is deepest immediately under the gangway.
        for d in SIDES:
            if d < 0 and car.motor:
                continue
            u = d * (h - 0.99)
            for z in (1.355, 1.451):
                m.face(
                    "pearl",
                    (u, 0.876, s * z),
                    (u + d * 0.145, 0.981, s * z),
                    (u + d * 0.30, 1.041, s * z),
                    (u, 1.041, s * z),
                    reverse=(d * s < 0) != (z < 1.4),
                )
            for (a, y), (b, t) in pairwise(((0, 0.876), (0.145, 0.981), (0.30, 1.041))):
                m.face(
                    "steel",
                    (u + a * d, y, 1.355 * s),
                    (u + b * d, t, 1.355 * s),
                    (u + b * d, t, 1.451 * s),
                    (u + a * d, y, 1.451 * s),
                    reverse=d * s < 0,
                )
        for lo, hi in ((-car.front + 0.99, h - 0.99), (-h + 0.24, -car.front - 0.99)):
            if lo >= hi:
                continue
            m.box("navy", (lo + hi) / 2, 1.002, s * 1.408, hi - lo, 0.092, 0.095)
            m.box("iron", (lo + hi) / 2, 0.917, s * 1.395, hi - lo, 0.079, 0.08)


def corners(m, x, y, s, width, height, z, r, paint):
    """Fill the corners outside a quarter-round at the edge of the glazing."""
    for d in SIDES:
        for k in SIDES:
            a = x + d * width / 2
            b = y + k * height / 2

            arc = [
                (
                    a + d * r * (cos(i * pi / 8) - 1),
                    b + k * r * (sin(i * pi / 8) - 1),
                    s * z,
                )
                for i in range(5)
            ]
            for u, v in pairwise(arc):
                m.face(paint, (a, b, s * z), u, v, reverse=d * k * s > 0)


def window(m, x, s, width):
    """The blue reveal and rubber seal surround a transparent pane."""
    z = s * 1.389
    m.group = "SHELL_1"
    for d in SIDES:
        m.box("navy", x + d * (width / 2 - 0.043), 2.15, z, 0.086, 0.72, 0.126)
        m.box("ink", x + d * (width / 2 - 0.106), 2.15, z, 0.048, 0.64, 0.118)
        m.box("navy", x, 2.15 + d * 0.339, z, width - 0.172, 0.042, 0.126)
        m.box("ink", x, 2.15 + d * 0.302, z, width - 0.209, 0.042, 0.118)
        m.box("warm", x, 2.15 + d * 0.356, s * 1.306, width, 0.048, 0.068)
    corners(m, x, 2.15, s, width - 0.172, 0.636, 1.45, 0.116, "navy")
    corners(m, x, 2.15, s, width - 0.26, 0.562, 1.445, 0.085, "ink")
    corners(m, x, 2.15, -s, width - 0.26, 0.562, -1.335, 0.085, "ink")
    m.group = "SHELL_2_ALPHA"
    a, b = x - width / 2 + 0.113, x + width / 2 - 0.113
    for flip in (True, False):
        m.face(
            "glass",
            (a, 1.855, z),
            (b, 1.855, z),
            (b, 2.445, z),
            (a, 2.445, z),
            reverse=flip,
        )
    m.group = "SHELL_1"


def entrance(m, x, s, c):
    """The door slides towards the saloon. Its coloured leading lip meets a fixed jamb."""
    paint = "rose" if c.first else "aqua"

    # Local -X always points towards the outer power car, on both sides.
    def plate(color, dx, y, w, h, z, depth):
        m.box(color, x + dx, y, s * z, w, h, depth)

    plate("rubber", 0, 2.025, 1.16, 2.15, 1.403, 0.118)
    # Recessed door glass and a continuous blue belt across the leaf.
    for color, y, h in (
        ("white", 2.7225, 0.425),
        ("navy", 2.15, 0.72),
        ("pearl", 1.665, 0.25),
        ("mist", 1.303, 0.474),
    ):
        plate(color, 0.079, y, 0.93, h, 1.46, 0.027)
    plate(paint, -0.462, 1.999, 0.152, 1.872, 1.463, 0.032)
    plate("navy", 0, 1.016, 1.09, 0.088, 1.459, 0.036)
    plate("steel", 0, 2.989, 1.21, 0.048, 1.445, 0.063)
    plate("ink", -0.064, 2.15, 0.473, 0.642, 1.48, 0.021)
    plate("screen", -0.064, 2.15, 0.408, 0.565, 1.493, 0.012)
    corners(m, x - 0.064, 2.15, s, 0.473, 0.642, 1.501, 0.093, "navy")
    corners(m, x - 0.064, 2.15, s, 0.408, 0.565, 1.500, 0.072, "ink")
    plate("ice", -0.064, 2.39, 0.309, 0.022, 1.504, 0.011)
    plate("silver", 0.40, 1.678, 0.14, 0.197, 1.488, 0.032)
    plate("dark", 0.40, 1.684, 0.047, 0.112, 1.51, 0.024)
    plate("steel", 0.40, 1.492, 0.047, 0.044, 1.482, 0.022)
    plate("iron", 0, 0.945, 1.082, 0.062, 1.431, 0.098)

    # The number and class stay on the body. The small red destination display
    # sits beyond the stripe, or over the last grille on the powered trailer.
    plate(paint, -0.816, 2.012, 0.46, 2.016, 1.453, 0.026)
    plate(paint, -0.696, 3.043, 0.7, 0.051, 1.39, 0.046)
    plate("blue", -0.817, 1.004, 0.461, 0.093, 1.459, 0.031)
    sign(m, "badge", x - 0.816, 1.794, s * 1.472, 0.218, 0.181)
    sign(m, "class", x - 0.816, 2.324, s * 1.472, 0.291, 0.136)
    for y, w in ((2.112, 0.214), (2.067, 0.155)):
        plate("pearl", -0.816, y, w, 0.018, 1.47, 0.008)
    y = 2.515 if c.motor else 2.409
    plate("ink", -1.298, y, 0.463, 0.152, 1.486, 0.044)
    sign(m, "panel", x - 1.298, y, s * 1.513, 0.413, 0.121)


def body(m, c):
    left = -c.half + (0.214 if c.motor else 0.362)
    right = c.half - 0.362
    center = (left + right) / 2
    length = right - left
    door = c.door
    m.group = "SHELL_1"
    m.box("rug", center, 1.129, 0, length, 0.062, 2.81)
    m.box("aisle", center, 1.164, 0.245 if c.first else 0, length, 0.012, 0.57)
    for s in SIDES:
        # A continuous roof edge joins the straight door lintel and the inset ridge.
        profile = (
            (2.51, 1.452, "white"),
            (2.834, 1.437, "pearl"),
            (3.002, 1.391, "blue"),
            (3.114, 1.35, "steel"),
            (3.16, 1.323, "seam"),
            (3.277, 1.236, "mist"),
            (3.38, 1.109, "silver"),
            (3.44, 0.898, "mist"),
            (3.44, 0, "mist"),
        )
        for (y, z, paint), (v, w, _) in pairwise(profile):
            points = (
                (left, y, s * z),
                (right, y, s * z),
                (right, v, s * w),
                (left, v, s * w),
            )
            m.face(paint, *points, reverse=s < 0)
            m.face(
                "ivory",
                *((a, b - 0.025, c * 0.985) for a, b, c in points),
                reverse=s > 0,
            )
            for d, x in ((1, right), (-1, left)):
                m.face(
                    "steel",
                    (x, 2.51, 0),
                    (x, y, z * s),
                    (x, v, w * s),
                    reverse=s * d > 0,
                )
        for start, end in ((left, door - 0.58), (door + 0.58, right)):
            for y, h, color in ((1.286, 0.508, "mist"), (1.665, 0.25, "pearl")):
                m.box(color, (start + end) / 2, y, s * 1.389, end - start, h, 0.126)
        pos = left
        for x, w in [(door, 1.16), *c.windows]:
            gap = x - w / 2 - pos
            assert gap > 0
            m.box("navy", pos + gap / 2, 2.15, s * 1.389, gap, 0.72, 0.126)
            if x != door:
                window(m, x, s, w)
            pos = x + w / 2
        m.box("navy", (pos + right) / 2, 2.15, s * 1.389, right - pos, 0.72, 0.126)
        entrance(m, door, s, c)
        if c.motor:
            for i in range(3):
                x = left + 1.186 + i * 1.531
                top = 2.342 if i == 2 else 2.69
                m.box("seam", x, 1.96, s * 1.455, 1.255, 1.497, 0.015)
                for j in range(15):
                    m.box(
                        "steel",
                        x - 0.56 + 0.08 * j,
                        (top + 1.25) / 2,
                        s * 1.469,
                        0.047,
                        top - 1.25,
                        0.023,
                    )
                m.box("silver", x, top, s * 1.479, 1.25, 0.032, 0.03)
        # Second set of fixed coach markings at the far end.
        marker = right - (0.53 if c.end_window else 1.136)
        sign(m, "badge", marker, 1.794, s * 1.459, 0.218, 0.181)
        if c.first:
            sign(m, "class", marker, 2.324, s * 1.459, 0.291, 0.136)
        m.box("steel", marker, 1.32, s * 1.457, 0.206, 0.214, 0.017)
        m.box("mist", marker, 1.32, s * 1.471, 0.171, 0.177, 0.016)
        for i in range(4):
            m.box(
                "steel", right - 0.851 + 0.107 * i, 1.194, s * 1.457, 0.06, 0.039, 0.011
            )
    m.box("mist", center, 3.462, 0, length, 0.044, 1.796)
    for i in range(13):
        m.box("seam", center, 3.475, (i - 6) * 0.128, length, 0.018, 0.036)
    for d in SIDES:
        x = left if d < 0 else right
        m.box("steel", x - d * 0.043, 2.19, 0, 0.086, 2.215, 2.68)
        # Narrow bellows overlap at the coupler; the white sidewalls end short
        # to allow yaw without two full-width square ends cutting each other.
        depth = c.half - abs(x)
        m.box("rubber", x + d * depth * 0.5, 2.198, 0, depth + 0.043, 2.18, 2.151)
        for i in range(4):
            m.box(
                "dark" if i % 2 else "iron",
                x + d * (i + 0.5) * depth / 4,
                2.191,
                0,
                depth * 0.155,
                2.222,
                2.43 - 0.038 * i,
            )
    if c.motor:
        equipment_roof(m, left + 0.055)
    return door, right


def equipment_roof(m, x0):
    """Raised fairing above the three intakes on cars 1 and 18."""

    def section(x, scale, s):
        return [
            (x0 + x, 3.451 + scale * h, s * z)
            for h, z in (
                (0, 1.092),
                (0.357, 1.092),
                (0.482, 1.025),
                (0.56, 0.89),
                (0.582, 0.768),
                (0.582, 0),
            )
        ]

    for s in SIDES:
        for (x, h), (u, k) in pairwise(
            ((0, 1), (6.85, 1), (7.27, 0.92), (9.56, 0.14), (10, 0.04))
        ):
            p, q = section(x, h, s), section(u, k, s)
            for j in range(5):
                m.face(
                    "mist" if j < 2 else "silver",
                    p[j],
                    q[j],
                    q[j + 1],
                    p[j + 1],
                    reverse=s < 0,
                )
        for x, h in ((0, 1), (10, 0.04)):
            for a, b in pairwise(section(x, h, s)):
                m.face("mist", (x + x0, 3.43, 0), a, b, reverse=(x == 0) == (s < 0))
        for j in range(3):
            x = x0 + 1.564 + 0.842 * j
            m.box("iron", x, 3.708, s * 1.096, 0.711, 0.385, 0.072)
            for k in range(5):
                m.box("steel", x, 3.558 + k * 0.074, s * 1.133, 0.682, 0.024, 0.032)
    for j in (1, 3.43, 5.13, 6.83):
        m.box("seam", x0 + j, 4.039, 0, 0.032, 0.024, 1.54)


def cabin(m, c, door, end):
    m.group = "INTERIOR_1"
    first = c.first
    n = (c.seats + 2) // 3 if first else (c.seats + 3) // 4
    left = door + 0.845
    right = end - (0.71 if c.end_window else 1.49)
    # In standard coaches the two seat blocks face a pair of family tables.
    fixed = not first and c.number != 5
    gap = 0.475 if fixed else 0
    split = 8
    dx = (right - left - gap) / n
    if fixed:
        for side in SIDES:
            x = left + split * dx + gap / 2
            m.box("warm", x, 1.815, side * 0.843, 0.383, 0.054, 0.81)
            m.box("trim", x, 1.78, side * 0.843, 0.375, 0.02, 0.785)
            m.box("steel", x, 1.471, side * 1.17, 0.095, 0.645, 0.09)
            for d in SIDES:
                m.cylinder(
                    "seam", x, 1.846, side * (0.843 + d * 0.221), 0.056, 0.009, True, 10
                )

    # The two power-chair spaces in car 2 are counted in capacity. The next
    # row has conventional seats with a marked wheelchair area alongside.
    for i in range(n):
        x = left + dx * (i + 0.5) + (gap if i >= split else 0)
        facing = -1 if fixed and i < split else 1
        if c.number == 2 and i == 0:
            for s in SIDES:
                m.box("gold", x, 1.172, s * 1.148, dx - 0.07, 0.011, 0.031)
                m.box("steel", x, 1.803, s * 1.208, dx - 0.07, 0.067, 0.075)
                for d in SIDES:
                    m.box(
                        "gold",
                        x + d * (dx / 2 - 0.052),
                        1.173,
                        s * 0.812,
                        0.034,
                        0.013,
                        0.674,
                    )
                m.box("gold", x, 1.172, s * 0.476, dx - 0.07, 0.011, 0.031)
            continue
        if first:
            places = (-1.031, 0.956) if i == n - 1 else (-1.031, -0.458, 0.956)
        elif c.number == 5 and i == 0:
            places = (-1.046, -0.538, 1.046)
        else:
            places = (-1.046, -0.538, 0.538, 1.046)
        for z in places:
            m.box("steel", x, 1.319, z, 0.19, 0.321, 0.102)
            chair(m.translated((x, 0, z)), facing, first)
    mid = (left + right) / 2
    length = right - left
    m.box("ivory", mid, 3.126, 0, length, 0.08, 1.639)
    for s in SIDES:
        m.box("warm", mid, 1.429, s * 1.309, length, 0.536, 0.056)
        m.box("ivory", mid, 2.84, s * 1.287, length, 0.525, 0.089)
        m.box("trim", mid, 1.685, s * 1.262, length, 0.056, 0.126)
        m.box("warm", mid, 2.736, s * 0.99, length, 0.056, 0.514)
        m.box("silver", mid, 2.769, s * 0.728, length, 0.118, 0.054)
        m.box("light", mid, 2.705, s * 1.094, length, 0.028, 0.148)
        m.box("light", mid, 3.051, s * 0.578, length, 0.051, 0.163)
        for i in range(6):
            x = left + 0.35 + i * (length - 0.7) / 5
            m.box("seam", x, 2.91, s * 0.898, 0.047, 0.36, 0.334)
            for j in range(4):
                m.box("steel", x + 0.056 * j, 2.724, s * 0.803, 0.022, 0.059, 0.024)
    for x, d in ((left, 1), (right, -1)):
        m.box("warm", x, 2.168, 0, 0.084, 2.108, 2.63)
        m.box("steel", x + d * 0.051, 2.033, 0, 0.042, 1.77, 0.93)
        m.box("ivory", x + d * 0.076, 2.041, 0, 0.031, 1.73, 0.846)
        m.box("screen", x + d * 0.1, 2.182, 0, 0.039, 0.77, 0.676)
        m.box("ink", x + d * 0.087, 2.88, 0, 0.093, 0.344, 1.198)
        z = d * 0.559
        m.face(
            "display",
            (x + d * 0.138, 2.744, z),
            (x + d * 0.138, 2.744, -z),
            (x + d * 0.138, 3.016, -z),
            (x + d * 0.138, 3.016, z),
        )
    # Vestibule, equipment room and aisle beyond each partition.
    m.box("pearl", door, 3.07, 0, 1.598, 0.11, 2.537)
    if c.motor:
        m.box("steel", door - 1.257, 2.111, 0, 0.115, 1.984, 2.653)
        m.box("iron", door - 1.163, 2.074, 0, 0.088, 1.815, 0.906)
