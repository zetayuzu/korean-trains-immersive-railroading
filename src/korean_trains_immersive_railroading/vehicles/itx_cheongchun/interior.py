"""Two saloon floors, adjoining stair flights and end vestibules."""

from korean_trains_immersive_railroading.geometry.mesh import SIDES
from korean_trains_immersive_railroading.parts.itx import partition, tube
from korean_trains_immersive_railroading.parts.seats import chair

from .layout import FLOOR, HIGH, LOW, PITCH


def aisle(m, x, y, length, high=False):
    m.box("aisle", x, y - 0.035, 0, length, 0.07, 2.85)
    m.box("rug", x, y + 0.004, 0, length, 0.008, 0.632)
    ceiling = y + (1.816 if high else 1.89)
    m.box("pearl", x, ceiling, 0, length, 0.046, 2.84)
    m.box("mist", x, ceiling - 0.027, 0, length, 0.037, 0.81)
    deck = y in (LOW, HIGH)
    if deck:
        # Long strip lights, center air duct, luggage shelf and its open rail.
        trim = "pine" if high else "yellow"
        for i in range(37):
            m.box("seam", x + (i - 18) * 0.216, ceiling - 0.053, 0, 0.015, 0.015, 0.31)
        for d in SIDES:
            m.box("slate", x + d * 3.54, ceiling - 0.174, 0, 0.066, 0.282, 0.46)
            m.box("screen", x + d * 3.54, ceiling - 0.17, 0, 0.075, 0.219, 0.397)
            m.box("jade", x + d * 3.54, ceiling - 0.19, 0, 0.08, 0.027, 0.26)
    for s in SIDES:
        if deck:
            m.box(trim, x, ceiling - 0.16, s * 1.037, length, 0.048, 0.07)
            m.box(trim, x, ceiling - 0.047, s * 0.258, length, 0.025, 0.047)
            for i in range(13):
                m.box(
                    "silver",
                    x + (i - 6) * 0.632,
                    ceiling - 0.093,
                    s * 1.032,
                    0.035,
                    0.118,
                    0.05,
                )
        m.box("light", x, ceiling - 0.05, 0.692 * s, length, 0.032, 0.17)
        m.box("seam", x, ceiling - 0.04, 0.494 * s, length, 0.034, 0.045)
        m.box("mist", x, ceiling - 0.094, 1.237 * s, length, 0.136, 0.346)
        m.box("silver", x, ceiling - 0.162, 1.067 * s, length, 0.046, 0.052)
        m.box("chrome", x, y + 0.675, 1.413 * s, length, 0.038, 0.052)


def steps(m, d):
    # The two flights split across the width at each end of the well.
    # Guard the upper landing above the descending flight.
    landing = 10 + d * 4.14
    m.box("steel", landing, HIGH + 0.048, -0.735 * d, 0.091, 0.112, 1.342)
    m.box("sand", landing, HIGH + 0.51, -0.735 * d, 0.069, 0.884, 1.293)
    m.box("blue", landing, HIGH + 0.97, -0.735 * d, 0.089, 0.064, 1.351)
    for pos in (0.097, 1.373):
        m.box("chrome", landing, HIGH + 0.486, -pos * d, 0.08, 0.952, 0.054)
    for side, level in ((1, HIGH), (-1, LOW)):
        for i in range(7):
            x = 10 + d * (5.67 - i * 0.23)
            y = FLOOR + (level - FLOOR) * (i + 1) / 7
            z = side * d * 0.696
            m.box("steel", x, y - 0.1, z, 0.23, 0.19, 1.316)
            m.box("sand", x, y - 0.01, z, 0.231, 0.02, 1.316)
            m.box("yellow", x + d * 0.09, y + 0.002, z, 0.042, 0.008, 1.29)
            if i in (0, 3, 6):
                m.box("chrome", x, y + 0.39, z * 0.09, 0.039, 0.82, 0.039)
        # Continuous handrails return to horizontal at the landing.
        x0, x1 = 10 + d * 5.83, 10 + d * 4.15
        for rail, height, paint in ((1.91, 0.77, "blue"), (0.09, 0.84, "chrome")):
            tube(m, paint, x0, FLOOR + height, x1, level + height, z * rail, 0.028)
            for xend, f, sign in ((x0, FLOOR, d), (x1, level, -d)):
                tube(
                    m,
                    paint,
                    xend,
                    f + height,
                    xend + sign * 0.166,
                    f + height,
                    z * rail,
                    0.028,
                )
        # The stair turns across the vestibule over the bogie.
        for i in range(3):
            u = 10 + d * (5.91 + 0.185 * i)
            y = FLOOR + 0.007 + 0.015 * i
            m.face(
                "steel",
                (u, y, 0),
                (u + d * 0.19, y, 0),
                (u + d * 0.19, y, z * 1.89),
                (u, y, z * 1.89),
            )
            m.face(
                "yellow",
                (u, y + 0.003, 0),
                (u + 0.038 * d, y + 0.003, 0),
                (u + d * (0.038 + i * 0.155), y + 0.003, z * 1.89),
                (u + d * i * 0.155, y + 0.003, z * 1.89),
            )
        m.box("iron", 10 + d * 5.88, 1.67, z * 1.82, 0.046, 1.56, 0.043)


