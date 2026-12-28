from itertools import pairwise

from korean_trains_immersive_railroading.geometry.mesh import SIDES
from korean_trains_immersive_railroading.parts.coach import wheelset

from .layout import AXLE, PIVOT


def side_frame(m, x, side, direction):
    # A web with two flanges rises over the bearing on each side of the spring.
    profile = [
        (0.35, 0.35),
        (0.54, 0.36),
        (0.76, 0.68),
        (AXLE + 0.29, 0.68),
        (AXLE + 0.47, 0.60),
    ]
    for color, lo, hi, depth in (
        ("iron", 0, 0.14, 0.25),
        ("dust", 0.14, 0.168, 0.31),
        ("dark", -0.03, 0, 0.30),
    ):
        sections = [
            [
                (x + direction * u, y + h, side * 1.09 + dz * depth / 2)
                for h, dz in ((lo, -1), (hi, -1), (hi, 1), (lo, 1))
            ]
            for u, y in profile
        ]
        m.face(color, *sections[0], reverse=direction > 0)
        for a, b in pairwise(sections):
            m.join(color, a, b, reverse=direction < 0)
        m.face(color, *sections[-1], reverse=direction < 0)


def bogies(m):
    for direction, x in (("FRONT", -PIVOT), ("REAR", PIVOT)):
        group = "BOGEY_" + direction
        m.group = group
        m.box("iron", x, 0.584, 0, 0.659, 0.254, 2.302)
        for s in SIDES:
            # KT-23 recessed air spring, radius rods, damper and side frames.
            m.box("dark", x, 0.446, s * 1.09, 1.39, 0.20, 0.292)
            m.box("iron", x, 0.349, s * 1.102, 1.36, 0.072, 0.305)
            m.box("dust", x, 0.410, s * 1.242, 0.404, 0.108, 0.032)
            m.box("steel", x, 0.410, s * 1.263, 0.258, 0.062, 0.023)
            # Air bellows between upper and lower steel seats.
            for y, r, h, color in (
                (0.556, 0.343, 0.05, "iron"),
                (0.625, 0.364, 0.088, "rubber"),
                (0.683, 0.339, 0.028, "dark"),
                (0.739, 0.364, 0.084, "rubber"),
                (0.799, 0.354, 0.036, "iron"),
                (0.857, 0.318, 0.08, "dark"),
            ):
                m.cylinder(color, x, y, s * 1.019, r, h, True, 16)
            for d in SIDES:
                a = x + d * AXLE
                side_frame(m, x, s, d)
                for y, h, r, paint in (
                    (0.357, 0.101, 0.081, "dark"),
                    (0.524, 0.25, 0.056, "steel"),
                    (0.706, 0.197, 0.07, "dust"),
                ):
                    m.cylinder(paint, x + d * 0.50, y, s * 1.293, r, h, True, 8)
                for y in (0.318, 0.796):
                    m.box("iron", x + d * 0.50, y, s * 1.254, 0.168, 0.048, 0.24)
                # Paired angled elastomer blocks either side of each axle box.
                for k in SIDES:
                    for j in range(4):
                        m.box(
                            "dark" if j % 2 == 0 else "dust",
                            a + k * (0.267 + j * 0.038),
                            0.5,
                            s * 1.096,
                            0.038,
                            0.349,
                            0.24,
                            -k * 0.148,
                        )
                    m.box("iron", a + k * 0.234, 0.331, s * 1.122, 0.136, 0.076, 0.27)
                m.box("iron", a, 0.44, s * 1.107, 0.429, 0.359, 0.254)
                m.cylinder("dark", a, 0.43, s * 1.242, 0.18, 0.066, steps=12)
                m.cylinder("dust", a, 0.43, s * 1.288, 0.139, 0.03, steps=12)
                m.cylinder("iron", a, 0.43, s * 1.307, 0.091, 0.021, steps=10)
                for y in (0.349, 0.511):
                    for k in SIDES:
                        m.box("rim", a + k * 0.082, y, s * 1.315, 0.039, 0.039, 0.026)
                m.box("dark", a + d * 0.491, 0.471, s * 0.824, 0.136, 0.385, 0.148)
                m.box("dust", a + d * 0.48, 0.593, s * 1.088, 0.081, 0.264, 0.06)
                m.box("slot", a + d * 0.487, 0.477, s * 1.262, 0.088, 0.349, 0.067)
                m.box("grease", a + d * 0.361, 0.296, s * 1.262, 0.33, 0.052, 0.076)
        for i, d in enumerate(SIDES, 1):
            m.group = f"{group}_WHEEL_{i}"
            axle = x + d * AXLE
            wheelset(m, axle)
            for s in SIDES:
                m.cylinder("iron", axle, 0.43, s * 0.43, 0.285, 0.063, steps=20)
                m.cylinder("steel", axle, 0.43, s * 0.469, 0.269, 0.015, steps=20)
