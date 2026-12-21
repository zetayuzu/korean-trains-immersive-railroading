"""GT26CW-2. Bodywork is dimensioned in sixteenths, running gear in metres."""

import math

from korean_trains_immersive_railroading.geometry.mesh import SIDES
from korean_trains_immersive_railroading.geometry.voxel import Grid
from korean_trains_immersive_railroading.parts.markings import NUMBER, relief


def side(m, paint, x, y, z, width, height, sign):
    dx = sign * width / 2
    m.face(
        paint,
        (x - dx, y - height / 2, z),
        (x + dx, y - height / 2, z),
        (x + dx, y + height / 2, z),
        (x - dx, y + height / 2, z),
    )


def end(m, paint, x, y, z, width, height, sign=-1):
    dz = -sign * width / 2
    m.face(
        paint,
        (x, y - height / 2, z - dz),
        (x, y - height / 2, z + dz),
        (x, y + height / 2, z + dz),
        (x, y + height / 2, z - dz),
    )


def cab_shell(g):
    b, p = g.fill, g.pair
    # Hollow double skin, visible mint liner and stepped roof.
    for y, h, paint in [(28, 35, "royal"), (35, 41, "china"), (41, 60, "scarlet")]:
        p(paint, -144, -110, y, h, 24, 25)
        for x in (-144, -111):
            b(paint, x, x + 1, y, h, -24, 24)
    b("mint", -143, -111, 28, 60, -24, 24)
    b(None, -142, -112, 28, 60, -23, 23)
    for i, w in enumerate((25, 23, 21, 19, 17, 15, 12, 9)):
        b("crimson", -145, -109, 60 + i, 61 + i, -w, w)
        b("scarlet", -144, -110, 60 + i, 61 + i, -w + 1, w - 1)
        if i < 6:
            b("mint", -142, -112, 60 + i, 61 + i, 2 - w, w - 2)
    b("graphite", -138, -116, 68, 69, -9, 9)
    b("steel", -138, -116, 69, 70, -9, 9)
    b("oil", -138, -116, 69, 70, -8, 8)
    b("nickel", -138, -116, 70, 71, -9, 9)
    for x in range(-137, -116, 3):
        p("iron", x, x + 1, 69, 70, 8, 9)
    # Windshields. The front has a second pair above the short hood.
    for x in (-144, -112):
        spans = [(15, 23, 44, 56)]
        if x == -144:
            spans.append((2, 12, 49, 57))
        for lo, hi, a, c in spans:
            p("wine", x, x + 2, a - 1, c + 1, lo - 1, hi + 1)
            p("soot", x, x + 2, a, c, lo, hi)
            p(None, x, x + 2, a + 1, c - 1, lo + 1, hi - 1)
        visor = x - 1 if x == -144 else x + 2
        p("crimson", visor, visor + 1, 56, 57, 14, 24)
    p("crimson", -147, -144, 57, 58, 1, 13)
    p("soot", -147, -144, 58, 59, 1, 13)
    # Side glazing, drip sill, covers and a narrow vertical slider.
    p("crimson", -141, -112, 43, 57, 23, 25)
    p("rubber", -140, -113, 44, 56, 23, 25)
    p(None, -139, -114, 45, 55, 23, 25)
    for x in (-128, -125):
        p("steel", x, x + 1, 45, 55, 23, 25)
    p("wine", -142, -112, 43, 44, 25, 26)
    p("scarlet", -142, -111, 56, 57, 25, 27)
    p("steel", -137, -124, 35, 41, 25, 26)
    p("china", -137, -124, 36, 41, 25, 26)
    # Cab shades project beyond the window posts, with a return at both ends.
    p("scarlet", -141, -112, 57, 58, 25, 28)
    p("wine", -141, -112, 56, 57, 27, 28)
    for x in (-141, -114):
        p("crimson", x, x + 2, 54, 57, 25, 27)
    for i in range(5):
        p("wine", -122 + 2 * i, -121 + 2 * i, 41, 43, 25, 26)
    # Short hood, with rounded corners stepped back from its centre.
    for i in range(4):
        x = -155 + i
        w = 10 + i
        for y, h, color in ((28, 35, "royal"), (35, 41, "china"), (41, 46, "scarlet")):
            b(color, x, -144, y, h, -w, w)
        b("coral", x, -144, 46, 47, -w + 1, w - 1)
    b("scarlet", -154, -144, 47, 48, -10, 10)
    b("crimson", -151, -146, 48, 49, -6, 6)
    b("china", -153, -152, 48, 50, -2, 2)
    b("red", -153, -152, 49, 50, -1, 1)
    p("wine", -151, -147, 44, 45, 13, 14)
    p("crimson", -156, -155, 42, 44, 8, 10)
    # Chamfered number-board hoods flank the stacked headlamps.
    # Number boards, lamps and the twin chime above them.
    p("crimson", -146, -144, 59, 65, 2, 12)
    p("soot", -147, -145, 59, 64, 2, 11)
    p("crimson", -147, -145, 64, 65, 2, 11)
    p("wine", -147, -146, 59, 60, 10, 11)
    p("wine", -147, -146, 63, 64, 10, 11)
    b("wine", -146, -144, 58, 65, -2, 2)
    for y in (58, 61):
        b("steel", -147, -146, y, y + 3, -2, 2)
        b("soot", -148, -147, y, y + 3, -1, 1)
    b("iron", -144, -141, 65, 67, -6, 6)
    # Marker lights and recesses under the cab eaves.
    p("wine", -145, -144, 57, 60, 18, 22)
    p("graphite", -146, -145, 57, 60, 18, 21)
    p("red", -147, -146, 58, 59, 19, 20)
    # End access door with separate hinges and lower panels.
    for x in (-145, -110):
        for z in (14, 23):
            b("wine", x, x + 1, 28, 44, z, z + 1)
        for y in (30, 39, 53):
            b("steel", x, x + 1, y, y + 2, 22, 23)
        b("nickel", x, x + 1, 39, 40, 15, 18)


