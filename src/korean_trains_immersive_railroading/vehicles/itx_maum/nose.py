"""Stepped red cheeks wrap around a charcoal coupler cover and recessed screen."""

from math import sqrt

from korean_trains_immersive_railroading.geometry.mesh import SIDES
from korean_trains_immersive_railroading.geometry.voxel import Grid
from korean_trains_immersive_railroading.parts.coach import sign
from korean_trains_immersive_railroading.parts.itx import glass

N = 32
DZ = 1.575 / 50
JOIN = 5.25
CREW = 3.875


def front(y, z):
    """Foremost skin at a height and lateral distance from the centreline."""
    bow = 0.125 + (2.21 if y < 0.84 else 0.72) * (y - 0.84) ** 2
    if y >= 1.60:
        bow = 0.541 + 1.34 * (y - 1.60) + max(0, y - 3.36) ** 2 * 4
    return max(
        bow + 0.213 * z * z + 0.38 * max(0, z - 1.15),
        0.13 + 0.555 * z * z + 2.31 * max(0, z - 1.14) + 0.62 * max(0, 0.86 - y),
    )


def ribbon(x, y):
    # The upper and lower edges flatten at slightly different stations.
    t = min(1, max(0, (x - 1.19) / 2.04))
    lower = 0.8125 + 0.875 * t + 0.07 * t * (1 - t)
    if x < 1.19 + max(0, 0.8125 - y) * 0.22 or y > lower + 0.21875 * min(1, t * 3):
        return "scarlet"
    return "chalk" if y >= lower else "band"


def cab_side(x, y):
    # Small triangular quarter light, then the taller crew door.
    if 2.42 < x < 3.35 and 2.42 < y < min(2.96, 2.54 + (x - 2.42) * 0.57):
        if 2.55 < x < 3.28 and 2.49 < y < min(2.89, 2.49 + (x - 2.42) * 0.57):
            return None
        return "gasket"
    u = abs(x - CREW)
    if u < 0.384 and 1.26 < y < 3.253:
        if u < 0.162 and 2.374 < y < 2.92:
            return None
        if u > 0.344 or y < 1.30 or y > 3.207 or (u < 0.208 and 2.328 < y < 2.975):
            return "gasket"
    if (
        x > 4.49
        and y >= 1
        and (
            (x < 4.54 and y < 2.99)
            or (2.946 < y < 2.99 and x < 5.09)
            or (5.04 < x < 5.09 and y >= 2.99)
        )
    ):
        return "shut"
    if y >= 3.43 or y > 3.243 + max(0, x - 3.3) * 0.43:
        return "band"
    return ribbon(x, y)


def face_paint(x, y, z):
    # Central grey panel widens just above the hatch and at the shoulders.
    edge = 0.406 + 0.176 * min(1, y) + max(0, y - 1.50) * 1.04
    if y < 1.61 and (abs(z - edge) < 0.016 or (z < 0.024 and y < 1.45)):
        return "rimlight"
    if 1.51 < y < 1.56 and z < 1.14:
        return "rubber"
    if z < edge:
        if 1.71 < y < 1.91 and z < 0.44 + 0.60 * (y - 1.71):
            return "gasket" if int(y * N) % 2 else "rimlight"
        if 3.30 < y < 3.535 and z < 0.408 + 0.218 * (y - 3.33):
            return "gasket"
        return "band"
    return ribbon(x, y)


def screen_edge(y, z):
    # Rounded corners and a wider top than bottom.
    t = y - 2.10
    half = 0.953 + 0.11 * t
    return max(0, z - half + 0.19) ** 2 + max(0, abs(t - 0.51) - 0.32) ** 2


