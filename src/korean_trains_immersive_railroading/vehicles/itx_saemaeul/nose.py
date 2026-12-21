"""Hollow cab. Sweep the mask, lamps, ribbon and wedge on one common lattice."""

import itertools
from math import sqrt

from korean_trains_immersive_railroading.geometry.mesh import SIDES
from korean_trains_immersive_railroading.geometry.voxel import Grid
from korean_trains_immersive_railroading.parts.coach import sign
from korean_trains_immersive_railroading.parts.itx import glass

JOIN = 5.84375
N = 32
DZ = 1.575 / 50
CREW = 4.25


def profile(x, points):
    for (a, u), (b, v) in itertools.pairwise(points):
        if x < b:
            return u + (v - u) * (x - a) / (b - a)
    return points[-1][1]


def width(x):
    return profile(
        x,
        (
            (0, 0.49),
            (0.09, 0.73),
            (0.32, 0.96),
            (0.82, 1.17),
            (1.68, 1.39),
            (2.67, 1.52),
            (3.72, 1.575),
        ),
    )


def crown(x):
    return profile(
        x,
        (
            (0, 1.32),
            (0.23, 1.57),
            (0.55, 1.75),
            (3.36, 3.51),
            (3.8, 3.68),
            (4.38, 3.75),
        ),
    )


def lower(j):
    if j >= 94:
        return "scarlet"
    if j >= 62:
        return "band"
    if j >= 57:
        return "chalk"
    return "rib" if (j - 32) % 4 < 2 else "stripe"


def side_paint(x, y, j):
    if x >= 6.88 + max(0, y - 1) * 1.10 and y < 1.938:
        return "chalk" if x < 7.16 + (y - 1) * 1.10 else lower(j)
    if y >= 2.938 and x >= 4.14 + (3.75 - y) * 1.16:
        return "scarlet"
    if y < max(1.47 + x * 0.135, 1.89 + (x - 3) * 0.86):
        if y < 1.02 + (x - 3) * 0.78:
            return "band"
        return "lip" if y < 0.63 else "scarlet"
    return "band"


