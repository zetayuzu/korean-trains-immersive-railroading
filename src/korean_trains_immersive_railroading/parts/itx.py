from math import cos, sin, tau

from korean_trains_immersive_railroading.geometry.mesh import SIDES
from korean_trains_immersive_railroading.parts.cab import cab


def tube(m, paint, x, y, u, v, z, r):
    def ring(x, y):
        return [
            (x, y + r * cos(i * tau / 10), z + r * sin(i * tau / 10)) for i in range(10)
        ]

    m.join(paint, ring(x, y), ring(u, v), reverse=x > u)


def driving_desk(m):
    return cab(m.translated((-0.74, -0.53, 0)), walkthrough=True, compact=True)


CAP = (
    ".......##################",
    ".....##################################",
    "....################################################",
    "...######",
    "..######",
)

ITX = (
    ".............#####",
    "............######",
    "#####.......######...######........#####",
    "#####..#############.#######......#####",
    "#####..#############..######....######",
    "#####.......#####......######..######",
    "#####.......#####.......###########",
    "#####.......#####........#########",
    "#####.......#####.........#######",
    "#####.......#####........########",
    "#####.......#####......###########",
    "#####.......#####.....#####..######",
    "#####.......######..######....######",
    "#####........############......######",
    "#####.........##########........######",
)


def end(m, x, d):
    for s in SIDES:
        m.box("iron", x + 0.034 * d, 2.273, 0.978 * s, 0.082, 2.512, 1.014)
        m.box("rubber", x + 0.011 * d, 2.08, 0.494 * s, 0.13, 2.191, 0.086)
        for i in range(4):
            m.box(
                "carbon" if i % 2 else "rubber",
                x - d * (0.018 + 0.058 * i),
                2.112,
                s * 0.601,
                0.058,
                2.196,
                0.182 if i % 2 else 0.235,
            )
        m.box("steel", x - 0.21 * d, 2.109, s * 0.608, 0.048, 2.192, 0.222)
        m.box("rubber", x - 0.241 * d, 2.109, s * 0.604, 0.018, 2.156, 0.169)
        m.box("iron", x - 0.111 * d, 0.715, s * 0.397, 0.192, 0.173, 0.088)
    m.box("iron", x, 3.401, 0, 0.112, 0.526, 1.19)
    m.box("dark", x - d * 0.105, 3.197, 0, 0.29, 0.153, 1.407)
    m.box("steel", x - d * 0.0595, 1.125, 0, 0.381, 0.141, 1.072)
    m.box("dark", x - 0.12 * d, 0.809, 0, 0.248, 0.195, 0.251)


def glass(m, paint, points):
    m.group = "SHELL_2_ALPHA"
    for reverse in (False, True):
        m.face(paint, *points, reverse=reverse)
    m.group = "SHELL_1"


def partition(m, x):
    for s in SIDES:
        m.box("sand", x, 2.204, 1.031 * s, 0.083, 2.007, 1.034)
        m.box("rose", x, 2.191, s * 0.487, 0.133, 1.994, 0.083)
        m.box("ruby", x, 2.187, s * 0.643, 0.097, 1.965, 0.258)
        m.box("smoke", x, 2.409, s * 0.639, 0.109, 0.774, 0.18)
    m.box("rose", x, 3.173, 0, 0.126, 0.207, 0.974, rear="route")


def desk_wings(m):
    # Angle the side consoles toward the seat. Keep IR's moving levers clear.
    m.group = "CAB_INTERIOR_1"
    for s in SIDES:
        m.box("slate", 3.674, 1.869, 1.237 * s, 0.542, 0.083, 0.422)
        m.box("rimlight", 3.46, 2.076, 1.216 * s, 0.16, 0.382, 0.443)

        def screen(col, a, b, lo, hi, offset, s=s):
            m.face(
                col,
                *[
                    (3.54 + 0.635 * (z - 0.94) + offset, y, z * s)
                    for z, y in ((a, lo), (b, lo), (b, hi), (a, hi))
                ],
                reverse=s > 0,
            )

        screen("mask", 0.94, 1.45, 1.901, 2.269, 0)
        screen("screen", 0.985, 1.404, 1.958, 2.218, 0.009)
        for n, col in enumerate(("green", "yellow", "ruby", "aqua")):
            a = 1.003 + 0.095 * n
            screen(col, a, a + 0.067, 1.92, 1.945, 0.012)
            screen(
                "iron",
                1.02,
                1.36 - 0.039 * n,
                2.01 + n * 0.044,
                2.027 + n * 0.044,
                0.02,
            )
        for j, col in enumerate(("red", "nickel", "yellow")):
            m.cylinder(
                col, 3.829, 1.939, s * (1.09 + j * 0.104), 0.035, 0.065, True, 10
            )