def vestibule(m, c, d):
    x = 10 + 10 * d if not c.cab else c.length
    # Clear space beside each pair of doors, above the outer axle.
    if c.bilevel:
        m.box("aisle", x - d * 2.232, FLOOR - 0.05, 0, 3.97, 0.1, 2.85)
        m.box("pearl", x - d * 2.232, 3.29, 0, 3.97, 0.058, 2.86)
        m.box("light", x - d * 2.232, 3.252, 0, 3.92, 0.038, 0.26)
    for s in SIDES:
        if c.cab:
            for i in range(2):
                a = x - (1.04 + i * 0.73)
                for z in (1.12, 1.26):
                    m.box("steel", a, 1.88, s * z, 0.054, 1.38, 0.052)
                m.box("blue", a, 2.52, s * 1.13, 0.104, 0.12, 0.23)
                m.box("chrome", a, 1.234, s * 1.075, 0.09, 0.068, 0.59)
        elif (c.number, d) not in ((3, -1), (6, 1)):
            m.cylinder(
                "chrome", x - d * 1.09, 2.881, s * 0.935, 0.025, 1.69, longitudinal=True
            )
            for i in range(3):
                handle = x - d * (0.779 + i * 0.483)
                m.box("iron", handle, 2.8, s * 0.935, 0.033, 0.16, 0.031)
                for k in SIDES:
                    tube(
                        m,
                        "silver",
                        handle,
                        2.74,
                        handle + k * 0.087,
                        2.609,
                        s * 0.935,
                        0.014,
                    )
                m.box("steel", handle, 2.609, s * 0.935, 0.183, 0.031, 0.031)
                a = x - d * (0.779 + i * 0.483)
                m.box("back", a, 2.033, s * 1.319, 0.447, 0.87, 0.114)
                m.box("fold", a, 1.81, s * 1.224, 0.431, 0.514, 0.09)
                m.box("silver", a, 1.492, s * 1.317, 0.451, 0.099, 0.17)
        else:
            m.box("ivory", x - d * 1.073, 2.23, s * 1.03, 1.566, 2.08, 0.756)
            m.box("blue", x - d * 1.31, 2.39, s * 0.637, 0.22, 0.22, 0.038)
        m.box("steel", x - d * 1.918, 2.159, s * 1.239, 0.044, 1.91, 0.044)


def inside(m, c):
    m.group = "SHELL_1"
    if c.bilevel:
        for f in (LOW, HIGH):
            aisle(m, 10, f, 8.4, f == HIGH)
        for d in SIDES:
            m.box("mist", 10 + d * 5.01, 2.06, 0, 1.71, 2.29, 0.057)
            m.box("mist", 10 + d * 5.43, 3.453, 0, 2.57, 0.256, 2.83)
            steps(m, d)
            vestibule(m, c, d)
    else:
        a = 1.29 if c.cab else 0.25
        b = c.length - 0.25
        aisle(m, (a + b) / 2, FLOOR, b - a)
        for s in SIDES:
            m.box("silver", c.center, 2.859, s * 1.21, c.rows * PITCH, 0.051, 0.401)
            m.box("nickel", c.center, 2.926, s * 1.011, c.rows * PITCH, 0.102, 0.071)
        for d in SIDES:
            partition(m, c.center + d * (c.rows * PITCH / 2 + 0.123))
            if d > 0 or not c.cab:
                vestibule(m, c, d)
        if c.cab:
            for s in SIDES:
                m.box("ink", 3.39, 1.968, s * 0.663, 0.141, 0.882, 0.5, 0.094)
                m.box("seat", 3.16, 1.601, s * 0.663, 0.513, 0.113, 0.483)
                m.cylinder("steel", 3.16, 1.396, s * 0.663, 0.096, 0.388, True)
            partition(m, 4.54)
        if c.number in (3, 6):
            x = 5.2 if c.number == 3 else 15.42
            for s in SIDES:
                m.box("sand", x, 2.164, s * 1.074, 3.024, 1.971, 0.745)
                m.box("pearl", x, 2.143, s * 0.691, 1.139, 1.871, 0.029)
                m.box("blue", x, 2.5, 0.665 * s, 0.192, 0.186, 0.026)
                m.box("chrome", x + 0.395, 2.102, s * 0.66, 0.045, 0.45, 0.055)
    for i, (x, y, z) in enumerate(c.seats(), 1):
        # IR takes the component's lowest point as the sitting height.
        # Keep the pedestal outside that group.
        m.box("steel", x, y + 0.15, z, 0.186, 0.298, 0.191)
        seat = m.translated((x, y - 1.15, z))
        # A full-height aisle hitbox intercepts clicks aimed at the window.
        aisle_pad = None
        if c.bilevel:
            if abs(z) > 0.9:
                seat.group = f"SEAT_{i}"
            else:
                aisle_pad = f"SEAT_{i}"
        chair(
            seat,
            -1 if c.number == 8 else 1,
            False,
            pad_group=aisle_pad,
            slim_head=c.bilevel,
        )
