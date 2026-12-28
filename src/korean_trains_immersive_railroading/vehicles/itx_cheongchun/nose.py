"""368000 cab. Horizontal sections run from the glass out to the roof joint."""

from itertools import pairwise
from math import cos, pi, sin

from korean_trains_immersive_railroading.geometry.mesh import SIDES
from korean_trains_immersive_railroading.parts.itx import glass

from .layout import WIDTH, roof_section
from .mark import badge

JOIN = 2.3125


def rake(y):
    return 0.375 + max(0, y - 1.93) * 0.35 + max(0, y - 3.375) ** 2 * 2.4


def sections():
    # Each station defines the half-width of the center panel, mask and
    # body, then the sweep of the green shoulder towards the passenger door.
    for y, center, mask, tip in [
        (0.29, 0.64, 0.90, 0.31),
        (0.46, 0.64, 0.90, 0.31),
        (0.98, 0.64, 0.90, 0.31),
        (1.06, 0.64, 0.89, 0.31),
        (1.19, 0.85, 0.895, 0.32),
        (1.64, 0.85, 0.914, 0.34),
        (1.93, 0.84, 0.93, 0.37),
        (1.986, 0.79, 1.01, 0.38),
        (2.035, 0.715, 1.04, 0.39),
        (2.08, 0.77, 1.056, 0.42),
        (2.11, 0.83, 1.066, 0.47),
        (2.16, 0.886, 1.074, 0.55),
        (2.22, 0.904, 1.08, 1.16),
        (2.54, 0.957, 1.13, 1.49),
        (2.83, 0.99, 1.15, JOIN),
        (2.94, 0.965, 1.153, JOIN),
        (3.0, 0.926, 1.155, JOIN),
        (3.04, 0.862, 1.155, JOIN),
        (3.06, 0.8, 1.155, JOIN),
        (3.16, 0.8, 1.139, JOIN),
        (3.25, 0.77, 1.11, JOIN),
    ]:
        yield y, center, mask, WIDTH, tip
    for y, width in roof_section(False):
        t = (y - 3.375) / 0.375
        yield y, 0.74 - 0.12 * t, 1.09 - 0.19 * t, width, JOIN


def section(station, s):
    y, center, mask, width, tip = station
    x = rake(y)

    def pt(dx, z):
        return x + dx, y, s * z

    # Keep the lamp carrier almost flat. Wrap the outside corner into the side.
    yield pt(0, 0)
    yield pt(0, center)
    yield pt(0.012, mask)
    for i in range(1, 9):
        a = pi * i / 16
        yield pt(0.012 + 0.55 * (1 - cos(a)), mask + (width - mask) * sin(a))
    yield max(x + 0.576, tip), y, s * width
    yield JOIN, y, s * width


def skin(m):
    stations = list(sections())
    for s in SIDES:
        for lo, hi in pairwise(stations):
            y = lo[0]
            lower, upper = list(section(lo, s)), list(section(hi, s))
            for i, ((a, b), (c, d)) in enumerate(
                zip(pairwise(lower), pairwise(upper), strict=True)
            ):
                pts = list(dict.fromkeys((a, b, d, c)))
                if len(pts) < 3:
                    continue
                if i == 0:
                    if 0.46 <= y < 1.06:
                        continue
                    if 2.08 <= y < 3.06:
                        glass(m, "wind", pts)
                        continue
                    col = (
                        "skirt"
                        if y < 0.46
                        else "pearl"
                        if y < 1.986
                        else "carbon"
                        if y < 3.16
                        else "rimlight"
                        if y < 3.375
                        else "silver"
                    )
                elif i == 1:
                    col = (
                        "rim"
                        if y < 1.06
                        else "pearl"
                        if y < 1.93
                        else "gasket"
                        if y < 3.16
                        else "rimlight"
                        if y < 3.375
                        else "silver"
                    )
                elif y < 1.06:
                    col = "skirt" if y < 0.46 else "rim"
                elif i == 11:
                    col = "navy" if y < 1.19 else "pearl"
                elif y < 1.986:
                    col = "carbon" if i < 7 else "pearl"
                elif y >= 3.25:
                    col = "silver" if y >= 3.375 else "rim"
                else:
                    col = (
                        "green"
                        if y < 2.83 or y >= 3.04 or i < 10
                        else "pine"
                        if y < 2.94
                        else "yellow"
                    )
                m.face(col, *pts, reverse=s < 0)
        for station, up in ((stations[0], False), (stations[-1], True)):
            ring = list(dict.fromkeys(section(station, s)))
            pivot = (JOIN, station[0], 0)
            for a, b in pairwise(ring):
                m.face("alloy" if up else "skirt", pivot, a, b, reverse=(s > 0) == up)
    # Dark trapezoidal destination surround above the windscreen.
    for y, h, w, v, col in (
        (3.097, 3.138, 0.787, 0.762, "gasket"),
        (3.138, 3.385, 0.762, 0.635, "screen"),
        (3.385, 3.412, 0.635, 0.607, "gasket"),
    ):
        m.face(
            col,
            (rake(y) - 0.02, y, -w),
            (rake(y) - 0.02, y, w),
            (rake(h) - 0.02, h, v),
            (rake(h) - 0.02, h, -v),
        )
    m.face(
        "led",
        *(
            (rake(y) - 0.035, y, z)
            for y, z in ((3.15, -0.583), (3.15, 0.583), (3.37, 0.522), (3.37, -0.522))
        ),
    )


