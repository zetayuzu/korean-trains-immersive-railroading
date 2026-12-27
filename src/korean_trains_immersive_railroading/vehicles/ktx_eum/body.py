"""Extruded aluminium body, seat-pitch windows and inset plug doors."""

from korean_trains_immersive_railroading.geometry.mesh import SIDES
from korean_trains_immersive_railroading.parts.coach import sign
from korean_trains_immersive_railroading.parts.itx_shell import WIDTH, panel
from korean_trains_immersive_railroading.parts.markings import relief

from .interior import cabin
from .nose import (
    BELT,
    EAVES,
    JOIN,
    STRIPE,
    TRIM,
    N,
    nose,
    roof,
)
from .openings import (
    DOOR_HALF,
    crew_door,
    pane,
    passenger_door,
)

BANDS = (
    (1.125, 43 / N, "alloy"),
    (43 / N, 47 / N, "glint"),
    (47 / N, BELT, "steelblue"),
    (BELT, STRIPE, "visor"),
    (STRIPE, STRIPE + TRIM, "champagne"),
    (STRIPE + TRIM, EAVES, "azure"),
)


def flank(m, s, x, length, opening=False):
    for bottom, top, material in BANDS:
        if opening and material == "visor":
            continue
        panel(
            m,
            material,
            s,
            (x - length / 2, x + length / 2, bottom, WIDTH),
            (x - length / 2, x + length / 2, top, WIDTH),
            "warm",
        )


def branding(m, s):
    # Each stroke is local to the reading direction. The red sweep forms
    # one leg of the X and must not cover the Korean characters.
    letters = (
        "..##..##.#######.##....",
        "..##.##..#######..##...",
        ".#####.....##.....##...",
        ".####......##......##..",
        ".#####....##.......##..",
        "##..##....##........##.",
        "##..###...##........##.",
    )
    relief(
        m, (5.985 - 0.282 * s, 2.157, 1.576 * s), 0.753, "blue", side=s, rows=letters
    )
    for i in range(11):
        m.box(
            "rose",
            5.985 + s * (-0.103 + i * 0.022),
            2.041 + i * 0.028,
            s * 1.593,
            0.077 - i * 0.004,
            0.033,
            0.023,
        )
    hangul = (
        ".......##. ..######..",
        ".####..##. .########.",
        "######.##. .##....##.",
        "##..##.##. .########.",
        "##..##.##. ..######..",
        "##..##.##. ..........",
        "##..##.##. ##########",
        "##..##.##. ..........",
        "##..##.##. .########.",
        "######.##. .##....##.",
        ".####..##. .##....##.",
        ".......##. .########.",
    )
    latin = (
        "#####.##..##.##...##",
        "##....##..##.###.###",
        "####..##..##.#######",
        "##....##..##.##.#.##",
        "##....##..##.##...##",
        "#####..####..##...##",
    )
    relief(m, (5.985 + 0.305 * s, 2.145, s * 1.576), 0.364, "blue", side=s, rows=hangul)
    relief(m, (5.985 + 0.651 * s, 2.092, s * 1.576), 0.251, "blue", side=s, rows=latin)


def side(m, c, s, a, b):
    i = a
    half = 0.371 if c.number == 1 else 0.3335
    openings = [(x, half, False) for x in c.side_windows(s)] + [
        (x, DOOR_HALF, True) for x in c.doors
    ]
    for x, h, door in sorted(openings):
        j = x - h
        assert i < j
        flank(m, s, (i + j) / 2, j - i)
        pane(m, s, x, 2 * h, door=door)
        flank(m, s, x, 2 * h, opening=True)
        if door:
            passenger_door(m, c, s, x)
        i = x + h
    assert b > i
    flank(m, s, (i + b) / 2, b - i)
    if c.cab:
        crew_door(m, s)
        branding(m, s)
    x = c.doors[0] - c.door_end * (1.30 if c.cab else 1.10)
    m.box("rubber", x, 2.43, s * 1.58, 0.847, 0.308, 0.042)
    sign(m, "led", x, 2.43, s * 1.605, 0.77, 0.24)
    if c.number == 3:
        sign(m, "accessible", x, 1.68, s * 1.58, 0.28, 0.28)
    elif c.number in (4, 5):
        sign(m, "rows", x, 1.69, s * 1.58, 0.64, 0.116)
    else:
        relief(m, (x, 1.667, 1.576 * s), 1, "pearl", side=s)


def body(m, c):
    if c.cab:
        nose(m)
    m.group = "SHELL_1"
    a = JOIN if c.cab else 0.45
    b = c.length - 0.45
    for s in SIDES:
        side(m, c, s, a, b)
    roof(m, a, b)
    for x, d in [(b, 1)] if c.cab else [(a, -1), (b, 1)]:
        # Flexible connector with protective caps above the gangway.
        for s in SIDES:
            m.box("steel", x - d * 0.13, 3.926, s * 0.84, 0.271, 0.19, 0.127)
            m.box("dark", x + d * 0.195, 3.94, s * 0.84, 0.51, 0.093, 0.09)
        m.box("seam", x - 0.035 * d, 2.299, 0, 0.07, 2.625, 2.983)
        for i in range(9):
            m.box(
                "rubber" if i % 2 == 0 else "iron",
                x + d * (0.025 + 0.05 * i),
                2.294,
                0,
                0.05,
                2.88 - (i % 2) * 0.055,
                2.70 - 0.095 * (i % 2),
            )
    cabin(m, c)
