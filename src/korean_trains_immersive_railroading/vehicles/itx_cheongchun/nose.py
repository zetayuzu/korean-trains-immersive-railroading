"""White-faced 368x06. Curved cheeks, open central coupler and swept windscreen."""

from math import sqrt

from korean_trains_immersive_railroading.geometry.mesh import SIDES
from korean_trains_immersive_railroading.geometry.voxel import Grid
from korean_trains_immersive_railroading.parts.itx import glass

from .mark import badge

JOIN = 2.3125
N = 32


def rake(y):
    return 0.375 + max(0, y - 1.93) * 0.35


def nose(m):
    g = Grid(N)
    for j in range(9, 120):
        y = (j + 0.5) / N
        top = max(0, y - 3.19)
        roll = 0.57 - sqrt(max(0, 0.57**2 - top**2))
        base = rake(y)
        # A separate cross section at each height keeps the window hollow.
        for i in range(round(JOIN * N)):
            x = (i + 0.5) / N
            u = x - base
            if u < 0:
                continue
            w = round(
                min(
                    1.56,
                    1.052 + sqrt(max(0, 0.512**2 - max(0, 0.512 - u) ** 2)) + 0.06 * u,
                )
                * N
                - roll * N
            )
            w = min(w, 50)
            if w < 1:
                continue
            cap = j >= 117 or j <= 10
            start = 0 if cap or u < 0.09375 else max(0, w - 3)
            # The upper green band wraps into two broad upright cheeks.
            green = 2.05 + min(0.825, u * u * 0.73)
            side = "rim" if j < 29 else "pearl"
            if green < y < 3.2 + max(0, 1.12 - u) * 0.36:
                side = "green"
            if y > 3.28:
                side = "silver"
            if y < 2.075 and u < 0.46 and y > 1.045:
                side = "carbon"
            if u > 0.65 and 1.0625 < y < 1.1875 and y > 0.95 + 0.20 * (1.52 - u):
                side = "navy"
            if 2.78125 < y < 2.875 and u > 1.36:
                side = "pine"
            if start > 0:
                g.pair(side, i, i + 1, j, j + 1, start, w)
                continue
            for k in range(w):
                z = (k + 0.5) * 0.0312
                col = side
                if y < 1.065:
                    col = "skirt"
                    if z < 0.634 and y > 0.46 and u < 0.3 and not cap:
                        continue
                elif y < 2.045:
                    col = "pearl" if z < 0.897 else "carbon"
                else:
                    half = 0.939 + 0.14 * (y - 2.05)
                    col = "carbon" if z < half + 0.1 else "green"
                    if (
                        2.045 < y < 2.158
                        and z > 0.76 + (y - 2.045) * 1.45
                        and z < 1.045
                    ):
                        col = "green"
                    if y >= 3.44:
                        col = "steel" if y < 3.56 else "silver"
                    if (
                        2.1875 <= y < 3.0625
                        and z < half - 0.055
                        and (z < half - 0.149 or 2.25 < y < 2.99)
                    ):
                        continue
                if cap and u > 0.1:
                    col = side
                g.pair(col, i, i + 1, j, j + 1, k, k + 1)
    g.export(m, "SHELL_1", stretch=(1, 1, 0.9984))
    glass(
        m,
        "wind",
        [
            (rake(y) + 0.053, y, z)
            for y, z in ((2.16, -0.96), (2.16, 0.96), (3.08, 1.061), (3.08, -1.061))
        ],
    )
    # Raised, flush enamel brand and separate fleet number.
    badge(m, 0.373, 1.38)
    m.box(
        "pearl",
        0.374,
        1.151,
        0,
        0.018,
        0.146,
        0.658,
    )
    m.box("carbon", rake(3.257) - 0.012, 3.257, 0, 0.065, 0.294, 1.429, 0.103)
    m.face(
        "fleet",
        (0.358, 1.068, -0.32),
        (0.358, 1.068, 0.32),
        (0.358, 1.218, 0.32),
        (0.358, 1.218, -0.32),
    )
    m.face(
        "led",
        *(
            (rake(y) - 0.055, y, z)
            for y, z in ((3.118, -0.59), (3.118, 0.59), (3.395, 0.59), (3.395, -0.59))
        ),
    )
    for s in SIDES:
        for y, col in ((1.79, "lamp"), (1.443, "mask")):
            for radius, x, paint in (
                (0.169, 0.364, "rubber"),
                (0.127, 0.33, "steel"),
                (0.102, 0.301, col),
            ):
                m.group = (
                    f"HEADLIGHT_{1 if s < 0 else 2}_0xFFF4DE"
                    if paint == "lamp"
                    else "SHELL_1"
                )
                m.cylinder(
                    paint, x, y, 1.094 * s, radius, 0.044, steps=12, longitudinal=True
                )
        m.group = "SHELL_1"
        m.box("rubber", 0.321, 1.164, 1.095 * s, 0.113, 0.151, 0.282)
        m.box("tail", 0.258, 1.164, 1.095 * s, 0.018, 0.076, 0.181)
        for i in range(4):
            m.box("steel", 0.348, 0.882 + i * 0.059, s * 0.755, 0.071, 0.034, 0.212)
        m.box("dark", 0.342, 0.698, 1.12 * s, 0.153, 0.237, 0.135)
        m.cylinder("alloy", 0.236, 0.653, s * 1.12, 0.067, 0.097, longitudinal=True)
        for i in range(18):
            y = 2.127 + 0.014 * i
            m.box(
                "rubber",
                rake(y) - 0.043,
                y,
                s * (0.616 - 0.026 * i),
                0.054,
                0.041,
                0.042,
            )
        for i in range(22):
            y = 2.221 + 0.011 * i
            m.box(
                "carbon",
                rake(y) - 0.085,
                y,
                s * (0.76 - 0.032 * i),
                0.047,
                0.031,
                0.041,
            )
        m.cylinder("iron", 1.94, 3.819, s * 0.91, 0.092, 0.161, True)
        m.cylinder("rubber", 1.94, 3.929, s * 0.91, 0.046, 0.067, True)
        for i in range(16):
            m.box(
                "carbon",
                0.274,
                0.69 - 0.032 * min(i, 15 - i),
                s * (0.158 + i * 0.03),
                0.066,
                0.073,
                0.049,
            )
    m.box("dark", 0.624, 0.755, 0, 0.24, 0.631, 1.36)
    m.box("iron", 0.412, 0.812, 0, 0.663, 0.191, 0.236)
    m.box("rubber", 0.128, 0.799, 0, 0.256, 0.257, 0.384)
    m.box("steel", 0.077, 0.847, 0, 0.147, 0.104, 0.165)
    m.cylinder("iron", 0.07, 0.717, 0.442, 0.097, 0.108, longitudinal=True)
    m.box("pearl", 1.868, 3.762, 0, 0.78, 0.104, 0.757)
