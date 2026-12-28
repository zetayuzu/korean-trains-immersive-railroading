"""Walkways, air lines and fuel tank in fixed frame coordinates."""

from korean_trains_immersive_railroading.geometry.mesh import SIDES
from korean_trains_immersive_railroading.geometry.voxel import Grid

from .pipe import pipe


def deck(g):
    b, p = g.fill, g.pair
    b("graphite", -150, 150, 22, 27, -23, 23)
    b("slate", -151, 151, 27, 28, -24, 24)
    b("oil", -144, -110, 27, 28, -24, 24)
    for x in range(-139, -114, 3):
        b("graphite", x, x + 1, 27, 28, -8, 8)
    p("navy", -151, 151, 23, 25, 23, 24)
    p("royal", -151, 151, 25, 27, 23, 25)
    for x in range(-141, 149, 16):
        p("blue_edge", x, x + 1, 23, 26, 24, 25)
    for x in (-62, -55):
        p("navy", x, x + 1, 13, 28, 24, 25)
    for y in (13, 18, 23):
        p("steel", -61, -55, y, y + 1, 24, 25)
    for s in SIDES:

        def mirror(fn, c, a, h, *args, s=s):
            fn(c, *((a, h) if s > 0 else (-h, -a)), *args)

        def full(*a):
            mirror(b, *a)

        def both(*a):
            mirror(p, *a)

        full("navy", 150, 159, 23, 28, -17, 17)
        full("royal", 156, 159, 7, 24, -17, 17)
        full("blue_edge", 158, 160, 23, 26, -17, 17)
        full("iron", 158, 160, 6, 8, -17, 17)
        full("soot", 158, 160, 11, 19, -5, 5)
        full("blue_edge", 159, 160, 20, 21, -17, 17)
        full("navy", 159, 160, 6, 8, -16, 16)
        full("steel", 160, 161, 6, 7, -16, 16)
        full("graphite", 159, 161, 6, 7, -15, 15)
        full("iron", 161, 162, 6, 7, -9, 9)
        both("oil", 160, 161, 24, 28, 5, 9)
        both("steel", 161, 162, 24, 28, 6, 8)
        both("bulb", 162, 163, 25, 27, 6, 8)
        both("navy", 160, 161, 7, 9, 6, 16)
        both("grease", 161, 162, 7, 9, 7, 15)
        both("blue_edge", 159, 161, 17, 19, 5, 8)
        both("gold", 161, 162, 17, 19, 7, 8)
        for z in (6, 10, 14):
            both("steel", 161, 162, 6, 7, z, z + 1)
        for z in (7, 11):
            both("wear", 162, 163, 7, 8, z, z + 2)
            both("brass", 162, 163, 8, 9, z + 1, z + 3)
        # Steps down from the walkway, contrasting tread edges and stanchions.
        both("navy", 149, 151, 7, 27, 16, 24)
        both("navy", 157, 159, 6, 27, 16, 24)
        both("royal", 159, 160, 7, 24, 16, 17)
        both("blue_edge", 159, 160, 23, 24, 17, 24)
        both("blue_edge", 159, 160, 8, 9, 17, 24)
        for y in (10, 20):
            both("steel", 159, 160, y, y + 1, 17, 18)
            both("blue_edge", 159, 160, y, y + 1, 22, 23)
        for y in (7, 12, 17, 22, 27):
            both("graphite", 150, 157, y, y + 1, 17, 24)
            both("hazard", 150, 157, y, y + 1, 24, 25)


def frame_and_tank(m):
    frame = Grid()
    deck(frame)
    frame.export(m, "FRAME_1")
    for s in SIDES:
        m.box("steel", s * 10.037, 0.378, 0, 0.21, 0.040, 1.95)
        # Draft pocket, knuckle, lock pin and uncoupling lever.
        m.box("navy", s * 10.011, 1.068, 0, 0.16, 0.081, 0.594)
        m.box("cast", s * 10.075, 0.91, 0, 0.506, 0.20, 0.20)
        m.box("wear", s * 10.121, 0.908, 0, 0.075, 0.256, 0.306)
        m.box("brake", s * 10.27, 0.91, 0, 0.184, 0.272, 0.324)
        m.box("cast", s * 10.33, 0.912, -s * 0.129, 0.108, 0.225, 0.112)
        m.box("grease", s * 10.366, 0.921, 0, 0.026, 0.161, 0.133)
        m.box("wear", s * 10.3385, 0.91, s * 0.148, 0.11, 0.212, 0.133)
        m.cylinder("steel", s * 10.275, 1.074, s * 0.111, 0.048, 0.058, True, 8)

        pilot_lines(m, s)
    handrails(m)
    fuel_tank(m)


