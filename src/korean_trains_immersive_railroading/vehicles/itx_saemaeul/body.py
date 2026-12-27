"""Class 210000 passenger shell and the silver stripes below the windows."""

from korean_trains_immersive_railroading.geometry.mesh import SIDES
from korean_trains_immersive_railroading.parts.coach import sign
from korean_trains_immersive_railroading.parts.itx import CAP, ITX, end
from korean_trains_immersive_railroading.parts.itx_interior import fittings, saloon
from korean_trains_immersive_railroading.parts.itx_shell import (
    EAVES,
    WIDTH,
    panel,
    roof,
    window,
)
from korean_trains_immersive_railroading.parts.markings import relief

from .nose import JOIN, nose


def side(m, c, s, a, b):
    def rect(p, x, u, y, h, lining="sand"):
        panel(m, p, s, (x, u, y, WIDTH), (x, u, h, WIDTH), lining)

    x = c.door
    left, right = x - 0.516, x + 0.516
    # Follow both edges of the diagonal all the way into the straight belt.
    for i in range(14):
        y, h = 1 + i / 16, 1 + (i + 1) / 16
        color = "stripe" if i % 2 else "rib"
        start = a
        if c.cab:
            p, q = 6.70 + i * 0.072, 6.70 + (i + 1) * 0.072
            start = 8.1
            panel(m, "band", s, (a, p, y, WIDTH), (a, q, h, WIDTH))
            panel(m, "chalk", s, (p, p + 0.252, y, WIDTH), (q, q + 0.252, h, WIDTH))
            panel(
                m, color, s, (p + 0.252, start, y, WIDTH), (q + 0.252, start, h, WIDTH)
            )
        rect(color, start, left, y, h)
        rect(color, left, right, y, h, "rose")
        rect(color, right, b, y, h)
    if c.cab:
        panel(m, "band", s, (a, 7.708, 1.875, WIDTH), (a, 7.78, 1.945, WIDTH))
        panel(m, "chalk", s, (7.708, left, 1.875, WIDTH), (7.78, left, 1.945, WIDTH))
    else:
        rect("chalk", a, left, 1.875, 1.945)
    rect("chalk", left, right, 1.875, 1.945, "rose")
    rect("chalk", right, b, 1.875, 1.945)
    for lo, hi in ((a, left), (right, b)):
        rect("band", lo, hi, 1.945, 2.025)
        last = lo
        for cx, w in c.windows(s):
            if lo < cx < hi:
                assert last < cx - w / 2 and cx + w / 2 < hi
                rect("band", last, cx - w / 2, 2.025, 2.835)
                window(m, s, cx, 2.43, w / 2, 0.405, 0.117, paint="band")
                last = cx + w / 2
        rect("band", last, hi, 2.025, 2.835)
        rect("band", lo, hi, 2.835, 2.95)
        rect("scarlet", lo, hi, 2.95, EAVES)
    rect("band", left, right, 1.945, 2.025, "rose")
    for lo, hi in ((left, x - 0.235), (x + 0.235, right)):
        rect("band", lo, hi, 2.025, 2.835, "rose")
    window(
        m, s, x, 2.43, 0.235, 0.405, 0.145, paint="band", tint="smoke", lining="rose"
    )
    rect("band", left, right, 2.835, 2.95, "rose")
    rect("scarlet", left, right, 2.95, EAVES, "rose")
    for u in (left, right):
        m.box("gasket", u, 2.136, s * 1.58, 0.033, 2.273, 0.022)
    m.box("carbon", x, 3.275, s * 1.592, 1.062, 0.047, 0.051)
    m.box("nickel", x, 3.305, s * 1.594, 1.15, 0.017, 0.054)
    m.box("yellow", x, 1.21, s * 1.295, 1.02, 0.015, 0.058)
    for y in (0.713, 0.92, 1.054):
        m.box("iron", x, y, s * 1.41, 0.96, 0.055, 0.39)
        m.box("nickel", x, y + 0.024, s * 1.6, 0.939, 0.031, 0.05)
    for u in (x - 0.473, x + 0.473):
        m.box("iron", u, 0.86, s * 1.498, 0.054, 0.337, 0.09)
    m.box("steel", x - 0.445, 1.402, s * 1.59, 0.059, 0.05, 0.03)

    d = -1 if c.cab else 1
    sign(m, "num", x - 0.771 * d, 2.15, s * 1.59, 0.273, 0.184)
    m.box("white", x - 0.771 * d, 2.021, s * 1.586, 0.272, 0.072, 0.019)
    if c.cab:
        brand(m, 5.81, 1.42, s)
    else:
        brand(m, b - 0.958, 2.315, s)
    # Service bays can carry a high display. On windowed bays the display
    # sits below the belt, leaving even the narrow window completely clear.
    at = x + 1.17 * d
    y = 2.56 if c.number in (1, 3, 6) else 1.543
    sign(m, "led", at, y, s * 1.591, 0.738, 0.273)
    if c.number in (1, 3, 6):
        relief(m, (at, 2.196, s * 1.575), 0.728, "white", side=s)
    sign(m, "serial", 13.7, 1.406, s * 1.59, 0.75, 0.118)
    m.box("chrome", 13.7, 3.221, s * 1.582, 0.431, 0.181, 0.036)
    for i in range(5):
        m.box("steel", 13.7, 3.161 + i * 0.028, s * 1.603, 0.417, 0.014, 0.021)
    for i, col in enumerate(("ruby", "yellow", "lamp")):
        m.box(col, 14.028, 3.16 + i * 0.058, s * 1.6, 0.054, 0.041, 0.04)


