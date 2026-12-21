import itertools
import math

from korean_trains_immersive_railroading.geometry.mesh import SIDES
from korean_trains_immersive_railroading.parts.coach import sign, wheelset
from korean_trains_immersive_railroading.parts.markings import relief

from .layout import AXLE, FLOOR, HALF, PIVOT


def loop(x, y, width, height, radius=0, steps=4):
    """Counterclockwise rounded rectangle. All nested rings use matching corners."""
    for n, (i, j) in enumerate(((1, 1), (-1, 1), (-1, -1), (1, -1))):
        for step in range(steps + 1):
            a = (n + step / steps) * math.pi / 2
            yield (
                x + i * (width / 2 - radius) + radius * math.cos(a),
                y + j * (height / 2 - radius) + radius * math.sin(a),
            )


def window(m, side, x, y, width, height, r, panel, wall, inner):
    def ring(w, h, radius, z):
        return [(a, b, side * z) for a, b in loop(x, y, w, h, radius, steps=6)]

    # The side sheet is pierced all the way through, including the inner liner.
    def sheet(w, h, z):
        return ring(w, h, 0.001, z)

    w, h = panel
    front = ring(width, height, r, 1.507)
    outside = ring(width - 0.066, height - 0.066, r - 0.033, 1.52)
    rubber = ring(width - 0.112, height - 0.112, r - 0.056, 1.501)
    glass = ring(width - 0.122, height - 0.122, r - 0.061, 1.467)
    inside = ring(width - 0.086, height - 0.086, r - 0.043, 1.405)
    for paint, a, b in [
        (wall, sheet(w, h, 1.5), front),
        ("seam", front, outside),
        ("rubber", outside, rubber),
        ("steel", rubber, glass),
        ("rubber", glass, inside),
        (inner, inside, sheet(w, h, 1.405)),
    ]:
        m.join(paint, a, b, reverse=side < 0)
    # IR 1.11 selects the translucent pass via the ALPHA group token.
    m.group = "SHELL_2_ALPHA"
    for i in range(len(glass)):
        for reverse in (True, False):
            m.face(
                "glass", (x, y, side * 1.467), glass[i - 1], glass[i], reverse=reverse
            )
    m.group = "SHELL_1"


