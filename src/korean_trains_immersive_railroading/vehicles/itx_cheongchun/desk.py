"""Angled console and paired displays. The two speed needles are IR widgets."""

from korean_trains_immersive_railroading.geometry.mesh import SIDES
from korean_trains_immersive_railroading.parts.cab import speedometer


def displays(m, panel, rotate):
    # Coordinates in the common cab's instrument frame. Keep both needles
    # on the same plane as the instrument texture and clear of the switches.
    m.box("ink", 4.126, 2.635, 0, 0.232, 0.424, 2.093, -0.046)
    m.box("rubber", 4.14, 2.852, 0, 0.28, 0.038, 2.126)
    for s in SIDES:
        z = s * 0.245
        m.box("rubber", 4.224, 2.65, z, 0.046, 0.343, 0.476)
        m.box("screen", 4.25, 2.646, z, 0.018, 0.295, 0.431)
        if s < 0:
            speedometer(m, panel, rotate, z)
        else:
            # A car-by-car status strip on the left multifunction display.
            for j in range(8):
                pos = z + 0.123 - 0.036 * j
                m.box(
                    "aqua" if j in (0, 7) else "steel",
                    4.264,
                    2.668,
                    pos,
                    0.009,
                    0.051,
                    0.031,
                )
                m.box("jade", 4.265, 2.62, pos, 0.009, 0.014, 0.021)
            for j in range(3):
                m.box(
                    "slate", 4.265, 2.565 + 0.026 * j, z, 0.009, 0.013, 0.215 - 0.04 * j
                )
            m.box("aqua", 4.265, 2.745, z, 0.009, 0.014, 0.286)
        for j in range(4):
            m.box(
                "aqua" if j == 0 else "slate",
                4.265,
                2.568 + j * 0.046,
                z + s * 0.171,
                0.012,
                0.019,
                0.044,
            )
        for j in range(6):
            m.box("steel", 4.26, 2.491, z + (j - 2.5) * 0.057, 0.021, 0.018, 0.043)
        for i in range(5):
            m.box("rubber", 4.325, 2.472, s * (0.11 + 0.074 * i), 0.062, 0.023, 0.057)
            m.box(
                ("ruby", "yellow", "green", "white", "aqua")[i],
                4.325,
                2.486,
                s * (0.11 + 0.074 * i),
                0.043,
                0.012,
                0.033,
            )
    # The round instrument and annunciators are to the driver's left.
    speedometer(m, panel, rotate, 0.674)
    for i in range(3):
        for j in range(4):
            m.box(
                ("green", "ruby", "gold", "iron")[j],
                4.251,
                2.55 + j * 0.065,
                0.842 + i * 0.06,
                0.026,
                0.033,
                0.04,
            )
    panel("pc", 4.26, 2.725, -0.763, 0.416, 0.089)
    for j in range(3):
        for i in range(7):
            m.box(
                "iron" if i < 6 else "green",
                4.252,
                2.51 + j * 0.054,
                -0.603 - i * 0.056,
                0.023,
                0.035,
                0.042,
            )
    # Radio mounted above the right-hand wing.
    m.box("rubber", 4.12, 2.999, -1.063, 0.142, 0.271, 0.419)
    m.box("screen", 4.2, 2.999, -1.063, 0.026, 0.208, 0.34)
    for i in range(4):
        m.box("aqua", 4.217, 2.941 + 0.037 * i, -1.073, 0.015, 0.014, 0.189 + i * 0.024)