def handrails(m):
    # The rail climbs around the intake, then returns down either side of the ladder.
    for s in SIDES:
        z = s * 1.537

        def rail(*path, z=z):
            pipe(m, "sky", 0.029, *[(x, y, z) for x, y in path])

        rail(
            (-6.91, 2.65),
            (-5.81, 2.65),
            (-5.72, 2.68),
            (-5.51, 2.94),
            (-5.43, 2.97),
            (-4.61, 2.97),
            (-4.53, 2.93),
            (-4.32, 2.68),
            (-4.23, 2.65),
            (-4.03, 2.65),
            (-3.95, 2.61),
            (-3.91, 2.53),
            (-3.91, 1.68),
        )
        rail(
            (-3.4, 1.68),
            (-3.4, 2.53),
            (-3.36, 2.61),
            (-3.28, 2.65),
            (6.58, 2.65),
            (6.67, 2.62),
            (6.84, 2.42),
            (6.92, 2.4),
            (9.24, 2.4),
            (9.33, 2.36),
            (9.36, 2.27),
            (9.36, 1.29),
        )
        # Bases are bolted to the outside of the blue sill.
        for x, top in [
            (-6.01, 2.65),
            (-5.21, 2.97),
            (-4.68, 2.97),
            *[(-3.12 + i * 1.051, 2.65) for i in range(10)],
            (7.1, 2.4),
            (8.23, 2.4),
        ]:
            m.cylinder("navy", x, (1.53 + top) / 2, z, 0.027, top - 1.53, True, 8)
            m.cylinder("royal", x, 1.657, z, 0.041, 0.21, True, 8)
            m.box("blue_edge", x, 1.59, s * 1.521, 0.106, 0.152, 0.071)
        pipe(
            m,
            "iron",
            0.014,
            (-3.91, 2.53, z),
            (-3.78, 2.419, z),
            (-3.665, 2.39, z),
            (-3.53, 2.419, z),
            (-3.4, 2.53, z),
            steps=6,
        )
        for x in (-3.91, -3.4):
            m.cylinder("steel", x, 2.535, z, 0.039, 0.04, True, 8)
        # Separate grab irons at the short hood, with clear access to each step.
        pipe(
            m,
            "sky",
            0.03,
            (-9.47, 2.68, s * 0.763),
            (-9.785, 2.68, s * 0.763),
            (-9.85, 2.68, s * 0.834),
            (-9.85, 2.68, s * 1.414),
            (-9.85, 2.647, s * 1.49),
            (-9.85, 2.563, s * 1.535),
            (-9.85, 1.093, s * 1.535),
            (-9.85, 1.011, s * 1.45),
        )
        pipe(
            m,
            "sky",
            0.029,
            (-9.0, 2.71, s * 1.445),
            (-9.244, 2.71, z),
            (-9.311, 2.672, z),
            (-9.344, 2.6, z),
            (-9.344, 1.35, z),
        )
        pipe(m, "royal", 0.019, (-9.84, 2.68, s * 1.122), (-9.34, 1.74, s * 1.122))
        for x, y in ((-9.344, 1.35), (9.36, 1.29)):
            m.box("navy", x, y, s * 1.505, 0.091, 0.09, 0.125)
        m.cylinder("royal", 9.84, 2.013, s * 0.586, 0.031, 0.769, True, 8)

    pipe(
        m,
        "sky",
        0.03,
        (9.84, 1.011, -1.45),
        (9.84, 1.093, -1.537),
        (9.84, 2.298, -1.537),
        (9.84, 2.369, -1.49),
        (9.84, 2.4, -1.411),
        (9.84, 2.4, 1.411),
        (9.84, 2.369, 1.49),
        (9.84, 2.298, 1.537),
        (9.84, 1.093, 1.537),
        (9.84, 1.011, 1.45),
    )


