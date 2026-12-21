"""KTX-I power car. Measurements in metres from the tip, Grid in ~31 mm steps."""

import math
from itertools import pairwise

from korean_trains_immersive_railroading.geometry.mesh import SIDES
from korean_trains_immersive_railroading.geometry.voxel import Grid
from korean_trains_immersive_railroading.parts.coach import sign
from korean_trains_immersive_railroading.parts.markings import relief

LENGTH = 22.607
HALF = LENGTH / 2
W = 1.407
DX = LENGTH / 724
DZ = W / 45
PIVOTS = (5.5, 19.5)

# Side elevation and plan stations, measured from the coupler fairing.
# Distance, crown height, widest half section, drop to shoulder.
SECTIONS = (
    (0, 1.06, 0.30, 0.08),
    (0.09, 1.22, 0.58, 0.18),
    (0.30, 1.45, 0.81, 0.30),
    (0.66, 1.67, 1.015, 0.47),
    (1.10, 1.91, 1.141, 0.54),
    (1.75, 2.225, 1.264, 0.54),
    (2.38, 2.46, 1.345, 0.43),
    (3.14, 2.69, 1.394, 0.29),
    (3.45, 2.76, W, 0.24),
    (4.63, 3.517, W, 0.29),
    (5.33, 3.774, W, 0.38),
    (6.25, 3.943, W, 0.41),
    (7.30, 4.0, W, 0.44),
    (8, 4.0, W, 0.44),
)


def section(x):
    for a, b in pairwise(SECTIONS):
        if x <= b[0]:
            t = (x - a[0]) / (b[0] - a[0])
            return tuple(v + t * (u - v) for v, u in zip(a[1:], b[1:]))
    raise ValueError(x)


def skin(i, j):
    x, z = (i + 0.5) * DX, (j + 0.5) * DZ
    crown, width, roll = section(x)
    f = z / width
    # Round the plan and the top corners independently. Near the driver's
    # windows the central roof becomes nearly flat across the two panes.
    y = (
        crown
        - roll * (1 - math.sqrt(max(0, 1 - f * f)))
        - max(0, f - 0.74) ** 2 * max(0, min(1, x - 2.3)) * 5.6
    )
    top = round(32 * y)
    return top


