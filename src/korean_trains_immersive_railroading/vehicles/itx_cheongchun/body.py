"""Stainless shell with rounded recessed panes and a low central floor."""

from korean_trains_immersive_railroading.geometry.mesh import SIDES
from korean_trains_immersive_railroading.geometry.voxel import Grid
from korean_trains_immersive_railroading.parts.coach import sign
from korean_trains_immersive_railroading.parts.itx import end, glass
from korean_trains_immersive_railroading.parts.itx_gear import hvac, truck, underframe
from korean_trains_immersive_railroading.parts.pantograph import pantograph

from .interior import inside
from .layout import PITCH, deck_windows
from .mark import badge
from .nose import JOIN, nose

N = 32
WIDTH = 1.56
STEP = WIDTH / 50


def paint(c, x, j):
    if j < 31:
        return "steel" if j >= 29 else "skirt"
    if j < 34:
        return "pearl"
    if j < 38:
        return "navy"
    if j < 41:
        return "silver"
    if c.bilevel:
        # The bright green ribbon narrows into two points by the stairs.
        t = min(x, c.length - x)
        if 90 <= j < 99 or 99 <= j < 101 and t < 3:
            return "green"
        if t > 3 and 82 <= j < 89 and j >= 88 - min(6, int((t - 3) * 2)):
            return "pine"
        if j >= 127:
            return "rim"
    else:
        if 92 <= j < 103:
            return "green"
        if 89 <= j < 92:
            return "pine"
        if 104 <= j < 106:
            return "rimlight"
    return "pearl" if j >= 65 else "nickel"


def window(g, m, x, s, base, height, width, door=False):
    dx = round(width * N / 2)
    x0 = round(N * x)
    r = 4 if width >= 0.68 else 3

    def cell(i, j, col):
        g.fill(col, i, i + 1, j, j + 1, *((46, 50) if s > 0 else (-50, -46)))

    for i in range(-dx - 2, dx + 2):
        for j in range(base - 2, base + height + 2):
            u = max(0, abs(i + 0.5) - dx + r)
            v = max(0, abs(j + 0.5 - base - height / 2) - height / 2 + r)
            if u * u + v * v <= r * r:
                cell(x0 + i, j, None)
            elif u * u + v * v <= (r + 1.6) ** 2:
                cell(x0 + i, j, "gasket" if not door else "carbon")
    z = 1.495 * s
    l, b = (x0 - dx - 1) / N, (base - 1) / N
    a, t = (x0 + dx + 1) / N, (base + height + 1) / N
    glass(m, "pane", [(l, b, z), (a, b, z), (a, t, z), (l, t, z)])


def entrance(g, m, s, x, crew=False):
    z = s * WIDTH
    radius = 13 if crew else 18
    for i in range(-radius, radius):
        for j in range(37, 105):
            edge = i in (-radius, radius - 1) or j in (37, 104)
            col = "carbon" if edge else "rim" if crew or j < 61 else "pearl"
            if not edge and 40 <= j <= 43 and not crew:
                col = "orange"
            if not edge and j == 103:
                col = "steel"
            u = round(x * N) + i
            g.fill(col, u, u + 1, j, j + 1, *((46, 50) if s > 0 else (-50, -46)))
    window(g, m, x, s, 64, 25, 0.49 if crew else 0.62, True)
    m.box("steel", x, 3.301, z, 2 * radius / N + 0.119, 0.056, 0.115)
    m.box("silver", x, 3.326, z, 2 * radius / N + 0.124, 0.015, 0.12)
    m.box("iron", x, 1.135, z, 0.99, 0.116, 0.16)
    m.box("yellow", x, 1.196, s * 1.427, 0.966, 0.016, 0.072)
    for d in SIDES:
        m.box(
            "chrome",
            x + d * (radius / N - 0.076),
            2.089,
            1.389 * s,
            0.033,
            1.312,
            0.032,
        )
        m.box("iron", x + d * 0.409, 0.847, s * 1.413, 0.074, 0.542, 0.088)
    for y in (0.609, 0.864, 1.076):
        m.box("steel", x, y, z * 0.95, 0.81, 0.046, 0.247)
        m.box("nickel", x, y + 0.024, z * 1.022, 0.79, 0.021, 0.054)
    if crew:
        m.box("iron", x + 0.28, 1.884, s * 1.578, 0.052, 0.233, 0.034)
        m.box("chrome", x + 0.28, 1.9, s * 1.601, 0.033, 0.175, 0.038)