def hood(g):
    b, p = g.fill, g.pair
    b("shade", -110, 147, 28, 61, -15, 15)
    b("royal", -110, 147, 28, 35, -15, 15)
    # Full-height compartment doors with recessed joints and catches.
    for x in range(-110, 146, 8):
        p("china", x, x + 8, 35, 60, 15, 16)
        p("royal", x, x + 8, 28, 35, 15, 16)
        if x % 16 == 2:
            p("seam", x, x + 1, 35, 60, 15, 16)
            p("blue_edge", x, x + 1, 28, 35, 15, 16)
            for y in (36, 56):
                p("dull", x, x + 1, y, y + 2, 16, 17)
        p("slate", x + 5, x + 6, 37, 39, 16, 17)
        p("nickel", x + 5, x + 6, 39, 40, 16, 17)
        p("shade", x + 1, x + 7, 35, 36, 15, 16)
    # Trailing red wedge wraps around the upper end of the locomotive.
    for i in range(18):
        p("scarlet", 142 - 2 * i, 147, 42 + i, 43 + i, 15, 16)
    b("crimson", 146, 147, 42, 61, -16, 16)
    b("royal", 146, 147, 28, 35, -16, 16)
    b("china", 146, 147, 35, 42, -16, 16)
    b("royal", -110, 146, 60, 62, -15, 15)
    b("blue_edge", -110, 146, 62, 64, -13, 13)
    b("sky", -110, 146, 64, 65, -11, 11)
    for x in range(-105, 145, 16):
        b("navy", x, x + 1, 64, 65, -11, 11)
    # Dynamic brake blister, intake grilles and radiator shutters.
    p("china", -92, -54, 43, 59, 16, 18)
    p("seam", -91, -55, 59, 61, 15, 19)
    p("navy", -90, -56, 61, 63, 13, 18)
    p("royal", -88, -58, 63, 64, 13, 16)
    for x, stop, y, top, z in (
        (-106, -94, 36, 54, 16),
        (-90, -56, 47, 59, 18),
        (77, 144, 29, 42, 16),
    ):
        p("oil", x, stop, y, top, z - 1, z)
        for start in range(x + 1, stop, 2):
            p("slate", start, start + 1, y, top, z, z + 1)
        for start in range(x, stop, 9):
            p("graphite", start, start + 1, y, top, z, z + 2)
        for h in range(y, top, 4):
            p("iron", x, stop, h, h + 1, z + 1, z + 2)
        for h in (y - 1, top):
            p("dull", x, stop, h, h + 1, z, z + 2)
    for x in (-50, -40, 60, 69):
        for y in range(44, 55, 2):
            p("seam", x, x + 7, y, y + 1, 16, 17)
    b("iron", -42, -34, 65, 68, -7, 7)
    b("soot", -41, -35, 67, 68, -6, 6)
    for i in (0, 1):
        b("graphite", 147, 148, 49 + i * 4, 53 + i * 4, -2, 2)
        b("bulb", 148, 149, 50 + i * 4, 52 + i * 4, -1, 1)
    for y in range(33, 61, 4):
        p("steel", 147, 149, y, y + 1, 10, 15)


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
    for x in range(-108, 151, 16):
        p("navy", x, x + 1, 26, 44, 24, 25)
        p("royal", x, x + 1, 32, 44, 24, 25)
        p("sky", x, x + 2, 26, 29, 24, 25)
    p("sky", -108, 150, 43, 44, 24, 25)
    # Ladder opening and raised rail alongside the intake.
    p(None, -91, -70, 42, 45, 24, 25)
    p("sky", -91, -70, 46, 47, 24, 25)
    p("royal", -76, -75, 42, 46, 24, 25)
    for x in (-92, -71):
        p("royal", x, x + 1, 42, 47, 24, 25)
    for x in (-62, -55):
        p("navy", x, x + 1, 13, 28, 24, 25)
    for y in (13, 18, 23):
        p("steel", -61, -55, y, y + 1, 24, 25)
    # On 7315 a single rail runs above an open walkway.
    for x in range(-107, 150, 16):
        p("steel", x, x + 1, 27, 29, 24, 25)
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
        # Outboard handrail and recessed stair well.
        both("navy", 157, 158, 16, 41, 23, 24)
        both("sky", 157, 158, 40, 41, 17, 24)
        both("royal", 149, 150, 21, 44, 24, 25)
        both("sky", 146, 150, 43, 44, 24, 25)
        both("sky", 149, 150, 14, 21, 25, 26)
        if s < 0:
            # One continuous handrail from each hood corner to the outer step.
            both("sky", 157, 158, 40, 41, 10, 18)
            both("royal", 155, 158, 40, 41, 10, 11)
            both("sky", 155, 156, 40, 43, 9, 11)
        else:
            both("navy", 158, 159, 22, 41, 16, 17)
            full("sky", 158, 159, 40, 41, -16, 16)
            both("royal", 158, 159, 27, 40, 5, 6)
        both("graphite", 159, 160, 14, 17, 5, 7)


