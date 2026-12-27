"""Walk-through centre aisle, overhead lighting, luggage, seats and service bays."""

from korean_trains_immersive_railroading.geometry.mesh import SIDES
from korean_trains_immersive_railroading.parts.coach import sign
from korean_trains_immersive_railroading.parts.seats import chair

from .layout import places


def rack(m, x, s):
    for d in SIDES:
        m.box("silver", x + d * 0.355, 2.126, s * 0.907, 0.043, 1.372, 1.044)
    for y in (1.47, 1.992, 2.52):
        m.box("warm", x, y, s * 0.907, 0.715, 0.048, 1.044)
        m.box("trim", x, y + 0.019, s * 0.392, 0.71, 0.061, 0.056)


def seating(m, c):
    first = c.number == 1
    for row, seat, kind in places(c):
        x = c.windows[row - 1]
        d = -1 if c.number in (5, 6) else 1
        s = d * (-1 if seat in "AB" else 1)
        z = s * ((1.163 if first else 1.12) if seat in "AD" else 0.569)
        if kind == "rack":
            if seat in "AD":
                rack(m, x, s)
            continue
        if kind != "chair":
            wide = row != 3
            z = s * 0.898 if wide else z
            w = 0.963 if wide else 0.5
            m.box("blue", x, 1.425, z, 0.904, 0.008, w)
            for end in SIDES:
                m.box("gold", x + end * 0.441, 1.435, z, 0.023, 0.014, w)
            if seat != "B":
                m.cylinder(
                    "chrome",
                    x,
                    1.963,
                    s * 1.34,
                    0.025,
                    0.83,
                    steps=8,
                    longitudinal=True,
                )
                for j in SIDES:
                    m.box("steel", x + j * 0.38, 1.963, s * 1.39, 0.04, 0.05, 0.128)
                m.box("slate", x, 1.78, s * 1.414, 0.186, 0.13, 0.053)
                m.box("ruby", x, 1.78, s * 1.378, 0.068, 0.066, 0.034)
            continue
        m.box("steel", x, 1.56, z, 0.19, 0.31, 0.102)
        chair(m.translated((x, 0.25, z)), d, first)
        if first:
            m.box("screen", x + d * 0.326, 2.488, z, 0.04, 0.207, 0.333, d * 0.028)
            m.box("aqua", x + d * 0.35, 2.48, z, 0.014, 0.155, 0.273, d * 0.019)
            m.box("ice", x + d * 0.363, 2.481, z, 0.012, 0.024, 0.231)
        m.box("slate", x + d * 0.337, 1.971, z, 0.026, 0.078, 0.26)


def service(m, c, a, b):
    for s in SIDES:
        if c.number in (5, 6):
            rack(m, b + 0.58 if c.number == 6 else b + 0.52, s)
        if c.cab:
            x = c.length - 3.14
            m.box("warm", x, 2.38, s * 0.972, 1.54, 1.91, 0.946)
            m.box("seam", x, 2.36, s * 0.485, 0.818, 1.878, 0.039)
            m.box("pearl", x, 2.36, s * 0.463, 0.768, 1.827, 0.029)
            m.box("blue", x, 2.78, s * 0.438, 0.186, 0.192, 0.039)
            sign(m, "num", x, 2.78, s * 0.41, 0.125, 0.144)
        elif c.number in (3, 4):
            x = a - 1.13
            m.box("warm", x, 2.4, s * 0.979, 1.89, 1.96, 0.965)
            if s == -1:
                m.box("ink", x, 2.36, s * 0.475, 1.18, 1.74, 0.08)
                for i in range(6):
                    for j in range(4):
                        m.box(
                            ("rose", "aqua", "ice", "gold")[(j + i) % 4],
                            x - 0.421 + j * 0.235,
                            2.42 + i * 0.124,
                            s * 0.408,
                            0.135,
                            0.086,
                            0.054,
                        )
                m.box("steel", x, 1.81, s * 0.417, 0.772, 0.164, 0.048)
            else:
                m.box("steel", x, 2.402, s * 0.481, 1.11, 1.91, 0.056)
                m.box("pearl", x, 2.402, s * 0.446, 1.016, 1.836, 0.023)
                m.box("trim", x + 0.35, 2.361, s * 0.409, 0.043, 0.44, 0.052)
                if c.number == 3:
                    rack(m, 2.86, s)
    if c.number == 3:
        rack(m, b + 0.62, -1)
        m.box("mist", b + 1.2, 2.39, 0.985, 2.27, 1.961, 0.899)


