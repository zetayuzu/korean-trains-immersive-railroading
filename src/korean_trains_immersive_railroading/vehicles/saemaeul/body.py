import itertools

from korean_trains_immersive_railroading.geometry.mesh import SIDES
from korean_trains_immersive_railroading.parts.coach import sign, window
from korean_trains_immersive_railroading.parts.markings import relief

from .layout import FIRST_WINDOW, FLOOR, HALF, WINDOW_PITCH


def side_member(m, paint, z, depth, profile):
    """Loft the lower and upper edges along increasing X."""
    sections = [
        [
            (x, lo, z - depth / 2),
            (x, hi, z - depth / 2),
            (x, hi, z + depth / 2),
            (x, lo, z + depth / 2),
        ]
        for x, lo, hi in profile
    ]
    m.face(paint, *sections[0], reverse=True)
    for a, b in itertools.pairwise(sections):
        m.join(paint, a, b)
    m.face(paint, *sections[-1])


def skirt(m, s, left, right):
    # The vestibule step fills the break at the leading end.
    edge = [
        (right, 0.58),
        (-10.1, 0.58),
        (-9.86, 0.88),
        (-6.04, 0.88),
        (-5.8, 0.58),
        (5.8, 0.58),
        (6.04, 0.88),
        (9.86, 0.88),
        (10.1, 0.58),
        (HALF, 0.58),
    ]
    side_member(m, "pearl", s * 1.476, 0.046, [(x, y, 1.03) for x, y in edge])
    m.box("pearl", (left - HALF) / 2, 0.805, s * 1.476, left + HALF, 0.45, 0.046)
    # Return the sheet around each end and close the step well under the door.
    for end in SIDES:
        m.box("pearl", end * (HALF - 0.028), 0.805, s * 1.346, 0.056, 0.45, 0.214)
    m.box("dark", (left + right) / 2, 0.748, s * 1.292, right - left, 0.309, 0.142)
    m.box("shadow", 0, 0.607, s * 1.5, 11.6, 0.026, 0.012)
    for x in (-5.72, -3.43, -1.14, 1.14, 3.43, 5.72):
        m.box("shadow", x, 0.82, s * 1.5, 0.016, 0.4, 0.012)