def bogie(m, name, x, spacing):
    # All castings and brake rigging turn with the truck, never with the wheels.
    truck = m.translated((x, 0, 0))
    truck.group = "BOGEY_" + name
    truck.box("grease", 0, 1.049, 0, 4.704, 0.312, 1.74)
    truck.cylinder("brake", 0, 1.279, 0, 0.534, 0.19, True)
    for s in SIDES:
        truck.box("cast", 0, 0.887, s * 1.054, 4.919, 0.249, 0.344)
        truck.box("brake", 0, 1.019, s * 1.105, 4.953, 0.062, 0.283)
        # Stepped sand line and the low equalizer follow the bogie, not the frame.
        for t in SIDES:
            for step in range(5):
                truck.box(
                    "wear",
                    t * (2.44 - 0.045 * step),
                    0.823 - 0.108 * step,
                    s * 0.932,
                    0.062,
                    0.136,
                    0.068,
                )
            truck.box("steel", t * 2.263, 0.32, s * 0.904, 0.083, 0.103, 0.101)
            truck.box("cast", t * 2.38, 1.10, s * 1.02, 0.18, 0.224, 0.32)
            truck.box("wear", t * 2.38, 1.18, s * 1.19, 0.097, 0.061, 0.09)
        for i in (-1, 0, 1):
            axle = truck.translated((i * spacing, 0.508, 0))
            axle.box("grease", 0, 0.196, s * 1.074, 0.557, 0.497, 0.32)
            for r, w, z, c in (
                (0.244, 0.28, 1.146, "brake"),
                (0.196, 0.09, 1.32, "cast"),
                (0.142, 0.06, 1.38, "cast"),
                (0.089, 0.038, 1.421, "grease"),
            ):
                axle.cylinder(c, 0, 0, s * z, r, w, steps=12)
            for k in range(6):
                a = k * math.pi / 3
                axle.cylinder(
                    "dull",
                    0.168 * math.cos(a),
                    0.168 * math.sin(a),
                    s * 1.377,
                    0.023,
                    0.035,
                    steps=6,
                )
            # A split axle-box cover, keeper and inspection marks.
            axle.box("grease", 0, -0.202, s * 1.221, 0.46, 0.084, 0.261)
            for edge in SIDES:
                axle.box("brake", 0.275 * edge, 0.044, s * 1.218, 0.051, 0.418, 0.158)
                axle.box("wear", 0.264 * edge, -0.128, s * 1.299, 0.086, 0.055, 0.063)
            axle.box("steel", 0, 0.284, s * 1.253, 0.40, 0.063, 0.108)
            axle.box("grease", 0, 0.351, s * 1.257, 0.335, 0.072, 0.066)
            axle.box("brass", -0.103, 0.345, s * 1.299, 0.073, 0.035, 0.033)
            # Horizontal air cylinder, end caps and piston. Mirror the end trucks.
            t = 1 if name == "FRONT" else -1
            axle.box("grease", 0, 0.53, s * 1.221, 0.32, 0.21, 0.153)
            for u, radius, length, color in (
                (-0.02, 0.14, 0.439, "brake"),
                (-0.203, 0.155, 0.038, "wear"),
                (0.165, 0.159, 0.042, "wear"),
                (0.218, 0.112, 0.075, "cast"),
                (0.281, 0.064, 0.079, "steel"),
                (0.392, 0.031, 0.158, "dull"),
            ):
                axle.cylinder(
                    color,
                    t * u,
                    0.56,
                    s * 1.32,
                    radius,
                    length,
                    steps=10,
                    longitudinal=True,
                )
            axle.box(
                "wear", t * 0.451, 0.395, s * 1.332, 0.057, 0.41, 0.077, -t * 0.115
            )
            # Air pipe comes down behind the flange, outboard of the cast beam.
            axle.box("hose", -0.30 * t, 0.583, s * 1.179, 0.064, 0.239, 0.086)
            axle.box("wear", -0.241 * t, 0.583, s * 1.229, 0.169, 0.063, 0.11)
            axle.box("brass", -0.271 * t, 0.475, s * 1.185, 0.086, 0.069, 0.101)
            axle.box("steel", 0.433 * t, 0.56, s * 1.375, 0.089, 0.093, 0.069)
            axle.box("brake", 0, -0.193, s * 1.178, 1.077, 0.064, 0.077)
            for t in SIDES:
                axle.box("rubber", t * 0.513, 0, s * 0.805, 0.073, 0.324, 0.15)
                axle.box("cast", t * 0.502, 0.107, s * 0.99, 0.105, 0.178, 0.407)
                axle.box(
                    "brake", t * 0.487, 0.028, s * 1.185, 0.078, 0.533, 0.098, t * 0.073
                )
                axle.cylinder(
                    "steel", t * 0.457, -0.193, s * 1.226, 0.048, 0.069, steps=8
                )
        for i in SIDES:
            bay = truck.translated((i * spacing / 2, 0, 0))
            bay.box("grease", 0, 0.772, s * 1.197, 0.85, 0.348, 0.117)
            # Two dark pockets below the bolster. Show leaf edges and central band.
            for j in range(4):
                bay.box(
                    "cast" if j % 2 else "wear",
                    0,
                    0.638 + j * 0.048,
                    s * 1.29,
                    0.542 + j * 0.065,
                    0.032,
                    0.093,
                )
            bay.box("brake", 0, 0.763, s * 1.333, 0.103, 0.318, 0.114)
            bay.box("grease", 0, 1.108, s * 1.092, 0.522, 0.13, 0.316)
            bay.box("wear", 0, 1.219, s * 1.088, 0.604, 0.092, 0.311)
            for edge in SIDES:
                bay.box("steel", edge * 0.214, 1.185, s * 1.25, 0.057, 0.137, 0.058)
            for y, length in ((0.573, 0.663), (0.842, 0.99), (0.965, 1.13)):
                bay.box(
                    "wear" if y == 0.965 else "brake",
                    0,
                    y,
                    s * 1.299,
                    length,
                    0.058,
                    0.135,
                )
            for t in SIDES:
                bay.box(
                    "cast",
                    t * 0.402,
                    0.769,
                    s * 1.302,
                    0.13,
                    0.419,
                    0.132,
                    t * 0.241,
                )
                bay.box(
                    "wear", t * 0.482, 0.87, s * 1.405, 0.086, 0.607, 0.077, t * 0.457
                )
                for u, y in ((0.253, 0.566), (0.698, 1.166)):
                    bay.cylinder("brake", t * u, y, s * 1.434, 0.069, 0.095, steps=8)
                    bay.cylinder("steel", t * u, y, s * 1.489, 0.032, 0.033, steps=6)


