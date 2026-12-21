"""Stepped metal surrounds. The plug door, cab door and saloon have distinct profiles."""

from math import sqrt

from korean_trains_immersive_railroading.geometry.mesh import SIDES
from korean_trains_immersive_railroading.geometry.voxel import Grid
from korean_trains_immersive_railroading.parts.coach import sign

from .nose import BELT, STRIPE, N

DOOR_HALF = 17 / N
PANE_Y = (BELT + STRIPE) / 2


def inset(row, radius):
    """Horizontal loss at the end of a circular corner, in whole cells."""
    return round(radius - sqrt(radius**2 - max(0, row) ** 2))


def rim(m, side, x, center, half, height, radius, z=1.582):
    g = Grid(N)
    for i in range(height):
        width = half - inset(i + 0.5 - (height - radius), radius)
        for d in SIDES:
            j = i if d == 1 else -i - 1
            for a in (-width, width - 1):
                g.fill("rubber", a, a + 1, j, j + 1, 0, 1)
            if i == height - 1:
                g.fill("rubber", -width, width, j, j + 1, 0, 1)
            elif i >= height - radius:
                step = inset(i + 1.5 - (height - radius), radius) - inset(
                    i + 0.5 - (height - radius), radius
                )
                if step > 0:
                    g.fill("rubber", -width, -width + 1 + step, j, j + 1, 0, 1)
                    g.fill("rubber", width - 1 - step, width, j, j + 1, 0, 1)
    g.export(m, "SHELL_1", (x, center, side * z - 0.013), stretch=(1, 1, 0.832))


def pane(m, s, x, w, *, door=False):
    # Express each half of the surround in a 32-cell/m local grid. The actual
    # cutout, not a printed oval, determines the silhouette on both sides.
    half = 17 if door else round(w * N / 2)
    radius = 8 if door else 3
    glass_half = 8 if door else half - 1
    rise = 13 if door else 11
    g = Grid(N)
    for i in range(-18, 19):
        a = abs(i)
        edge = glass_half - inset(a + 0.5 - rise + radius, radius) if a < rise else 0
        for d in SIDES:
            if edge < half:
                lo, hi = sorted((edge * d, half * d))
                g.fill("visor", lo, hi, i, i + 1, 0, 3)
            if a <= rise:
                inner = glass_half - inset(max(0, a - 0.5 - rise + radius), radius)
                lo, hi = sorted((edge * d, min(half, inner + 1) * d))
                g.fill("rubber", lo, hi, i, i + 1, 0, 3)
                g.fill("frame" if i > 0 else "ink", lo, hi, i, i + 1, 3, 4)
    if s < 0:
        g.cells = {(a, b, -c - 1): v for (a, b, c), v in g.cells.items()}
    g.export(
        m,
        "SHELL_1",
        (x, PANE_Y - 0.5 / N, s * 1.471),
        stretch=(w * N / (2 * half), 1, 1.088),
    )
    m.group = "SHELL_2_ALPHA"
    m.box(
        "door_glass" if door else "glass",
        x,
        PANE_Y,
        s * 1.516,
        w * glass_half / half,
        2 * rise / N,
        0.013,
    )
    m.group = "SHELL_1"


def passenger_door(m, c, s, x):
    rim(m, s, x, 2.212, 17, 36, 4)
    d = 1 if c.cab else -1
    m.box("seam", x, 3.465, s * 1.575, 1.247, 0.043, 0.062)
    m.box("chrome", x, 3.489, s * 1.592, 1.203, 0.018, 0.042)
    # Recessed release and the end-mounted door control are separate.
    m.box("steel", x + d * 0.571, 1.846, s * 1.587, 0.105, 0.286, 0.041)
    m.box("ink", x + d * 0.571, 1.838, s * 1.61, 0.074, 0.258, 0.024)
    for y in (1.84, 1.925):
        m.box("chrome", x + d * 0.571, y, s * 1.625, 0.048, 0.05, 0.029)
    m.box("rubber", x + d * 0.449, 1.675, s * 1.583, 0.052, 0.164, 0.042)
    m.box("chrome", x + d * 0.445, 1.677, s * 1.607, 0.022, 0.12, 0.017)
    m.box("gold", x - d * 0.38, 1.724, s * 1.585, 0.049, 0.049, 0.028)
    m.box("dark", x, 0.884, s * 1.534, 1.05, 0.238, 0.181)
    m.box("steel", x, 0.864, s * 1.618, 0.992, 0.066, 0.05)
    m.box("chrome", x, 0.94, s * 1.628, 0.989, 0.039, 0.029)
    m.box("gold", x, 0.888, s * 1.637, 0.965, 0.023, 0.02)
    for d2 in (-0.435, 0.435):
        m.box("ink", x + d2, 0.922, s * 1.641, 0.023, 0.054, 0.013)
    sign(m, "num", x + d * 0.322, 1.69, s * 1.587, 0.158, 0.149)


def crew_door(m, s):
    x = 7.23
    rim(m, s, x, 2.246, 11, 34, 3)
    for d in SIDES:
        at = x + d * 0.397
        m.box("ink", at, 2.036, s * 1.588, 0.065, 1.42, 0.036)
        m.box("chrome", at, 2.036, s * 1.625, 0.033, 1.361, 0.047)
        for j in SIDES:
            m.box("steel", at, 2.036 + j * 0.681, s * 1.596, 0.046, 0.051, 0.089)
    m.box("rubber", x, 1.65, s * 1.58, 0.115, 0.22, 0.048)
    m.box("silver", x, 1.65, s * 1.609, 0.079, 0.039, 0.036)
    m.box("gold", x, 1.23, s * 1.593, 0.436, 0.032, 0.03)
    m.box("frame", x, 3.542, s * 1.553, 0.637, 0.066, 0.122)
    m.box("chrome", x, 3.566, s * 1.602, 0.602, 0.031, 0.044)
