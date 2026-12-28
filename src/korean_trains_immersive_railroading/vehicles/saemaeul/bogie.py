"""MAN-style side frames and rotating wheelsets for the 1990–91 coach."""

from korean_trains_immersive_railroading.geometry.mesh import SIDES
from korean_trains_immersive_railroading.parts.coach import wheelset

from .body import side_member
from .layout import AXLE, PIVOT


def side_frames(m, x):
    m.box("dark", x, 0.49, 0, 0.76, 0.215, 2.06)
    for s in SIDES:
        # Dropped centre and raised ends clear the axleboxes.
        for paint, lo, hi, depth in (
            ("iron", 0, 0.145, 0.24),
            ("steel", 0.145, 0.18, 0.3),
        ):
            profile = []
            for d in SIDES:
                for u, y in [(0.57, 0.29), (0.86, 0.62), (1.58, 0.62), (1.74, 0.57)]:
                    profile.append((x + d * u, y + lo, y + hi))
            side_member(m, paint, s * 1.06, depth, sorted(profile))
        # Air bellows and the two exposed coils below the body sill.
        m.cylinder("rubber", x, 0.70, s * 0.91, 0.315, 0.29, True)
        m.cylinder("steel", x, 0.86, s * 0.91, 0.33, 0.04, True)
        m.box("dark", x, 0.288, s * 1.15, 0.97, 0.075, 0.33)
        m.box("iron", x, 0.811, s * 1.15, 0.97, 0.065, 0.33)
        m.cylinder("steel", x, 0.55, s * 1.23, 0.042, 0.49, True, 8)
        for d in SIDES:
            coil = x + d * 0.25
            m.cylinder("rubber", coil, 0.55, s * 1.19, 0.114, 0.48, True, 10)
            for j in range(7):
                m.cylinder(
                    "steel", coil, 0.356 + j * 0.066, s * 1.19, 0.14, 0.04, True, 10
                )
            a = x + d * AXLE
            m.box("iron", a, 0.47, s * 1.085, 0.393, 0.365, 0.257)
            m.cylinder("dark", a, 0.43, s * 1.21, 0.177, 0.085)
            m.cylinder("steel", a, 0.43, s * 1.26, 0.132, 0.03, steps=12)
            m.cylinder("iron", a, 0.43, s * 1.28, 0.089, 0.024, steps=8)
            for k in SIDES:
                seat = a + k * 0.315
                m.box("iron", seat, 0.326, s * 1.10, 0.28, 0.068, 0.21)
                m.cylinder("rubber", seat, 0.49, s * 1.10, 0.084, 0.29, True, 8)
                for j in range(4):
                    m.cylinder(
                        "steel",
                        seat,
                        0.385 + j * 0.067,
                        s * 1.10,
                        0.105,
                        0.036,
                        True,
                        8,
                    )


def bogies(m):
    for direction, x in [("FRONT", -PIVOT), ("REAR", PIVOT)]:
        group = "BOGEY_" + direction
        m.group = group
        side_frames(m, x)
        for index, d in enumerate(SIDES, 1):
            m.group = f"{group}_WHEEL_{index}"
            a = x + d * AXLE
            wheelset(m, a)
            for s in SIDES:
                m.cylinder("iron", a, 0.43, s * 0.43, 0.285, 0.063, steps=20)
                m.cylinder("steel", a, 0.43, s * 0.469, 0.269, 0.015, steps=20)