def roof_equipment(m):
    # Paired fan grilles on the cab cooler.
    for s in SIDES:
        z = s * 0.263
        m.cylinder("iron", -7.947, 4.442, z, 0.227, 0.027, True, 16)
        for i in range(-3, 4):
            m.box(
                "dull",
                -7.947 + 0.055 * i,
                4.464,
                z,
                0.021,
                0.019,
                0.427 - 0.018 * i * i,
            )
        # A stepped throat and open flared bell facing the short hood.
        horn = m.translated((0, 4.137, s * 0.241))
        horn.cylinder("iron", -8.979, 0, 0, 0.074, 0.408, steps=12, longitudinal=True)

        def ring(x, radius):
            return [
                (
                    x,
                    radius * math.cos(i * math.pi / 6),
                    radius * math.sin(i * math.pi / 6),
                )
                for i in range(12)
            ]

        mouth = ring(-9.398, 0.139)
        inner = ring(-9.398, 0.115)
        horn.join("graphite", mouth, ring(-9.126, 0.061))
        horn.join("iron", inner, mouth)
        horn.join("black", inner, ring(-9.197, 0.044), reverse=True)
        horn.cylinder("soot", -9.188, 0, 0, 0.046, 0.023, steps=12, longitudinal=True)


def body(m):
    shell = Grid()
    cab_shell(shell)
    hood(shell)
    shell.export(m, "SHELL_1")
    for s in SIDES:
        depth = 25 / 16 * s
        relief(m, (-8.156, 2.405, s * 1.625), 0.66, "soot", side=s, rows=NUMBER)
        relief(m, (0.5, 3.138, s * 1.0), 3.18, "enamel", side=s)
        relief(m, (-9.1875, 3.844, s * 0.40625), 0.47, "white", rows=NUMBER)
        end(m, "safe" if s < 0 else "check", -9.944, 0.941, s * 0.843, 0.351, 0.163)
        # Wiper pivots and blades follow the top edges of the actual windows.
        for z, base, height in ((0.51, 3.16, 0.41), (1.24, 2.97, 0.53)):
            m.box("soot", -9.084, base + height, s * z, 0.10, 0.075, 0.118)
            for i in range(6):
                m.box(
                    "black",
                    -9.083,
                    base + height * (1 - (i + 0.5) / 6),
                    s * (z - 0.032 * i),
                    0.041,
                    height / 6 + 0.005,
                    0.042,
                )
            m.box("graphite", -9.105, base + 0.08, s * (z - 0.16), 0.04, 0.238, 0.037)
        m.box("steel", -9.048, 3.56, s * 1.33, 0.072, 0.042, 0.173)
        m.box("iron", -8.77, 3.46, s * 1.64, 0.044, 0.035, 0.225)
        m.box("black", -8.73, 3.35, s * 1.706, 0.054, 0.255, 0.134)
        m.box("nickel", -8.7, 3.35, s * 1.706, 0.01, 0.21, 0.093)
        for x in (-8.53, -7.62):
            m.box("steel", x, 2.693, s * 1.596, 0.095, 0.028, 0.018)
        for x in (-9.17, -6.715):
            m.box("iron", x, 2.43, depth, 0.047, 1.17, 0.05)
            for y in (1.89, 2.97):
                m.box(
                    "steel",
                    x + 0.055 if x < -7 else x - 0.055,
                    y,
                    depth,
                    0.16,
                    0.044,
                    0.05,
                )
        # Deep openings remain visible from either camera direction.
        m.group = "SHELL_2_ALPHA"
        for x, z, w, h, y in (
            (-8.963, 1.19, 0.38, 0.63, 3.125),
            (-6.934, 1.19, 0.38, 0.63, 3.125),
            (-8.963, 0.4375, 0.51, 0.38, 3.3125),
        ):
            end(m, "glass", x, y, z * s, w, h)
            end(m, "glass", x, y, z * s, w, h, 1)
        for t in SIDES:
            side(m, "glass", -7.906, 3.125, s * 1.477, 1.566, 0.633, t)
        m.group = "SHELL_1"
    roof_equipment(m)
    end(m, "warning", -9.695, 2.067, 0, 0.3, 0.113)
    relief(m, (-9.6875, 2.375, 0), 1.147, "enamel")
    # Roof fan guards, blades and bosses.
    for x in (-4.95, -4.03, 5.73, 6.95, 8.17):
        r = 0.444 if x < 0 else 0.591
        for radius, y, color, h in (
            (r, 4.09, "slate", 0.087),
            (r * 0.9, 4.13, "soot", 0.032),
            (0.133, 4.18, "steel", 0.082),
        ):
            m.cylinder(color, x, y, 0, radius, h, True, 24)
        for i in range(1, 14):
            z = r * (i - 7) / 8
            w = math.sqrt(r * r - z * z)
            m.box("dull", x, 4.165, z, 1.86 * w, 0.029, 0.023)
        for s in SIDES:
            m.box("graphite", x + s * r * 0.365, 4.167, 0, 0.041, 0.041, r * 1.69)
    for i in (1, 2):
        m.group = f"HEADLIGHT_{i}_0xFFF4DE"
        m.box("bulb", -9.262, 3.719 + (i - 1) * 0.1875, 0, 0.03, 0.124, 0.117)
    m.group = "EXHAUST_1"
    m.box("black", -2.375, 4.259, 0, 0.31, 0.018, 0.70)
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
        m.box("sun", s * 10.044, 1.311, 0, 0.047, 0.037, 1.99)
        for t in SIDES:
            m.box("royal", s * 10.01, 1.33, t * 0.89, 0.103, 0.095, 0.057)
            m.box("royal", s * 10.04, 1.214, t * 0.973, 0.047, 0.21, 0.046)
            # Paired air lines form hanging loops with a brass cock at each end.
            for n in (0, 1):
                for i in range(15):
                    a = i * math.pi / 14
                    m.box(
                        "hose" if n == 0 else "black",
                        s * (10.076 + (0.19 - 0.07 * n) * math.sin(a)),
                        1.066 - (0.673 - 0.106 * n) * math.sin(a),
                        t * (0.351 + 0.195 * n + 0.076 * math.cos(a)),
                        0.052,
                        0.058 + 0.118 * abs(math.cos(a)),
                        0.048,
                    )
                for e1 in SIDES:
                    z = t * (0.351 + 0.195 * n + 0.076 * e1)
                    m.box("iron", s * 10.058, 1.089, z, 0.13, 0.126, 0.072)
                    m.box(
                        "brass" if n else "steel",
                        s * 10.104,
                        1.039,
                        z,
                        0.081,
                        0.064,
                        0.066,
                    )
            for i in range(7):
                m.box(
                    "rubber",
                    s * (10.162 + 0.033 * i),
                    0.618 - 0.031 * i,
                    t * (0.298 - 0.039 * i),
                    0.06,
                    0.116,
                    0.07,
                )
            m.box("nickel", s * 10.347, 0.461, t * 0.067, 0.069, 0.094, 0.103)
    m.group = "FUEL_TANK"
    tank = Grid()
    for y in range(6, 21):
        w = min(19, 13 + y - 6, 14 + 20 - y)
        tank.fill("graphite", -50, 51, y, y + 1, -w, w)
    tank.pair("iron", -47, -23, 7, 18, 15, 21)
    tank.pair("slate", -46, -24, 8, 17, 21, 22)
    tank.pair("oil", -36, -35, 8, 17, 21, 22)
    tank.export(m, "FUEL_TANK")
    for s in SIDES:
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
    m.group = "ENGINE_BLOCK"
    m.box("iron", -0.6, 2.15, 0, 3.35, 1.13, 1.22)