def cabin(m, c):
    m.group = "SHELL_1"
    start = 4.7 if c.cab else 0.49
    end = c.length - 0.49
    mid = (start + end) / 2
    span = end - start
    m.box("rug", mid, 1.268, 0, span, 0.291, 2.955)
    m.box("aisle", mid, 1.415, 0, span, 0.009, 0.575)
    m.box("ivory", mid, 3.453, 0, span, 0.094, 2.962)
    a, b = c.windows[0] - 0.71, c.windows[-1] + 0.71
    for s in SIDES:
        m.box("warm", mid, 1.72, s * 1.447, span, 0.59, 0.052)
        if c.cab:
            m.box("slate", 5.59, 2.25, s * 1.407, 1.59, 0.65, 0.052)
        # Keep the upper lining behind the rear edge of the cab side glass.
        lintel = 5.42 if c.cab else start
        m.box("warm", (lintel + end) / 2, 3.192, s * 1.434, end - lintel, 0.587, 0.091)
        x = (a + b) / 2
        m.box("champagne", x, 3.008, s * 1.171, b - a, 0.083, 0.478)
        m.box("silver", x, 3.046, s * 0.932, b - a, 0.104, 0.061)
        m.box("light", x, 3.365, s * 0.787, b - a, 0.057, 0.22)
        for j in range(4):
            m.box("warm", x, 3.407, s * (0.07 + j * 0.153), b - a, 0.034, 0.083)
        for pos in c.side_windows(s):
            m.box("trim", pos, 2.929, s * 1.176, 0.408, 0.061, 0.226)
            m.box("lamp", pos, 2.893, s * 1.156, 0.128, 0.025, 0.067)
            m.box("warm", pos, 2.06, s * 1.34, 0.674, 0.055, 0.194)
    for x, d in ((a, 1), (b, -1)):
        for s in SIDES:
            if c.number == 1 and d == 1:
                for z in (0.569, 1.163):
                    m.box("screen", x + 0.075, 2.488, s * z, 0.06, 0.229, 0.353)
                    m.box("aqua", x + 0.11, 2.48, s * z, 0.014, 0.163, 0.286)
                    m.box("ice", x + 0.12, 2.481, s * z, 0.012, 0.024, 0.231)
            m.box("wood", x, 2.413, s * 0.948, 0.087, 2.01, 1.062)
            m.box("trim", x, 2.363, s * 0.429, 0.11, 1.906, 0.075)
        m.box("warm", x, 3.253, 0, 0.098, 0.307, 0.898)
        m.box(
            "slate",
            x + 0.073 * d,
            3.16,
            0,
            0.146,
            0.289,
            1.088,
            rear="route" if d == 1 else None,
        )
        if d < 0:
            m.face(
                "route",
                (x - 0.15, 3.05, -0.491),
                (x - 0.15, 3.05, 0.491),
                (x - 0.15, 3.27, 0.491),
                (x - 0.15, 3.27, -0.491),
            )
    door = c.doors[0]
    for s in SIDES:
        for d in SIDES:
            m.cylinder(
                "chrome", door + d * 0.489, 2.237, s * 1.338, 0.022, 1.50, True, 8
            )
            for y in (1.505, 2.959):
                m.box("steel", door + d * 0.489, y, s * 1.39, 0.051, 0.054, 0.129)
        m.box("wood", door, 1.706, s * 1.402, 1.016, 0.539, 0.036)
        m.box("wood", door, 3.128, s * 1.372, 1.016, 0.401, 0.034)
        m.box("lamp", door, 3.375, s * 0.63, 0.85, 0.057, 0.214)
    seating(m, c)
    service(m, c, a, b)