def sides(m):
    m.group = "SHELL_1"
    first, pitch = FIRST_WINDOW, WINDOW_PITCH
    start, end = first - pitch / 2, first + 7.5 * pitch
    for s in SIDES:

        def strip(color, x0, x1, lo, hi, z=1.45, depth=0.10, side=s):
            m.box(
                color, (x0 + x1) / 2, (lo + hi) / 2, side * z, x1 - x0, hi - lo, depth
            )

        # Single vestibule at the leading end of the coach.
        left = -11.38
        right = -10.35
        skirt(m, s, left, right)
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
                    # Flatten the rib under the raised strokes so it never masks them.
                    strip(
                        "shadow",
                        first - 1.12,
                        first + 1.12,
                        level - 0.01,
                        level + 0.014,
                        1.501,
                        0.008,
                    )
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
            window(
                m,
                s,
                x,
                2.34,
                1.97,
                0.784,
                0.34,
                (pitch, 0.90),
                "blue",
                "pearl",
                skin=1.5,
                liner=1.405,
            )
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
        strip("pearl", left, right, 0.58, 1.775)
        strip("blue", left, right, 1.775, 1.89)
        strip("blue", left, right, 2.79, 3.01)
        strip("shadow", left, right, 3.01, 3.255)
        window(
            m,
            s,
            x,
            2.34,
            0.54,
            0.777,
            0.143,
            (right - left, 0.90),
            "blue",
            "silver",
            skin=1.5,
            liner=1.405,
        )
        for a in [left, right]:
            strip("rubber", a - 0.015, a + 0.015, 0.58, 3.05, 1.514, 0.032)
            for h in (0.83, 1.755):
                strip("steel", a - 0.026, a + 0.026, h - 0.023, h + 0.023, 1.547, 0.068)
            m.cylinder("rim", a, 1.29, s * 1.578, 0.021, 0.95, True, 8)
        strip("steel", left, right, 3.038, 3.19, 1.523, 0.055)
        strip("rim", left, right, 3.18, 3.214, 1.54, 0.083)
        m.cylinder("dark", x, 3.112, s * 1.56, 0.076, 0.035)
        m.cylinder("glow", x, 3.112, s * 1.584, 0.049, 0.032)
        strip("shadow", x - 0.404, x - 0.18, 1.274, 1.583, 1.506, 0.02)
        strip("rubber", x - 0.369, x - 0.215, 1.316, 1.541, 1.52, 0.018)
        strip("rim", x - 0.348, x - 0.236, 1.342, 1.515, 1.532, 0.016)
        for h in (0.57, 0.77, 0.97):
            strip("dark", left, right, h, h + 0.048, 1.43, 0.22)
            strip("rim", left, right, h + 0.025, h + 0.055, 1.545, 0.045)
        strip("steel", x - 0.11, x + 0.11, 1.51, 1.73, 1.511, 0.026)
        sign(m, "car", x, 1.62, s * 1.527, 0.181, 0.181)
        relief(m, (first, 1.405, s * 1.50), 2.09, "navy", side=s)
        sign(m, "number", first + 1.37, 1.165, s * 1.542, 0.69, 0.106)
        strip("steel", -1.74, -0.22, 1.374, 1.686, 1.52, 0.048)
        sign(m, "board", -0.98, 1.53, s * 1.548, 1.48, 0.273)
        for a in [-6.84, 6.84]:
            strip("stop", a - 0.055, a + 0.055, 1.04, 1.074, 1.516, 0.03)
        for a in [HALF - 0.045, -HALF + 0.045]:
            strip("steel", a - 0.038, a + 0.038, 1.0, 3.23, 1.511, 0.034)


def floor_and_couplers(m):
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


def ends_and_roof(m):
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
            m.cylinder(
                "dark", s * 11.53, 1.46, z * 1.193, 0.097, 0.04, longitudinal=True
            )
            m.cylinder(
                "stop", s * 11.556, 1.46, z * 1.193, 0.063, 0.022, longitudinal=True
            )
            m.box("steel", s * 11.47, 2.439, z * 0.23, 0.042, 0.79, 0.038)
        for y in (2.064, 2.814):
            m.box("steel", s * 11.47, y, 0, 0.042, 0.04, 0.425)
        for i in range(4):
            x = s * (11.54 + i * 0.047)
            paint = "rubber" if i % 2 else "dark"
            depth = 0.156 if i % 2 else 0.124
            for z in SIDES:
                m.box(paint, x, 2.17, z * 0.54, 0.048, 2.04, depth)
            m.box(paint, x, 3.19 + depth / 2, 0, 0.048, depth, 1.08 + depth)
        m.box("tread", s * 11.605, 1.15, 0, 0.197, 0.079, 1.13)
        m.box("pearl", s * 11.416, 1.627, 0, 0.09, 0.878, 0.964)
        m.box("pearl", s * 11.416, 2.979, 0, 0.09, 0.345, 0.964)
        for z in SIDES:
            m.box("pearl", s * 11.416, 2.439, z * 0.356, 0.09, 0.75, 0.25)
        m.box("glassedge", s * 11.414, 2.439, 0, 0.047, 0.755, 0.466)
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
                reverse=s > 0,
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


def underfloor(m):
    m.group = "FRAME_1"
    for s in SIDES:
        m.box("iron", 0, 0.965, s * 1.413, 22.93, 0.14, 0.112)
        # End the longitudinal beams before the wheelsets swing beneath the floor.
        m.box("dark", 0, 0.817, s * 0.75, 11.78, 0.16, 0.14)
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
