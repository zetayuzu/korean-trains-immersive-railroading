"""Recessed saloon glass, capsule door lights and separate crew door frames."""

from korean_trains_immersive_railroading.geometry.mesh import SIDES
from korean_trains_immersive_railroading.parts.coach import sign
from korean_trains_immersive_railroading.parts.itx_shell import (
    WIDTH,
    panel,
    rounded_rect,
    window,
)

from .nose import BELT, STRIPE

DOOR_HALF = 0.53
PANE_Y = (BELT + STRIPE) / 2


def rim(m, side, x, center, half, height, radius):
    def loop(inset):
        return list(
            rounded_rect(
                side, x, center, half, height, radius, radius - inset, WIDTH + 0.009
            )
        )

    m.join("rubber", loop(0), loop(0.022), reverse=side < 0)


def pane(m, s, x, w, *, door=False):
    half = 0.278 if door else w / 2
    h = 0.43 if door else 0.358

    def fill(a, b, y0, y1):
        panel(m, "visor", s, (a, b, y0, WIDTH), (a, b, y1, WIDTH), "warm")

    if door:
        fill(x - w / 2, x - half, BELT, STRIPE)
        fill(x + half, x + w / 2, BELT, STRIPE)
    fill(x - half, x + half, BELT, PANE_Y - h)
    fill(x - half, x + half, PANE_Y + h, STRIPE)
    window(
        m,
        s,
        x,
        PANE_Y,
        half,
        h,
        half if door else 0.116,
        "visor",
        "door_glass" if door else "glass",
        lining="warm",
    )


def passenger_door(m, c, s, x):
    rim(m, s, x, 2.226, DOOR_HALF, 1.105, 0.154)
    d = c.door_end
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
    rim(m, s, x, 2.246, 0.344, 1.063, 0.108)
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