def nose(m):
    g = Grid(N)
    for i in range(round(JOIN * N)):
        x = (i + 0.5) / N
        top = crown(x)
        bottom = profile(
            x, ((0, 0.56), (0.25, 0.4), (1.06, 0.38), (2.3, 0.71), (2.96, 1))
        )
        for j in range(round(bottom * N), round(top * N)):
            y = (j + 0.5) / N
            # Shoulder and skirt roll into the side, leaving a broad flat cheek.
            drop = max(0, y - top + 0.39)
            roll = 0.39 - sqrt(max(0, 0.39**2 - drop**2))
            w = round((width(x) - roll - max(0, bottom + 0.16 - y) * 0.61) / DZ)
            inner = (
                0
                if i < 2 or j < round(bottom * N) + 2 or j >= round(top * N) - 2
                else max(0, w - 3)
            )
            paint = side_paint(x, y, j)
            if y > 3.47 and x > 4.16 and w < 37:
                paint = "steel"
            if x < 1.27 and (i == 0 or i == 1):
                paint = "lip" if j < 21 else "scarlet"
            if 2.55 < x < 3.72 and 2.27 < y < min(3.1, 2.36 + (x - 2.55) * 0.78):
                if (
                    x > 2.64
                    and x < 3.63
                    and 2.35 < y < min(3.02, 2.26 + (x - 2.55) * 0.78)
                ):
                    continue
                paint = "gasket"
            if abs(x - CREW) < 0.36 and 1.22 < y < 3.34:
                if abs(x - CREW) < 0.185 and 2.36 < y < 3.115:
                    continue
                if (
                    abs(x - CREW) > 0.31
                    or y < 1.29
                    or y > 3.27
                    or (abs(x - CREW) < 0.24 and 2.3 < y < 3.175)
                ):
                    paint = "gasket"
            if i < 13:
                inner = min(inner, max(0, w - 6))
            if w <= inner:
                continue
            for k in range(inner, w):
                z = (k + 0.5) * DZ
                p = paint
                # Trapezoidal inset in the sloping upper face.
                if y > 2.065 and x < 3.24 and z < 1.024 - 0.145 * (y - 2.08):
                    if y > 2.175 and y < 3.18 and z < 0.928 - 0.145 * (y - 2.08):
                        continue
                    p = "gasket"
                if (
                    x < 1.78
                    and y < 1.56
                    and (i == 35 or k == 0 and i < 9 or j == 29 and x > 1.08)
                ):
                    p = "shut"
                if 0.55 < x < 2.36 and z > 0.89:
                    t = (x - 0.55) / 1.81
                    # Swept teardrop, the two light sources sit in one recessed housing.
                    center = 1.61 + 0.71 * t
                    radius = 0.325 * sqrt(max(0, 1 - (2 * t - 1) ** 2)) * (0.42 + t)
                    dist = abs(y - center)
                    if dist < radius:
                        p = (
                            "gasket"
                            if dist > radius - 0.065
                            else "screen"
                            if y < center
                            else "rimlight"
                        )
                        if dist < radius - 0.064 and y < center - 0.046:
                            p = "lens"
                # Paint the inside of the cheek and the A pillar separately.
                # Openings were cut above, so this leaves both sight lines clear.
                if inner and k == inner and 1.16 < y < 3.31:
                    p = "mask" if y < 2.24 else "mist"
                g.cells[i, j, k] = g.cells[i, j, -1 - k] = p
    g.export(
        m,
        "SHELL_1",
        stretch=(1, 1, N * DZ),
        top_paint={"scarlet": "vermilion", "band": "carbon"},
    )

    def pane(y, z):
        return (0.55 + (y - 1.75) * 2.81 / 1.76 - 0.05, y, z)

    glass(
        m,
        "wind",
        [pane(2.13, -0.96), pane(2.13, 0.96), pane(3.23, 0.81), pane(3.23, -0.81)],
    )
    for s in SIDES:
        glass(
            m,
            "smoke",
            [
                (2.54, 2.3, 1.46 * s),
                (3.53, 2.3, 1.514 * s),
                (3.53, 3.07, 1.514 * s),
                (2.54, 2.40, 1.46 * s),
            ],
        )
        glass(
            m,
            "smoke",
            [
                (3.53, 2.3, 1.514 * s),
                (3.71, 2.3, 1.526 * s),
                (3.71, 3.07, 1.526 * s),
                (3.53, 3.07, 1.514 * s),
            ],
        )
        glass(
            m,
            "smoke",
            [
                (x, y, 1.53 * s)
                for x, y in ((4, 2.32), (4.5, 2.32), (4.5, 3.14), (4, 3.14))
            ],
        )
        for d in SIDES:
            x = CREW + d * 0.382
            m.box("steel", x, 1.894, s * 1.609, 0.034, 0.944, 0.038)
            for y in (1.44, 2.35):
                m.box("nickel", x, y, s * 1.587, 0.05, 0.05, 0.082)
        m.box("alloy", 4.42, 2.08, 1.61 * s, 0.139, 0.039, 0.058)
        m.box("iron", CREW, 3.349, 1.603 * s, 0.772, 0.041, 0.089)
        m.box("steel", CREW, 1.217, 1.597 * s, 0.60, 0.03, 0.08)
        sign(m, "set", 2.507, 1.969, s * 1.53, 0.317, 0.194)
        # Vertical grilles, cover clips and side-facing lamp bezels.
        m.cylinder(
            "shut", -0.008, 0.877, 0.244 * s, 0.155, 0.022, steps=16, longitudinal=True
        )
        for k in range(-3, 4):
            m.box(
                "tail",
                -0.025,
                0.877 + 0.037 * k,
                s * 0.244,
                0.014,
                0.018,
                0.27 - 0.018 * abs(k),
            )
        m.box("steel", 1.08, 0.621, 1.243 * s, 0.181, 0.048, 0.036)
        m.box("carbon", 1.08, 0.62, 1.269 * s, 0.1, 0.024, 0.022)
        # A single stepped projector per side. Its leading and side faces
        # meet inside the same swept housing, sharing one IR light source.
        light = Grid(N)
        for i, k in enumerate((39, 40, 41, 42, 43, 43, 44, 44, 44)):
            lo = 57 + int(i == 0 or i == 8)
            hi = 61 - int(i in (0, 8))
            near, far = (k - 3, k) if s > 0 else (-k, 3 - k)
            light.fill("lamp", 35 + i, 36 + i, lo, hi, near, far)
        light.export(
            m, f"HEADLIGHT_{1 if s < 0 else 2}_0xFFF4DE", stretch=(1, 1, N * DZ)
        )
        m.group = "SHELL_1"
        m.cylinder("gasket", 1.93, 2.114, s * 1.423, 0.091, 0.084, steps=12)
        m.cylinder("tail", 1.93, 2.114, s * 1.47, 0.061, 0.022, steps=12)
        # Hatch clips on the charcoal access panel below the windscreen.
        m.box("steel", 0.67, 1.852, s * 0.357, 0.112, 0.072, 0.051, 0.103)
        m.box("gasket", 0.402, 1.713, s * 0.411, 0.117, 0.053, 0.153, 0.069)
        m.box("rimlight", 0.379, 1.739, s * 0.411, 0.065, 0.026, 0.118)
    # Paired linkage with a single blade parked on one side of the screen.
    for j in range(22):
        y = 2.053 + j * 0.029
        x, _, z = pane(y, 0.14 - 0.032 * j)
        for d in SIDES:
            m.box("rubber", x - 0.045, y, z + 0.043 * d, 0.071, 0.038, 0.034)
    for j in range(27):
        y = 2.263 + j * 0.031
        x, _, z = pane(y, -0.51 - 0.003 * j)
        m.box("gasket", x - 0.055, y, z, 0.082, 0.039, 0.043)
    m.box("rubber", 0.922, 2.046, 0.14, 0.157, 0.087, 0.205)
    m.box("steel", 0.847, 2.081, 0.15, 0.089, 0.034, 0.071)
    m.box("shut", -0.019, 1.187, 0, 0.026, 0.114, 0.121)
    m.box("steel", -0.038, 1.187, 0, 0.02, 0.069, 0.075)