def cab_fittings(m):
    m.group = "CAB_INTERIOR_1"
    b = m.box
    # Rear electric cabinet, conduit and ceiling luminaires.
    b("sage", -7.093, 2.853, 0, 0.167, 2.16, 1.73)
    for s in SIDES:
        b("mint", -7.19, 2.81, s * 0.411, 0.045, 1.93, 0.788)
        for i in range(7):
            b("pine", -7.217, 2.07 + i * 0.053, s * 0.411, 0.017, 0.026, 0.53)
        b("steel", -7.237, 2.8, s * 0.107, 0.056, 0.21, 0.042)
        b("sage", -7.918, 3.748, s * 1.272, 1.776, 0.106, 0.167)
        b("pine", -7.967, 3.939, s * 0.522, 1.29, 0.061, 0.242)
        b("white", -7.967, 3.901, s * 0.522, 1.17, 0.036, 0.15)
        b("trim", -7.936, 2.783, s * 1.384, 1.694, 0.056, 0.128)
        b("sage", -8.756, 2.203, s * 1.17, 0.086, 0.766, 0.42)
        b("pine", -8.708, 2.419, s * 1.17, 0.027, 0.032, 0.343)
        b("slate", -8.689, 2.348, s * 1.164, 0.026, 0.031, 0.154)
        b("oil", -8.709, 3.664, s * 1.147, 0.134, 0.07, 0.454)
        b("sage", -7.39, 2.148, s * 1.25, 0.45, 0.13, 0.055)
    b("pine", -8.816, 2.262, 0.244, 0.119, 0.94, 1.29)
    b("trim", -8.711, 2.741, 0.244, 0.291, 0.054, 1.43)
    b("sage", -8.72, 2.877, 0.52, 0.17, 0.213, 0.625)
    for i in range(6):
        b("oil", -8.631, 2.89, 0.307 + i * 0.081, 0.064, 0.104, 0.051)