def pilot_lines(m, s):
    # Fixed transverse pipe and elbow, then flexible hose pairs beneath the valves.
    pipe(m, "sun", 0.024, (10.035 * s, 1.317, -0.97), (10.035 * s, 1.317, 0.97))
    for t in SIDES:

        def run(color, r, *points, t=t):
            pipe(m, color, r, *[(s * x, y, t * z) for x, y, z in points])

        run(
            "blue_edge",
            0.023,
            (10.04, 1.29, 0.926),
            (10.04, 1.217, 0.846),
            (10.04, 1.217, 0.495),
            (10.04, 1.17, 0.43),
            (10.04, 1.09, 0.43),
        )
        for z in (0.317, 0.473, 0.91):
            m.box("royal", s * 10.014, 1.306, t * z, 0.11, 0.088, 0.046)
        for i in range(2):
            z = 0.432 + 0.141 * i
            m.cylinder(
                "iron",
                10.061 * s,
                1.041,
                t * z,
                0.062,
                0.191,
                steps=10,
                longitudinal=True,
            )
            m.box(
                "brass" if i else "steel",
                10.133 * s,
                1.088,
                t * (z + 0.031),
                0.051,
                0.102,
                0.033,
            )
            run(
                "hose",
                0.029,
                (10.139, 1.052, z),
                (10.191, 1.014, z + 0.013),
                (10.222, 0.902, z + 0.024),
                (10.228, 0.695, z + 0.032),
                (10.204, 0.542, z + 0.072),
                (10.127, 0.456, z + 0.118),
                (10.041, 0.456, z + 0.171),
            )
        run(
            "black",
            0.041,
            (10.133, 1.039, 0.298),
            (10.24, 0.963, 0.308),
            (10.28, 0.827, 0.319),
            (10.31, 0.689, 0.289),
            (10.333, 0.565, 0.19),
            (10.348, 0.51, 0.09),
        )
        m.cylinder("nickel", s * 10.346, 0.512, t * 0.09, 0.047, 0.104, steps=8)


def fuel_tank(m):
    m.group = "FUEL_TANK"
    # Flat top with a radiused lower shoulder, joined along the tank's length.
    section = [
        (0.375, 0.773),
        (0.399, 0.889),
        (0.455, 1.011),
        (0.564, 1.116),
        (0.704, 1.168),
        (1.094, 1.168),
        (1.187, 1.102),
        (1.225, 0.931),
    ]
    outline = section + [(y, -z) for y, z in reversed(section)]

    def cap(x):
        ring = [(x, y, z) for y, z in outline]
        for i in range(1, len(ring) - 1):
            m.face("iron", ring[0], ring[i], ring[i + 1], reverse=x > 0)
        return ring

    m.join("graphite", cap(-3.125), cap(3.1875), reverse=True)
    for s in SIDES:
        m.box("iron", -2.19, 0.801, s * 1.125, 1.402, 0.697, 0.382)
        m.box("slate", -2.19, 0.801, s * 1.335, 1.312, 0.618, 0.05)
        m.box("oil", -2.19, 0.801, s * 1.365, 0.02, 0.607, 0.02)
        for x in (-2.315, -2.063):
            m.box("steel", x, 0.941, s * 1.374, 0.047, 0.128, 0.012)
        for x, length, radius, c in (
            (1.08, 3.91, 0.137, "iron"),
            (-0.878, 0.09, 0.106, "graphite"),
            (3.042, 0.09, 0.106, "graphite"),
            (-0.59, 0.072, 0.15, "slate"),
            (2.74, 0.072, 0.15, "slate"),
        ):
            m.cylinder(
                c, x, 1.19, s * 1.23, radius, length, steps=12, longitudinal=True
            )
        m.cylinder("soot", -1.192, 1.106, s * 1.198, 0.126, 0.175)
        m.cylinder("crimson", -1.192, 1.106, s * 1.303, 0.09, 0.046, steps=10)
        pipe(
            m,
            "brake",
            0.028,
            (-0.891, 1.192, s * 1.23),
            (-1.009, 1.192, s * 1.23),
            (-1.085, 1.277, s * 1.23),
            (-1.24, 1.307, s * 1.23),
            (-1.51, 1.307, s * 0.97),
        )