def sides(m):
    m.group = "SHELL_1"
    first, pitch = -9.04, 2.28
    start, end = first - pitch / 2, first + 7.5 * pitch
    for s in SIDES:

        def strip(color, x0, x1, lo, hi, z=1.45, depth=0.10, side=s):
            m.box(
                color, (x0 + x1) / 2, (lo + hi) / 2, side * z, x1 - x0, hi - lo, depth
            )

        # Single vestibule at the leading end of the coach.
        left = -11.38
        right = -10.35
        for x0, x1 in [(-HALF, left), (right, HALF)]:
            strip("silver", x0, x1, 1.03, 1.70)
            strip("blue", x0, x1, 1.70, 1.89)
            for edge0, edge1 in [(x0, min(start, x1)), (max(x0, end), x1)]:
                if edge1 > edge0:
                    strip("blue", edge0, edge1, 1.89, 2.79)
                    strip("pearl", edge0, edge1, 1.89, 2.79, 1.397, 0.012)
            strip("blue", x0, x1, 2.79, 2.99)
            strip("yellow", x0, x1, 2.99, 3.12)
            strip("ivory", x0, x1, 3.12, 3.255)
            for level in (1.08, 1.24, 1.40, 1.56):
                runs = [(x0, x1)]
                if x0 == right and level > 1.08:
                    runs = [(x0, first - 1.12), (first + 1.12, x1)]
                for a, b in runs:
                    strip("shadow", a, b, level - 0.013, level + 0.008, 1.511, 0.025)
                    strip("pearl", a, b, level + 0.008, level + 0.029, 1.516, 0.035)
            for level, color in [
                (1.70, "pearl"),
                (1.835, "navy"),
                (1.85, "sky"),
                (2.84, "navy"),
                (2.855, "sky"),
                (2.975, "navy"),
                (3.11, "brass"),
            ]:
                strip(color, x0, x1, level - 0.008, level + 0.008, 1.506, 0.014)
            strip("pearl", x0, x1, FLOOR, 1.89, 1.391, 0.022)
            strip("wine", x0, x1, 1.76, 1.805, 1.37, 0.033)
            strip("ivory", x0, x1, 2.79, 3.21, 1.39, 0.025)
        for i in range(8):
            x = first + i * pitch
            window(m, s, x, 2.34, 1.97, 0.784, 0.34, (pitch, 0.90), "blue", "pearl")
            strip("steel", x - 1, x + 1, 1.85, 1.89, 1.366, 0.08)
            for j in SIDES:
                for k in range(3):
                    a = x + j * (1.003 + k * 0.037)
                    strip(
                        ("sand", "fabric", "sand")[k],
                        a - 0.022,
                        a + 0.022,
                        1.89,
                        2.89,
                        1.372,
                        0.052,
                    )

        # The slider, recessed handle, lantern, footboards and vertical grab bars.
        x = (left + right) / 2
        strip("silver", left, right, 0.58, 1.775)
        strip("blue", left, right, 1.775, 1.89)
        strip("blue", left, right, 2.79, 3.01)
        strip("shadow", left, right, 3.01, 3.255)
        window(
            m, s, x, 2.34, 0.54, 0.777, 0.143, (right - left, 0.90), "blue", "silver"
        )
        for a in [left, right]:
            strip("rubber", a - 0.015, a + 0.015, 0.58, 3.05, 1.514, 0.032)
            strip("rim", a - 0.019, a + 0.019, 0.80, 1.765, 1.551, 0.04)
        strip("steel", x - 0.4, x + 0.4, 3.06, 3.18, 1.533, 0.075)
        m.cylinder("glow", x, 3.12, s * 1.58, 0.046, 0.04)
        strip("dark", x - 0.36, x - 0.22, 1.32, 1.53, 1.51, 0.035)
        strip("pearl", x - 0.325, x - 0.288, 1.36, 1.50, 1.539, 0.035)
        for h in (0.57, 0.77, 0.97):
            strip("dark", left, right, h, h + 0.048, 1.43, 0.22)
            strip("rim", left, right, h + 0.025, h + 0.055, 1.545, 0.045)
        sign(m, "car", x, 1.62, s * 1.521, 0.181, 0.181)
        # Interrupt the ribs beneath the enamel lettering.
        relief(m, (first, 1.405, s * 1.50), 2.09, "navy", side=s)
        sign(m, "number", first + 1.37, 1.165, s * 1.542, 0.69, 0.106)
        sign(m, "board", -0.98, 1.53, s * 1.548, 1.48, 0.273)
        for a in [-6.84, 6.84]:
            strip("stop", a - 0.055, a + 0.055, 1.04, 1.074, 1.516, 0.03)
        for a in [HALF - 0.045, -HALF + 0.045]:
            strip("steel", a - 0.038, a + 0.038, 1.0, 3.23, 1.511, 0.034)


def ends_and_roof(m):
    m.group = "FRAME_1"
    m.box("dark", 0, 0.989, 0, 22.98, 0.19, 2.84)
    m.box("chestnut", 0, 1.137, 0, 23.0, 0.106, 2.80)
    for s in SIDES:
        for n in range(5):
            m.box("oak", 0, FLOOR + 0.001, s * (0.14 + n * 0.275), 22.90, 0.002, 0.259)
        for z in SIDES:
            m.box("iron", s * 11.364, 0.73, z * 0.53, 0.39, 0.16, 0.148)
        m.box("iron", s * 11.23, 0.833, 0, 0.782, 0.192, 0.19)
        m.box("dark", s * 11.66, 0.836, 0, 0.18, 0.248, 0.275)
        m.box("steel", s * 11.713, 0.836, s * 0.134, 0.074, 0.185, 0.121)

    m.group = "SHELL_1"
    for s in SIDES:
        for z in SIDES:
            m.box("silver", s * 11.472, 2.139, z * 0.964, 0.086, 2.214, 0.972)
            for i in range(6):
                m.box(
                    "shadow",
                    s * 11.519,
                    2.1,
                    z * (0.61 + i * 0.153),
                    0.012,
                    1.99,
                    0.029,
                )
            for i in range(4):
                m.box(
                    "rubber" if i % 2 else "dark",
                    s * (11.54 + i * 0.047),
                    2.22,
                    z * 0.54,
                    0.043,
                    2.15,
                    0.144,
                )
            m.box("stop", s * 11.52, 1.46, z * 1.193, 0.029, 0.116, 0.144)
        m.box("rubber", s * 11.61, 3.25, 0, 0.177, 0.156, 1.178)
        m.box("tread", s * 11.605, 1.15, 0, 0.197, 0.079, 1.13)
        m.box("pearl", s * 11.416, 1.627, 0, 0.09, 0.878, 0.964)
        m.box("pearl", s * 11.416, 2.979, 0, 0.09, 0.345, 0.964)
        for z in SIDES:
            m.box("pearl", s * 11.416, 2.439, z * 0.356, 0.09, 0.75, 0.25)
        m.box("glassedge", s * 11.414, 2.439, 0, 0.047, 0.74, 0.46)
    m.box("ivory", 0, 3.206, 0, 23.03, 0.102, 2.85)
    section = [
        (1.499, 3.241),
        (1.49, 3.30),
        (1.443, 3.375),
        (1.35, 3.44),
        (1.16, 3.505),
        (0.89, 3.552),
        (0.54, 3.577),
        (0, 3.59),
    ]
    section += [(-z, y) for z, y in reversed(section[:-1])]
    for (z0, y0), (z1, y1) in itertools.pairwise(section):
        m.face("roof", (-HALF, y0, z0), (HALF, y0, z0), (HALF, y1, z1), (-HALF, y1, z1))
        for s in SIDES:
            m.face(
                "silver",
                (s * HALF, 3.22, 0),
                (s * HALF, y0, z0),
                (s * HALF, y1, z1),
                reverse=s < 0,
            )
    for i in range(-7, 8):
        z = i * 0.14
        m.box("shadow", 0, 3.59 - 0.065 * z * z, z, 19.97, 0.035, 0.036)
    for s in SIDES:
        m.box("steel", 0, 3.263, s * 1.487, 23.03, 0.052, 0.086)
        m.box("shadow", s * 10.667, 3.575, 0, 1.66, 0.18, 1.833)
        m.box("silver", s * 10.667, 3.673, 0, 1.68, 0.054, 1.87)
        for j in range(11):
            m.box("dark", s * (10 + j * 0.13), 3.612, 0, 0.061, 0.081, 1.839)