def control_stand(m):
    b = m.box
    # Narrow pedestal leaves the forward window clear.
    b("pine", -8.422, 2.311, -0.32, 0.873, 1.113, 0.541)
    b("graphite", -8.408, 2.457, -0.602, 0.836, 0.772, 0.118)
    b("oil", -8.456, 2.993, -0.398, 0.799, 0.347, 0.661)
    b("steel", -8.467, 3.162, -0.398, 0.817, 0.023, 0.668)
    b("slate", -8.242, 2.981, -0.742, 0.333, 0.295, 0.048)
    for i, x in enumerate((-8.35, -8.171)):
        m.cylinder("soot", x, 3.005, -0.78, 0.086, 0.05, steps=16)
        m.cylinder("nickel", x, 3.005, -0.811, 0.07, 0.022, steps=16)
        m.cylinder("white", x, 3.005, -0.825, 0.063, 0.009, steps=16)
        for j in range(9):
            a = math.radians(30 + j * 15)
            b(
                "black",
                x + 0.051 * math.cos(a),
                3.005 + 0.051 * math.sin(a),
                -0.832,
                0.006,
                0.01,
                0.006,
            )
        b("red", x, 3.02, -0.836, 0.007, 0.051, 0.007, 0.028 * (-1) ** i)
        m.cylinder("oil", x, 3.005, -0.839, 0.009, 0.011, steps=8)
    # Speedometer surround and recessed indicator panel.
    b("iron", -8.814, 3.337, -0.858, 0.154, 0.084, 0.13)
    for x, radius, depth, c in (
        (-8.718, 0.126, 0.114, "rubber"),
        (-8.659, 0.119, 0.022, "iron"),
        (-8.645, 0.106, 0.012, "black"),
    ):
        m.cylinder(c, x, 3.337, -0.858, radius, depth, steps=24, longitudinal=True)
    b("oil", -8.687, 3.266, -0.583, 0.123, 0.18, 0.343)
    for y in (3.205, 3.33):
        b("iron", -8.618, y, -0.576, 0.023, 0.019, 0.262)
    b("graphite", -8.756, 3.207, -0.756, 0.123, 0.205, 0.147)
    b("black", -8.44, 3.272, -0.508, 0.382, 0.198, 0.325)
    b("graphite", -8.446, 3.265, -0.338, 0.35, 0.163, 0.035)
    b("steel", -8.24, 3.278, -0.514, 0.032, 0.176, 0.295)
    end(m, "monitor", -8.22, 3.294, -0.514, 0.26, 0.112, 1)
    for i in range(4):
        b("iron", -8.21, 3.214, -0.601 + i * 0.054, 0.03, 0.026, 0.044)
    # Shelf and mounting slots on the brake side.
    b("slate", -8.038, 3.009, -0.392, 0.04, 0.292, 0.588)
    for i in range(6):
        b("oil", -8.013, 3.099 - i * 0.034, -0.31, 0.022, 0.018, 0.29)
    for z in (-0.656, -0.132):
        for y in (2.901, 3.114):
            b("nickel", -8.011, y, z, 0.017, 0.027, 0.027)
    b("dull", -8.431, 3.275, -0.681, 0.309, 0.173, 0.028)
    side(m, "volts", -8.431, 3.319, -0.699, 0.238, 0.061, -1)
    for i, c in enumerate(("green", "red", "amber", "green")):
        m.cylinder("rubber", -8.532 + 0.066 * i, 3.233, -0.714, 0.031, 0.048, steps=8)
        m.cylinder(c, -8.532 + 0.066 * i, 3.233, -0.742, 0.019, 0.017, steps=8)
    b("oil", -8.7, 2.042, -0.671, 0.26, 0.35, 0.177)
    for i in range(6):
        b("steel", -8.704, 2.165 - 0.045 * i, -0.764, 0.197, 0.018, 0.014)
    # Enamel equipment plates and recessed rows on the black control stand.
    b("black", -8.395, 2.491, -0.671, 0.81, 0.694, 0.04)
    for x in (-8.76, -8.445, -8.071):
        for y in (2.189, 2.794):
            m.cylinder("steel", x, y, -0.704, 0.014, 0.027, steps=6)
    for x, y, label in ((-8.273, 2.747, "caution"), (-8.274, 2.568, "power")):
        b("steel", x, y, -0.702, 0.284, 0.122, 0.019)
        side(m, label, x, y, -0.713, 0.268, 0.11, -1)
    for y in (2.223, 2.439):
        b("steel", -8.231, y, -0.704, 0.331, 0.017, 0.035)
    for i in range(4):
        for j in range(2):
            x = -8.357 + 0.075 * i
            y = 2.276 + 0.111 * j
            m.cylinder("iron", x, y, -0.71, 0.028, 0.042, steps=8)
            b("white", x, y, -0.746, 0.017, 0.019, 0.042, 0.007 * (-1) ** i)
    brake_rack(m)


