"""KTX-I power car. Measurements in metres from the tip."""

from korean_trains_immersive_railroading.geometry.mesh import SIDES
from korean_trains_immersive_railroading.geometry.voxel import Grid
from korean_trains_immersive_railroading.parts.coach import sign
from korean_trains_immersive_railroading.parts.markings import relief

from .nose import fairing

LENGTH = 22.607
HALF = LENGTH / 2
PIVOTS = (5.5, 19.5)


def shell(m):
    fairing(m)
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