def wiper(m, s):
    for start, end, w in (
        ((0.74, 2.065), (0.44, 2.295), 0.024),
        ((0.82, 2.199), (0.046, 2.351), 0.019),
    ):
        (z, y), (v, h) = start, end
        m.face(
            "rubber",
            *(
                (rake(t) - 0.035, t, s * q)
                for q, t in ((z, y - w), (v, h - w), (v, h + w), (z, y + w))
            ),
            reverse=s < 0,
        )
    m.cylinder(
        "steel",
        rake(2.075) - 0.029,
        2.075,
        0.74 * s,
        0.042,
        0.039,
        steps=12,
        longitudinal=True,
    )


def nose(m):
    skin(m)
    badge(m, 0.373, 1.38)
    m.face(
        "fleet",
        (0.358, 1.068, -0.32),
        (0.358, 1.068, 0.32),
        (0.358, 1.218, 0.32),
        (0.358, 1.218, -0.32),
    )
    m.box("silver", 0.366, 1.799, 0, 0.021, 0.192, 0.56)
    m.box("pearl", 0.353, 1.799, 0, 0.013, 0.165, 0.535)
    for s in SIDES:
        wiper(m, s)
        for y, col in ((1.79, "lamp"), (1.443, "mask")):
            for radius, x, paint in (
                (0.175, 0.404, "rubber"),
                (0.127, 0.33, "steel"),
                (0.102, 0.301, col),
            ):
                m.group = (
                    f"HEADLIGHT_{1 if s < 0 else 2}_0xFFF4DE"
                    if paint == "lamp"
                    else "SHELL_1"
                )
                m.cylinder(
                    paint, x, y, 1.094 * s, radius, 0.107, steps=20, longitudinal=True
                )
        m.group = "SHELL_1"
        m.box("rubber", 0.321, 1.164, 1.095 * s, 0.113, 0.151, 0.282)
        m.box("tail", 0.258, 1.164, 1.095 * s, 0.018, 0.076, 0.181)
        for i in range(4):
            m.box("steel", 0.348, 0.882 + i * 0.059, s * 0.755, 0.071, 0.034, 0.212)
        m.box("dark", 0.342, 0.698, 1.12 * s, 0.153, 0.237, 0.135)
        m.cylinder("alloy", 0.236, 0.653, s * 1.12, 0.067, 0.097, longitudinal=True)
        m.cylinder("iron", 1.94, 3.819, s * 0.91, 0.092, 0.161, True)
        m.cylinder("rubber", 1.94, 3.929, s * 0.91, 0.046, 0.067, True)
        # Heavy cable hangs in a U under the open coupling hatch.
        previous = []
        for i in range(10):
            t = i * pi / 9
            z = s * (0.396 + 0.247 * cos(t))
            y = 0.685 - 0.255 * sin(t)
            ring = [
                (
                    0.252 + 0.032 * cos(j * pi / 4),
                    y + 0.032 * sin(j * pi / 4) * sin(t),
                    z - s * 0.032 * sin(j * pi / 4) * cos(t),
                )
                for j in range(8)
            ]
            if i:
                m.join("carbon", previous, ring, reverse=s > 0)
            previous = ring
    m.box("dark", 0.624, 0.755, 0, 0.24, 0.631, 1.36)
    m.box("iron", 0.412, 0.812, 0, 0.663, 0.191, 0.236)
    m.box("rubber", 0.128, 0.799, 0, 0.256, 0.257, 0.384)
    m.box("steel", 0.077, 0.847, 0, 0.147, 0.104, 0.165)
    m.cylinder("iron", 0.07, 0.717, 0.442, 0.097, 0.108, longitudinal=True)
    m.box("pearl", 1.868, 3.762, 0, 0.78, 0.104, 0.757)