def shell(m):
    g = Grid(N)
    lights = [Grid(N) for _ in range(3)]
    for j in range(11, 120):
        y = (j + 0.5) / N
        # Round the roof corners and tuck in the low skirt.
        dz = max(0, y - 3.39)
        width = 1.575 - (0.36 - sqrt(max(0, 0.36**2 - dz**2))) - max(0, 0.56 - y) * 0.6
        limit = round(width / DZ)
        for k in range(limit):
            z = (k + 0.5) * DZ
            start = round(front(y, z) * N)
            last = round((JOIN if y >= 1 else 2.58 + (y - 0.34) * 1.48) * N)
            wall = k >= limit - 3 or j < 14 or j >= 117
            stop = last if wall else min(last, start + 6)
            glass_edge = screen_edge(y, z)
            if glass_edge < 0.19**2:
                continue
            for i in range(start, stop):
                x = (i + 0.5) / N
                p = face_paint(x, y, z)
                if glass_edge < 0.315**2:
                    p = "gasket"
                if k >= limit - 3 and x > 2.30:
                    p = cab_side(x, y)
                    if p is None:
                        continue
                if (k == limit - 3 and x > 2.30) or (not wall and i >= stop - 3):
                    p = "rimlight"
                if y > 3.67 and z < 1.253:
                    p = "steel"
                if (
                    1.51 < x < 2.35
                    and 0.511 < y < 0.89
                    and z > 1.19
                    and min(x - 1.51, 2.35 - x, y - 0.511, 0.89 - y) < 0.032
                ):
                    p = "rimlight"
                # Each running-light strip has six individual lenses above a red strip.
                lamp = -1
                if 0.697 < z < 1.421 and x < 2.09:
                    u = (z - 0.697) / 0.724
                    v = y - (1.764 + 0.46 * u - 0.144 * u * u)
                    if (
                        -0.17 < v < 0.091
                        and u > 0.09 * abs(v) * 10
                        and u < 1 - 0.38 * abs(v)
                    ):
                        p = (
                            "shut"
                            if v < -0.072
                            else "gasket"
                            if v > -0.032
                            else "scarlet"
                        )
                        if -0.136 < v < -0.083 and 0.12 < u < 0.932:
                            p = "tail"
                        if -0.016 < v < 0.068 and 25 <= k < 43 and (k - 25) % 3 != 2:
                            lamp = 0
                if 3.378 < y < 3.46 and z < 0.25 and k % 4 != 3:
                    lamp = 2
                for side, index in ((-1, -k - 1), (1, k)):
                    if lamp >= 0 and i < start + 2:
                        lights[lamp if lamp == 2 else int(side > 0)].cells[
                            i, j, index
                        ] = "lamp"
                    else:
                        g.cells[i, j, index] = p
    g.export(
        m,
        "SHELL_1",
        stretch=(1, 1, N * DZ),
        top_paint={"scarlet": "vermilion", "band": "crown"},
    )
    for n, light in enumerate(lights, 1):
        light.export(m, f"HEADLIGHT_{n}_0xFFF4DE", stretch=(1, 1, N * DZ))
    m.group = "SHELL_1"


def nose(m):
    shell(m)
    # The cab cowl closes the gap below the windscreen and behind the dashboard.
    for start, end, half in (
        (1.358, 1.546, 0.58),
        (1.546, 1.753, 1.065),
        (1.753, 2.28, 1.258),
        (2.28, 3.222, 1.459),
    ):
        m.box("rimlight", (end + start) / 2, 1.909, 0, end - start, 0.282, 2 * half)
    m.box("slate", 2.395, 1.524, 0, 1.722, 0.629, 2.19)
    for i in range(-8, 8):
        z0, z1 = i * 0.14, (i + 1) * 0.14
        glass(
            m,
            "wind",
            [
                (front(y, abs(z)) + 0.049, y, z)
                for y, z in ((2.066, z0), (2.066, z1), (3.155, z1), (3.155, z0))
            ],
        )
    for s in SIDES:
        # Return the dash under the side pillars, clear of the quarter lights.
        m.box("rimlight", 2.679, 2.134, 1.126 * s, 1.55, 0.342, 0.141)
        m.box("rimlight", 2.358, 2.037, 0.985 * s, 1.31, 0.202, 0.203)
        glass(
            m,
            "wind",
            [
                (x, y, 1.537 * s)
                for x, y in ((2.46, 2.47), (3.31, 2.47), (3.31, 2.96), (2.46, 2.51))
            ],
        )
        glass(
            m,
            "smoke",
            [
                (x, y, 1.52 * s)
                for x, y in ((3.69, 2.345), (4.06, 2.345), (4.06, 2.952), (3.69, 2.952))
            ],
        )
        # Wiper linkage converges at the bottom of the windscreen.
        for i in range(20):
            y = 2.032 + i * 0.021
            z = 0.124 + 0.031 * i
            for off in (0, 0.052):
                m.box(
                    "rubber",
                    front(y, z + off) - 0.053,
                    y,
                    (z + off) * s,
                    0.097,
                    0.033,
                    0.039,
                )
        for i in range(23):
            y = 2.21 + 0.031 * i
            z = 0.691 + i * 0.005
            m.box("gasket", front(y, z) - 0.068, y, z * s, 0.081, 0.04, 0.044)
        m.box("iron", front(2.02, 0.15) - 0.064, 2.02, 0.151 * s, 0.113, 0.074, 0.139)
        for d in SIDES:
            x = CREW + d * 0.556
            m.box("shut", x, 1.973, 1.585 * s, 0.102, 1.381, 0.029)
            m.box("steel", x, 1.663, 1.628 * s, 0.041, 0.617, 0.041)
            m.box("silver", x, 2.29, 1.628 * s, 0.041, 0.637, 0.041)
            for h in (1.352, 2.601):
                m.box("silver", x, h, 1.605 * s, 0.051, 0.054, 0.087)
        m.box("silver", CREW + 0.113, 1.579, 1.616 * s, 0.195, 0.036, 0.043, 0.053)
        m.box("gasket", CREW, 3.274, 1.611 * s, 0.792, 0.042, 0.076)
        for d in SIDES:
            m.box(
                "iron", CREW + 0.192 * d, 0.805, 1.344 * s, 0.038, 0.428, 0.067, -0.08
            )
        for h in (0.61, 0.81):
            m.box("steel", CREW, h, 1.344 * s, 0.411, 0.041, 0.117)
        sign(m, "set", 3.013, 2.326, 1.582 * s, 0.304, 0.189)