def prow(g):
    for i in range(240):
        x = (i + 0.5) * DX
        _, width, _ = section(x)
        for j in range(round(width / DZ)):
            f = (j + 0.5) * DZ / width
            top = skin(i, j)
            base = round(32 * (0.34 + 0.62 * max(0, 1 - x / 1.62) ** 2 + 0.115 * f**4))
            if x > 2.94:
                base = max(base, round(32 * (0.34 + min(0.60, (x - 2.94) * 0.75))))
            if top <= base:
                continue
            # Navy waist, then the blue dart tapering into the nose grille.
            for y in range(base, top):
                if 106 <= i and 53 <= y < 115 and j < 37:
                    continue
                if y < 30:
                    color = "skirt" if y > 15 else "keel"
                elif y < 34:
                    color = "blue"
                elif y < 38:
                    color = "silver"
                else:
                    color = "white"
                if i >= 165 and y >= round(96 + 5 * min(1, (i - 165) / 14)):
                    color = "roof"
                if i >= 165 and y in range(
                    93 + min(5, (i - 165) // 3), 96 + min(5, (i - 165) // 3)
                ):
                    color = "blue"
                if i < 165 and y >= 85:
                    color = "mask" if y < 109 else "roof"
                if (
                    i < 165
                    and y >= 65
                    and y < 85
                    and j < 8 + (i - 51) * 0.57
                    and y >= top - 6
                    and (j < 36 or y >= 72 + (i - 88) * 0.37)
                    and i >= 51
                ):
                    color = "blue"
                if 94 <= i < 165 and 83 <= y < 85:
                    color = "blue"
                if i == 40 and j == 0 and y < 52:
                    color = "edge"
                if j == 0 and y == top - 1 and 24 < i < 36:
                    color = "edge"
                if i < 97 and (
                    i == round(31 + 8 * f**2)
                    and y < 51
                    or y == 51
                    and i < 32 + 10 * f**2
                ):
                    color = "edge"
                if 35 <= i < 54 and j < 9 and y == top - 1:
                    color = "steel" if j % 2 else "shade"
                if i in (83, 157) and j >= 40 and 34 <= y < 82:
                    color = "shade"
                for k in (-j - 1, j):
                    g.cells[i, y, k] = color
    # Almond-shaped recessed lamp surrounds wrapping around the shoulders.
    for j in range(9, 36):
        u = (j - 9) / 26
        mid = 44 + 19 * u
        radius = 1 + 12 * math.sqrt(max(0, 1 - (2 * u - 1) ** 2))
        for i in range(round(mid - radius), round(mid + radius) + 1):
            h = skin(i, j)
            c = "edge" if abs(i - mid) > radius - 1.4 or j in (9, 35) else "rubber"
            if abs(i - mid) < radius - 3 and 10 < j < 34:
                c = "lens" if i < mid else "ink"
            g.pair(c, i, i + 1, h - 2, h, j, j + 1)
    # The lower fairing is divided from the forward truck opening.
    g.fill(None, 113, 217, 0, 30, -45, 45)
    # Windscreen posts follow the rake independently of the nose. Tie the
    # upper edge into the roof instead of extending the ceiling through it.
    g.fill(None, 100, 165, 85, 115, -45, 45)
    for y in range(85, 115):
        front = round(106 + (y - 85) * 1.50)
        edge = 43 - (y - 85) // 5
        jamb = min(163, front + 16)
        g.pair("mask", front, front + 5, y, y + 1, 0, 34)
        if 88 <= y < 110:
            g.pair(None, front, front + 5, y, y + 1, 2, 31)
            g.pair("rubber", front, front + 4, y, y + 1, 0, 2)
            g.pair("rubber", front, front + 5, y, y + 1, 31, 33)
        g.pair("mask", front + 2, jamb, y, y + 1, 33, edge - 1)
        g.pair("mask", jamb, 165, y, y + 1, 37, edge)
        g.pair("mask", jamb - 3, jamb + 1, y, y + 1, 36, edge)
        if 88 <= y < 106:
            g.pair(None, jamb, 161, y, y + 1, 36, 45)
        if y >= 108:
            g.pair("roof", front + 4, 165, y, y + 1, 34, 38)
        if y >= 110:
            g.fill("mask", front + 4, 165, y, y + 1, -37, 37)
    # Keep the lower sill in front of the instruments. Fill the joint
    # between the header and the first complete roof cross section.
    for y in range(115, 121):
        start = 151 + (y - 115) * 3
        g.fill("roof", start, 171, y, y + 1, y - 151, 151 - y)
    # Side access hatch on the taper. Keep door edge and numerals readable.
    for i in range(89, 122):
        lo = 40 + max(0, 94 - i, i - 116)
        hi = 73 - max(0, 109 - i) // 2 - max(0, i - 116)
        for y in range(lo, hi):
            edge = i in (89, 121) or y in (lo, hi - 1)
            g.pair("edge" if edge else "white", i, i + 1, y, y + 1, 43, 45)


def windows(m):
    def pane(a, b, c, d):
        for flip in (True, False):
            m.face("glass", a, b, c, d, reverse=flip)

    m.group = "SHELL_2_ALPHA"
    for s in SIDES:
        # Clear raked windscreens are single planes behind the stepped rubber lip.
        pane(
            (3.515, 2.74, s * 0.057),
            (3.515, 2.74, s * 0.988),
            (4.59, 3.45, s * 0.988),
            (4.59, 3.45, s * 0.057),
        )
        pane(
            (3.90, 2.74, s * 1.18),
            (5.09, 2.74, s * 1.18),
            (5.09, 3.34, s * 1.18),
            (4.68, 3.34, s * 1.18),
        )
    m.group = "SHELL_1"
    for s in SIDES:
        # Wiper pivots and arms against the bottom of the glass.
        m.cylinder("steel", 3.37, 2.803, s * 0.85, 0.047, 0.08, True, 10)
        m.box("rubber", 3.435, 2.80, s * 0.552, 0.049, 0.036, 0.746)
        m.box("mask", 3.461, 2.818, s * 0.423, 0.03, 0.046, 0.627)
        m.box("steel", 3.448, 2.798, s * 0.777, 0.055, 0.066, 0.060)
        for j, r in ((16, 0.090), (24, 0.066), (30, 0.045)):
            i = round(44 + 19 * (j - 9) / 26)
            x, z = i * DX, s * j * DZ
            y = skin(i, j) / 32 - 0.014
            m.group = "SHELL_1"
            m.cylinder("ink", x, y, z, r + 0.021, 0.137, steps=12, longitudinal=True)
            m.cylinder("chrome", x - 0.058, y, z, r, 0.049, steps=12, longitudinal=True)
            if j == 16:
                m.group = f"HEADLIGHT_{1 if s < 0 else 2}_0xFFF4DE"
            m.cylinder(
                {16: "lamp", 24: "ruby", 30: "ice"}[j],
                x - 0.085,
                y,
                z,
                r * 0.78,
                0.04,
                steps=12,
                longitudinal=True,
            )
            m.group = "SHELL_1"
            m.box("white", x - 0.108, y + r * 0.28, z, 0.012, 0.024, r * 0.65)


def shell(m):
    g = Grid(32)
    prow(g)
    # Upper shoulders and recessed intake belt continue the cab roof.
    for lo, hi, inner, outer, color in (
        (30, 34, 0, 45, "blue"),
        (34, 38, 42, 45, "silver"),
        (38, 98, 42, 45, "white"),
        (98, 101, 42, 45, "blue"),
        (101, 105, 39, 44, "roof"),
        (105, 111, 38, 43, "roof"),
        (111, 116, 37, 42, "roof"),
        (116, 121, 35, 40, "roof"),
        (121, 125, 32, 38, "roof"),
        (125, 127, 25, 35, "roof"),
        (127, 128, 0, 28, "roof"),
    ):
        g.pair(color, 240, 718, lo, hi, inner, outer)
    # Roof well for the folded pantograph.
    g.fill(None, 481, 691, 113, 129, -37, 37)
    g.fill("shadow", 480, 692, 112, 114, -38, 38)
    g.fill("edge", 481, 691, 114, 115, -34, 34)
    g.fill("shade", 717, 719, 30, 119, -39, 39)
    g.pair("shade", 717, 719, 30, 104, 39, 44)
    g.pair("roof", 717, 719, 104, 115, 39, 42)
    g.fill("roof", 717, 719, 119, 124, -37, 37)
    g.fill("roof", 717, 719, 124, 127, -33, 33)
    # Cabin steps and mechanical access.
    for i in range(189, 215):
        cutoff = 94 - min(8, max(0, abs(i - 202) - 5))
        g.pair("edge", i, i + 1, 36, cutoff + 2, 44, 46)
        if 189 < i < 214:
            g.pair("pearl", i, i + 1, 38, cutoff, 44, 46)
    for x in (188, 215):
        g.pair("steel", x, x + 1, 42, 75, 46, 47)
        for y in (42, 73):
            g.pair("ink", x - 1, x + 2, y, y + 2, 44, 47)
    g.pair("steel", 193, 212, 35, 38, 44, 47)
    g.pair("iron", 192, 194, 45, 51, 46, 47)
    for y in (22, 27):
        g.pair("steel", 193, 211, y, y + 1, 40, 45)
    for x in (193, 209):
        g.pair("iron", x, x + 2, 22, 31, 40, 41)
    # Tame the bright steps on the sloping fairing under IR's directional light.
    g.export(
        m,
        "SHELL_1",
        top_paint={"white": "mist", "blue": "navy"},
        stretch=(DX * 32, 1, DZ * 32),
    )
    windows(m)
    m.group = "FRAME_1"
    m.box("shadow", 12.95, 1.014, 0, 18.94, 0.166, 2.59)
    m.box("keel", 13, 0.852, 0, 18.87, 0.213, 1.087)
    m.box("iron", 22.31, 0.89, 0, 0.454, 0.19, 0.336)
    m.box("dark", LENGTH - 0.08, 0.875, 0, 0.16, 0.223, 0.29)
    for s in SIDES:
        m.box("skirt", 12.318, 0.665, s * 1.283, 7.986, 0.553, 0.109)
        for i in range(5):
            x = 9.13 + i * 1.594
            m.box("keel", x, 0.634, s * 1.342, 1.545, 0.442, 0.043)
            m.box("iron", x, 0.635, s * 1.367, 1.447, 0.334, 0.017)
            for j in range(4):
                m.box("skirt", x, 0.527 + j * 0.068, s * 1.382, 1.324, 0.027, 0.02)
        m.box("skirt", 22.0, 0.67, s * 1.25, 0.75, 0.52, 0.15)
        m.box("iron", 22.422, 0.902, s * 0.839, 0.207, 0.164, 0.189)
        m.box("rubber", 22.523, 0.902, s * 0.839, 0.114, 0.257, 0.38)
        for i in range(4):
            m.box(
                "ink" if i % 2 else "skirt",
                22.447 + i * 0.033,
                2.333,
                s * 0.661,
                0.033,
                2.28,
                0.19 if i % 2 else 0.14,
            )
    for y in (1.22, 3.428):
        m.box("skirt", 22.49, y, 0, 0.21, 0.102, 1.466)
    m.box("steel", 22.471, 2.318, 0, 0.084, 2.14, 1.141)
    m.group = "ENGINE_BLOCK"
    m.box("steel", 10.76, 1.169, 0, 3.94, 0.892, 2.24)
    m.group = "FUEL_TANK"
    m.box("iron", 14.672, 0.834, 0, 3.02, 0.721, 2.36)
    m.group = "SHELL_1"
    for s in SIDES:
        # Continuous corrugated side panels and dark upper cooling louvers.
        m.box("edge", 14.41, 2.083, s * 1.41, 15.14, 1.094, 0.021)
        m.box("shade", 14.41, 2.083, s * 1.423, 15.06, 1.04, 0.011)
        for i in range(121):
            m.box("silver", 6.927 + 0.1246 * i, 2.084, s * 1.431, 0.087, 1.002, 0.009)
        for i in range(11):
            m.box("chrome", 6.94 + i * 1.498, 2.084, s * 1.437, 0.025, 1.057, 0.033)
        for y in (1.536, 2.63):
            m.box("chrome", 14.41, y, s * 1.426, 15.148, 0.041, 0.034)
        for i in range(11):
            x = 7.437 + i * 0.704
            for j in range(8):
                z = (1.387 - 0.032 * j) * s
                y = 3.24 + j * 0.08
                m.box("ink", x, y, z, 0.696, 0.092, 0.068)
                m.box("iron", x, y + 0.021, z + 0.042 * s, 0.627, 0.019, 0.041)
                m.box("chrome", x - 0.338, y, z + 0.032 * s, 0.038, 0.09, 0.076)
        # KTX emblem in two colours, cut into small raised tiles.
        logo(m, s)
        relief(m, (21.28, 1.311, s * 1.408), 1.176, "navy", side=s)
        for lab, x, y, w, h in (
            ("unit", 3.299, 1.69, 0.596, 0.235),
            ("serial", 4.171, 1.0, 0.523, 0.074),
            ("flag", 20.92, 2.839, 1.94, 0.374),
        ):
            sign(m, lab, x, y, s * (1.413 if lab != "unit" else 1.415), w, h)
        for x, y in ((2.907, 1.60), (3.902, 1.821), (5.64, 1.627)):
            m.box("steel", x, y, s * 1.417, 0.06, 0.147, 0.023)
            m.box("edge", x, y, s * 1.43, 0.027, 0.065, 0.015)
        for j in range(3):
            m.box("silver", 5.476, 1.422 + j * 0.175, s * 1.415, 0.18, 0.105, 0.014)
            m.box("ink", 5.476, 1.422 + j * 0.175, s * 1.425, 0.127, 0.032, 0.014)


def logo(m, s):
    g = Grid(44)
    for v in range(17):
        k = v // 6
        for a, b in (
            (0, 4),
            (16, 20),
            (24 + v // 2, 28 + v // 2),
            (32 - v // 2, 36 - v // 2),
        ):
            g.fill("navy", a + k, b + k, v, v + 1, 0, 1)
        a = 4 + abs(v - 8) * 4 // 5
        g.fill("navy", a + k - 2, a + k + 3, v, v + 1, 0, 1)
    g.fill("navy", 13, 28, 13, 17, 0, 1)
    for j in range(32):
        x = 24 + j
        y = round(1.46 * j - 0.022 * j * j)
        g.fill("red", x, x + 1, y, y + max(1, 5 - j // 7), 0, 1)
    for (i, j, _), color in list(g.cells.items()):
        if s < 0:
            del g.cells[i, j, 0]
            g.cells[-i - 1, j, -1] = color
    g.export(m, "SHELL_1", (4.731 - s * 0.414, 1.934, s * 1.408), stretch=(1, 1, 0.55))
    # The small inscription directly below the KTX emblem uses the same shallow relief.
    korea = (
        "..##...##. .#######.  .#######.  ...###...  ..##...##  .#######.",
        "######.##. .#######.  .#######.  ...###...  ######.##  .#######.",
        ".####..##. ......##.  ......##.  ..##.##..  ..##...##  .##......",
        "##..##.### ......##.  ......##.  .##...##.  .####.###  .##......",
        ".####..##. #########  ...##.##.  ##.....##  ##..##.##  .#######.",
        ".......##. ...##....  ...##.##.  ...##....  .......##  .#######.",
        ".##....... .#######.  ...##....  #########  .########  ...##....",
        ".##....... .#######.  ...##....  .........  .......##  ...##....",
        ".##....... ......##.  ...##....  .#######.  .########  ...##....",
        ".########. ......##.  #########  ......##.  .##......  #########",
        ".########. ......##.  #########  ......##.  .########  #########",
    )
    relief(m, (4.741, 1.832, s * 1.409), 1.025, "skirt", side=s, rows=korea)


def roof_seams(m):
    m.group = "SHELL_1"
    for x in (8, 9.5, 11, 12.5, 14):
        m.box("seam", x, 4.009, 0, 0.043, 0.023, 1.816)


def trucks(m):
    for end, x in zip(("FRONT", "REAR"), PIVOTS):
        group = "BOGEY_" + end
        m.group = group
        m.box("iron", x, 0.546, 0, 0.691, 0.29, 1.996)
        for s in SIDES:
            m.box("skirt", x, 0.541, s * 1.017, 2.71, 0.332, 0.245)
            m.box("steel", x, 0.66, s * 1.154, 2.183, 0.083, 0.045)
            m.box("iron", x, 0.371, s * 1.094, 1.295, 0.155, 0.204)
            m.cylinder("bronze", x, 0.443, s * 1.198, 0.107, 2.088, longitudinal=True)
            for d in SIDES:
                m.cylinder(
                    "steel",
                    x + d * 0.92,
                    0.443,
                    s * 1.198,
                    0.121,
                    0.098,
                    longitudinal=True,
                )
                a = x + d * 1.5
                m.box("steel", a, 0.46, s * 1.081, 0.398, 0.265, 0.251)
                m.box(
                    "iron",
                    a - d * 0.35,
                    0.598,
                    s * 1.128,
                    0.452,
                    0.157,
                    0.159,
                    d * 0.133,
                )
                m.cylinder("ink", a, 0.46, s * 1.21, 0.168, 0.093)
                m.cylinder("dust", a, 0.46, s * 1.26, 0.139, 0.054)
                m.cylinder("steel", a, 0.46, s * 1.303, 0.083, 0.058)
                for k in SIDES:
                    m.box("chrome", a + k * 0.066, 0.469, s * 1.33, 0.025, 0.036, 0.029)
                    for j in range(6):
                        m.cylinder(
                            "rubber" if j % 2 else "iron",
                            a + 0.273 * k,
                            0.612 + j * 0.048,
                            s * 1.043,
                            0.112,
                            0.048,
                            True,
                            10,
                        )
            for i in range(3):
                m.cylinder(
                    "ink" if i == 1 else "steel",
                    x,
                    0.654 + 0.098 * i,
                    s * 0.928,
                    0.292,
                    0.098,
                    True,
                )
        for idx, d in enumerate(SIDES, 1):
            m.group = group + "_WHEEL_" + str(idx)
            a = x + d * 1.5
            m.cylinder("iron", a, 0.46, 0, 0.087, 2.2)
            for s in SIDES:
                m.cylinder("chrome", a, 0.46, s * 0.758, 0.46, 0.134, steps=32)
                m.cylinder("skirt", a, 0.46, s * 0.825, 0.407, 0.043, steps=32)
                m.cylinder("steel", a, 0.46, s * 0.85, 0.235, 0.067)