def running_gear(m):
    m.group = "FRAME_1"
    for s in SIDES:
        m.box("iron", 0, 0.965, s * 1.413, 22.93, 0.14, 0.112)
        m.box("dark", 0, 0.817, s * 0.75, 20, 0.16, 0.14)
        for x, w in [
            (-5.16, 1.21),
            (-3.65, 1.52),
            (-1.8, 1.54),
            (0.51, 2.51),
            (2.95, 1.79),
            (5, 1.44),
        ]:
            m.box("dark", x, 0.646, s * 0.75, w, 0.485, 0.95)
            m.box("iron", x, 0.655, s * 1.245, w - 0.07, 0.39, 0.052)
            for j in range(5):
                m.box("dark", x, 0.592 + 0.039 * j, s * 1.275, w * 0.72, 0.019, 0.035)
            for end in SIDES:
                m.box(
                    "steel",
                    x + end * (w / 2 - 0.126),
                    0.665,
                    s * 1.28,
                    0.046,
                    0.188,
                    0.04,
                )
        m.box("steel", 0, 0.382, s * 1.179, 11.78, 0.044, 0.06)
    for direction, x in [("FRONT", -PIVOT), ("REAR", PIVOT)]:
        group = "BOGEY_" + direction
        m.group = group
        m.box("dark", x, 0.645, 0, 0.786, 0.288, 2.29)
        for s in SIDES:
            m.box("iron", x, 0.559, s * 0.998, 3.472, 0.20, 0.22)
            m.box("steel", x, 0.673, s * 0.998, 3.472, 0.057, 0.26)
            m.box("iron", x, 0.354, s * 1.026, 1.44, 0.122, 0.332)
            m.cylinder("rubber", x, 0.794, s * 0.98, 0.344, 0.171, True)
            m.cylinder("steel", x, 0.813, s * 0.98, 0.35, 0.028, True)
            for d in SIDES:
                for j in range(5):
                    m.cylinder(
                        "steel" if j % 2 else "dark",
                        x + d * 0.48,
                        0.433 + j * 0.059,
                        s * 1.157,
                        0.131,
                        0.059,
                        True,
                        10,
                    )
                a = x + d * AXLE
                m.box("iron", a, 0.467, s * 1.093, 0.427, 0.38, 0.24)
                m.cylinder("dark", a, 0.43, s * 1.214, 0.177, 0.085)
                m.cylinder("shadow", a, 0.43, s * 1.26, 0.124, 0.03)
                m.cylinder("iron", a, 0.43, s * 1.28, 0.084, 0.024, steps=8)
                m.box("rubber", a + d * 0.428, 0.394, s * 0.781, 0.129, 0.291, 0.148)
        for index, d in enumerate(SIDES, 1):
            m.group = f"{group}_WHEEL_{index}"
            a = x + d * AXLE
            wheelset(m, a)


