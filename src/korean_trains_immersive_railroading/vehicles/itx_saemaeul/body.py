"""Passenger shell, vestibules and markings. Measurements in metres."""

from korean_trains_immersive_railroading.geometry.mesh import SIDES
from korean_trains_immersive_railroading.geometry.voxel import Grid
from korean_trains_immersive_railroading.parts.coach import sign
from korean_trains_immersive_railroading.parts.itx import CAP, ITX, end, glass
from korean_trains_immersive_railroading.parts.itx_interior import saloon
from korean_trains_immersive_railroading.parts.markings import relief

from .nose import JOIN, N, lower, nose, side_paint


def opening(m, x, s, door, w, first):
    # Quarter circles leave straight flats at all four edges of the door light.
    g = Grid(N)
    height = 24 if door else 28
    width = round(w * N)
    radius = 5 if door else 4
    dx = width // 2
    base = 65 if door else 64
    outer = 35 if first else 18 if door else dx + 2
    for i in range(-outer, outer):
        for j in range(32, 108):
            u = abs(i + 0.5)
            v = abs(j + 0.5 - base - height / 2)
            dist = max(0, u - dx + radius) ** 2 + max(0, v - height / 2 + radius) ** 2
            if dist <= radius**2:
                continue
            paint = (
                side_paint(x + (i + 0.5) / N, (j + 0.5) / N, j) if first else lower(j)
            )
            if dist <= (radius + 2) ** 2:
                paint = "gasket"
            if door and (u > 16.8 or j in (32, 33, 104)):
                paint = "carbon"
            elif door and u > 15.9 and j < 104:
                paint = "rimlight"
            inside = 45 if s > 0 else -50
            g.fill(paint, i, i + 1, j, j + 1, inside, inside + 5)
            if paint != "gasket" and 38 <= j < 104:
                inner = 45 if s > 0 else -46
                g.cells[i, j, inner] = "rose" if door and u < 16 else "sand"
    g.export(m, "SHELL_1", (x, 0, 0), stretch=(1, 1, 1.008))
    a, b = (base - 1) / N, (base + height + 1) / N
    z = s * 1.534
    glass(
        m,
        "smoke" if door else "pane",
        [(x + u * (dx + 1) / N, y, z) for u, y in ((-1, a), (1, a), (1, b), (-1, b))],
    )
    if door:
        m.box("band", x, 3.286, s * 1.607, 1.216, 0.041, 0.082)
        m.box("alloy", x, 3.308, s * 1.613, 1.21, 0.015, 0.067)
        for side in SIDES:
            m.box("chrome", x + side * 0.527, 2.055, s * 1.36, 0.031, 1.294, 0.031)
            for y in (1.42, 2.69):
                m.box("steel", x + side * 0.527, y, s * 1.403, 0.048, 0.039, 0.09)
        m.box("yellow", x, 1.21, s * 1.295, 1.107, 0.015, 0.058)
        for y in (0.713, 0.92, 1.052):
            m.box("iron", x, y, s * 1.41, 0.96, 0.055, 0.39)
            m.box("nickel", x, y + 0.024, s * 1.6, 0.939, 0.031, 0.05)
        for d in SIDES:
            m.box("iron", x + d * 0.473, 0.86, 1.498 * s, 0.054, 0.337, 0.09)
        m.box("silver", x - 0.445, 1.402, s * 1.587, 0.059, 0.039, 0.03)
    elif w > 1:
        m.box("alloy", x, 2.434, s * 1.46, 0.031, 0.897, 0.038)
        m.box("rimlight", x, 2.434, s * 1.483, 0.012, 0.9, 0.019)
    return outer / N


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


def side(m, c, s, a, b):
    last = a
    for x, w in sorted([*c.windows(s), (c.door, 0)]):
        margin = opening(m, x, s, w == 0, w or 0.46, c.cab and last == a)
        if last != x - margin:
            flank(m, s, last, x - margin)
        last = x + margin
    flank(m, s, last, b)
    d = -1 if c.cab else 1
    sign(m, "num", c.door - 0.771 * d, 2.178, s * 1.59, 0.273, 0.184)
    m.box("white", c.door - 0.771 * d, 2.041, s * 1.586, 0.272, 0.072, 0.019)
    if c.cab:
        brand(m, 5.884, 1.418, s)
    else:
        brand(m, b - 0.958, 2.315, s)
    at = c.door + 1.06 * d
    sign(m, "led", at, 2.634, s * 1.592, 0.777, 0.202)
    for k, color in enumerate(("scarlet", "scarlet", "jade")):
        m.box(
            color, at - 0.305 * s + k * 0.058 * s, 2.466, s * 1.59, 0.043, 0.059, 0.027
        )
    relief(m, (at, 2.22, s * 1.575), 0.73, "white", side=s)
    sign(m, "serial", 13.7, 1.406, s * 1.59, 0.75, 0.118)
    m.box("chrome", 13.7, 3.221, s * 1.582, 0.431, 0.181, 0.036)
    for i in range(5):
        m.box("steel", 13.7, 3.161 + i * 0.028, s * 1.603, 0.377, 0.014, 0.013)
    for i, col in enumerate(("ruby", "yellow", "lamp")):
        m.box(col, 14.028, 3.16 + i * 0.058, s * 1.6, 0.054, 0.041, 0.04)


def flank(m, s, a, b):
    assert b > a, (a, b)
    start = 32
    for j in range(33, 109):
        if j == 108 or lower(j) != lower(start):
            m.box(
                lower(start),
                (a + b) / 2,
                (j + start) / 64,
                1.49625 * s,
                b - a,
                (j - start) / 32,
                0.1575,
                lining="sand",
            )
            start = j


def body(m, c):
    a, b = JOIN if c.cab else 0.25, c.length - 0.25
    if c.cab:
        nose(m)
    else:
        end(m, a, 1)
    end(m, b, -1)
    for s in SIDES:
        side(m, c, s, a, b)
    for y, h, w, col in [
        (108, 3, 50, "scarlet"),
        (111, 3, 49, "scarlet"),
        (114, 2, 47, "vermilion"),
        (116, 2, 45, "vermilion"),
        (118, 1, 42, "vermilion"),
        (119, 1, 39, "steel"),
    ]:
        m.box(col, (a + b) / 2, (y + h / 2) / N, 0, b - a, h / N, w * 0.063)
    saloon(m, c, b, reverse=c.number == 6, vending=c.number in (3, 4))