def side(m, c, s, a, b):
    g = Grid(N)
    top = 135 if c.bilevel else 108
    for i in range(round(a * N), round(b * N)):
        x = (i + 0.5) / N
        bottom = 9 if c.bilevel and 5.49 <= x <= 14.51 else 31
        for j in range(bottom, top):
            g.fill(
                paint(c, x, j), i, i + 1, j, j + 1, *((46, 50) if s > 0 else (-50, -46))
            )
    if c.bilevel:
        for x, width in deck_windows(s):
            for base in (35, 101):
                window(g, m, x, s, base, 24, width)
        for x in (1.126, 18.874):
            window(g, m, x, s, 63, 25, 0.655)
        for d in SIDES:
            for i in range(10):
                m.box(
                    "steel",
                    10 + d * (4.56 + i * 0.082),
                    0.334 + i * 0.067,
                    1.38 * s,
                    0.083,
                    0.123,
                    0.272,
                )
            for i in range(7):
                m.box(
                    "iron",
                    10 + d * 6.8,
                    3.586 + 0.046 * i,
                    1.565 * s,
                    1.062,
                    0.022,
                    0.024,
                )
            m.box("mist", 10 + d * 5.38, 0.769, s * 1.555, 0.115, 0.403, 0.026)
    else:
        for i in range(c.rows // 2):
            window(g, m, c.center + PITCH * (2 * i + 1 - c.rows / 2), s, 61, 27, 1.601)
        if c.cab:
            window(g, m, 2.906, s, 62, 29, 0.924)
            entrance(g, m, s, 3.969, True)
        for d in (1,) if c.cab else SIDES:
            window(g, m, c.length - 1.115 if d > 0 else 1.115, s, 63, 25, 0.654)
    for x in c.doors:
        entrance(g, m, s, x)
        dx = 1 if x < 10 else -1
        sign(m, "num", x + 0.717 * dx, 2.338, s * 1.564, 0.224, 0.291)
        sign(m, "led", x + 0.951 * dx, 2.699, s * 1.564, 0.666, 0.205)
    g.export(m, "SHELL_1", stretch=(1, 1, STEP * N))
    badge(
        m,
        4.94 if c.bilevel else 5.162 if c.cab else 15.84,
        2.183 if c.bilevel or c.cab else 1.596,
        s,
    )
    sign(m, "serial", c.length - 4.694, 1.345, s * 1.564, 0.662, 0.128)
    if not c.bilevel:
        for j in (41, 56, 58):
            for left, right in ((4.46 if c.cab else 3.12, 16.88), (18.12, b)):
                m.box(
                    "silver",
                    (left + right) / 2,
                    j / N,
                    1.563 * s,
                    right - left,
                    0.016,
                    0.014,
                )


def body(m, c):
    a, b = JOIN if c.cab else 0.25, c.length - 0.25
    if c.cab:
        nose(m)
    else:
        end(m, a, 1)
    end(m, b, -1)
    for s in SIDES:
        side(m, c, s, a, b)
    top = 135 if c.bilevel else 108
    for j, h, w, col in (
        (0, 3, 50, "rim"),
        (3, 3, 49, "silver"),
        (6, 2, 47, "seam"),
        (8, 2, 44, "nickel"),
        (10, 2, 39, "alloy"),
    ):
        scale = 0.5 if c.bilevel else 1
        m.box(
            col,
            (a + b) / 2,
            (top + scale * (j + h / 2)) / N,
            0,
            b - a,
            scale * h / N,
            w * 2 * STEP,
        )
    if c.bilevel:
        for d in SIDES:
            m.box("rim", 10 + d * 9.69, 3.908, 0, 0.13, 0.68, 2.97)
            m.box("alloy", 10 + d * 7.33, 4.408, 0, 3.512, 0.057, 1.802)
            for i in range(14):
                m.box(
                    "steel", 10 + d * (6.38 + i * 0.142), 4.445, 0, 0.062, 0.027, 1.505
                )
    else:
        if c.pan:
            pantograph(m.translated((-14.52 if c.number == 2 else -1.67, 0.15, 0)))
        for x in (
            (10.5, 15.8) if c.number == 2 else (4.2, 9.5) if c.pan else (6.5, 15.1)
        ):
            hvac(m, x)
    inside(m, c)


def gear(m, c):
    motor = c.number in (2, 3, 6, 7)
    for x, e in zip(c.pivots, ("FRONT", "REAR"), strict=True):
        truck(m, x, e, motor)
    m.group = "FRAME_1"
    if not c.bilevel:
        underframe(m, c, motor)
    else:
        m.box("iron", 10, 0.257, 0, 9.18, 0.10, 2.852)
        for d in SIDES:
            m.box("iron", 10 + d * 7.50, 1.058, 0, 4.50, 0.148, 2.731)
            for i in range(7):
                m.box(
                    "steel",
                    10 + d * (4.57 + i * 0.11),
                    0.351 + i * 0.103,
                    0,
                    0.113,
                    0.149,
                    2.78,
                )
    m.group = "SHELL_1"