def brake_rack(m):
    # Cast automatic valve above the smaller independent brake.
    b = m.box
    b("pine", -7.956, 2.435, -0.449, 0.197, 0.086, 0.429)
    b("graphite", -7.954, 1.852, -0.449, 0.208, 0.132, 0.409)
    b("sage", -8.035, 2.611, -0.44, 0.157, 0.412, 0.486)
    b("mint", -7.946, 2.646, -0.431, 0.039, 0.481, 0.47)
    for z in (-0.627, -0.227):
        for y in (2.449, 2.838):
            m.cylinder("iron", -7.917, y, z, 0.016, 0.024, steps=6, longitudinal=True)
    for z in (-0.562, -0.441, -0.32):
        m.cylinder("iron", -7.924, 2.12, z, 0.026, 0.61, True, 8)
        for y in (1.86, 2.261, 2.409):
            m.cylinder("brass", -7.924, y, z, 0.04, 0.061, True, 8)
    for x, y, z, size in ((-7.991, 2.818, -0.548, 1), (-8.046, 2.574, -0.598, 0.81)):
        valve = m.translated((x + 0.096, y - 0.117, z))
        for h, r, w, c in (
            (0, 0.127, 0.158, "sage"),
            (-0.058, 0.144, 0.028, "pine"),
            (0.041, 0.146, 0.029, "mint"),
            (0.079, 0.099, 0.059, "sage"),
        ):
            valve.cylinder(c, 0, h * size, 0, r * size, w * size, True, 10)
        for i in range(6):
            a = i * math.pi / 3
            valve.cylinder(
                "iron",
                0.122 * size * math.cos(a),
                0.063 * size,
                0.122 * size * math.sin(a),
                0.012,
                0.022,
                True,
                6,
            )
        for u, r, w, c in (
            (0.115, 0.062, 0.086, "mint"),
            (0.167, 0.038, 0.042, "pine"),
            (0.191, 0.026, 0.019, "black"),
        ):
            valve.cylinder(
                c, u * size, -0.014, 0, r * size, w * size, steps=8, longitudinal=True
            )
        m.cylinder("steel", x, y - 0.023, z, 0.094, 0.031, True, 12)
        m.cylinder("nickel", x, y + 0.029, z, 0.057, 0.061, True, 8)