def body(m, c):
    a, b = JOIN if c.cab else 0.25, c.length - 0.25
    if c.cab:
        nose(m)
    else:
        end(m, a, 1)
    end(m, b, -1)
    for s in SIDES:
        side(m, c, s, a, b)
    roof(m, a, b, cab=c.cab)
    saloon(m, c, b, reverse=c.number == 6, vending=c.number in (3, 4))
    fittings(m, c, a, b, reverse=c.number == 6)
    # The two saloon displays sit above the end doors.
    for x, d in ((c.start - 0.465, 1), (c.start + (c.rows - 1) * 0.98 + 0.463, -1)):
        m.box("ink", x, 2.965, 0, 0.06, 0.354, 0.646)
        u = x + 0.033 * d
        m.face(
            "route",
            (u, 2.84, 0.29 * d),
            (u, 2.84, -0.29 * d),
            (u, 3.088, -0.29 * d),
            (u, 3.088, 0.29 * d),
        )
        m.box("mask", x, 2.97, -0.533 * d, 0.055, 0.156, 0.323)
        for i, col in enumerate(("lamp", "jade", "ruby")):
            m.box(col, u, 2.97, (-0.641 + i * 0.102) * d, 0.012, 0.085, 0.058)


# The red cap takes the place of the dot on the i. The t flows into the x.
# Draw both scripts on one grid, including the spaces inside ㅁ, ㅇ and ㄹ.
SAEMAEUL = (
    "...##...##.##  ........##..  ..#######..",
    "...##...##.##  #######.##..  .#########.",
    "...##...##.##  #######.##..  .##.....##.",
    "...##...##.##  ##...##.##..  .#########.",
    "...##...##.##  ##...##.##..  ..#######..",
    "..####..#####  ##...##.####  ...........",
    "..####..#####  ##...##.####  ###########",
    ".##..##.##.##  ##...##.##..  ...........",
    ".##..##.##.##  #######.##..  .#########.",
    "##...##.##.##  #######.##..  ........##.",
    "##...##.##.##  ........##..  .#########.",
    "........##.##  ........##..  .##........",
    "........##.##  ........##..  .#########.",
)


def brand(m, x, y, s):
    # Keep the silver strokes and tapered cap flush against the 3.15 m shell.
    pitch = 0.018
    for rows, paint, dx, dy in (
        (CAP, "scarlet", 1, 16),
        (ITX, "nickel", 0, 0),
        (SAEMAEUL, "nickel", 42, 0),
    ):
        tilted = [
            "." * ((len(rows) - 1 - i) // 4) + line for i, line in enumerate(rows)
        ]
        cols = max(map(len, tilted))
        relief(
            m,
            (
                x + s * (dx + cols / 2 - 42) * pitch,
                y + (dy + len(rows) / 2 - 8) * pitch,
                s * 1.575,
            ),
            cols * pitch,
            paint,
            side=s,
            rows=tuple(line.ljust(cols, ".") for line in tilted),
        )