def cabin(m):
    m.group = "INTERIOR_1"
    for x in (-10.245, 8.279):
        m.box("oak", x, 2.982, 0, 0.084, 0.335, 2.778)
        for s in SIDES:
            m.box("teak", x, 2, s * 0.909, 0.078, 1.63, 0.975)
            m.box("walnut", x, 2, s * 0.435, 0.11, 1.63, 0.053)
            m.box("steel", x, 2.81, s * 0.95, 0.115, 0.042, 1.02)
            q = x + s * 0.046
            m.face(
                "exit",
                (q, 2.865, 0.205 * s),
                (q, 2.865, -0.205 * s),
                (q, 3.042, -0.205 * s),
                (q, 3.042, 0.205 * s),
            )
    for s in SIDES:
        m.box("chestnut", -1, 2.913, s * 1.108, 18.37, 0.077, 0.576)
        m.box("brass", -1, 2.963, s * 0.82, 18.37, 0.137, 0.056)
        m.box("pearl", -1, 2.878, s * 1.08, 18.37, 0.042, 0.487)
        m.box("steel", 0, 3.12, s * 0.569, 22.83, 0.078, 0.257)
        m.box("sand", 0, 3.142, s * 0.36, 22.83, 0.027, 0.022)
        for row in range(16):
            x = -9.61 + row * 1.14
            m.box("walnut", x, 2.962, s * 0.784, 0.128, 0.077, 0.024)
            m.box("ivory", x, 2.962, s * 0.767, 0.082, 0.029, 0.013)
        for i in range(9):
            m.box("sand", -10.14 + i * 2.286, 3.047, s * 1.124, 0.052, 0.207, 0.529)
            m.box("rubber", -10.14 + i * 2.286, 3.148, s * 0.24, 0.093, 0.023, 0.336)
        for row in range(16):
            x = -9.61 + 1.14 * row
            m.box("dark", x, 1.367, s * 0.842, 0.27, 0.36, 0.58)
            m.box("wine", x, 1.507, s * 0.842, 0.51, 0.121, 1.028)
            for z in (0.315, 0.844, 1.36):
                m.box("shadow", x - 0.04, 1.697, s * z, 0.492, 0.214, 0.055)
                m.box("silver", x - 0.266, 1.73325, s * z, 0.062, 0.1035, 0.059)
                m.box("dark", x - 0.036, 1.811, s * z, 0.522, 0.052, 0.061)
            for z in (s * 0.578, s * 1.106):
                m.box("red", x - 0.041, 1.591, z, 0.515, 0.122, 0.456)
                m.box("velvet", x + 0.234, 1.936, z, 0.131, 0.819, 0.456, 0.179)
                m.box("berry", x + 0.151, 1.969, z, 0.052, 0.597, 0.379, 0.129)
                m.box("wine", x + 0.207, 1.936, z - 0.214, 0.173, 0.758, 0.051, 0.162)
                m.box("wine", x + 0.207, 1.936, z + 0.214, 0.173, 0.758, 0.051, 0.162)
                m.box("red", x + 0.295, 2.264, z, 0.206, 0.202, 0.431, 0.045)
                m.box(
                    "ivory",
                    x + 0.294,
                    2.28,
                    z,
                    0.221,
                    0.185,
                    0.338,
                    0.041,
                    rear="cover",
                )
                for wing in SIDES:
                    m.box(
                        "red",
                        x + 0.198,
                        2.263,
                        z + wing * 0.19,
                        0.169,
                        0.206,
                        0.069,
                        0.044,
                    )
                    m.box(
                        "berry",
                        x + 0.149,
                        2.114,
                        z + wing * 0.197,
                        0.119,
                        0.128,
                        0.065,
                        0.033,
                    )
                m.box("ivory", x + 0.171, 2.217, z, 0.052, 0.195, 0.312, 0.049)
                m.box("sand", x + 0.312, 1.88, z, 0.04, 0.242, 0.35, 0.053)
                m.box("steel", x + 0.35, 2, z, 0.028, 0.04, 0.069)
    m.group = "INTERIOR_2_FULLBRIGHT"
    for s in SIDES:
        for i in range(20):
            m.box("glow", -10.546 + i * 1.11, 3.082, s * 0.569, 1.035, 0.019, 0.18)
