"""GT26CW-2. Cab and long hood, with gridded panels and faceted shoulders."""

import math

from korean_trains_immersive_railroading.geometry.mesh import SIDES
from korean_trains_immersive_railroading.geometry.voxel import Grid
from korean_trains_immersive_railroading.parts.coach import rounded_rect
from korean_trains_immersive_railroading.parts.markings import NUMBER, relief

from .pipe import pipe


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
    # Hollow double skin, visible mint liner and open window reveals.
    for y, h, paint in [(28, 35, "royal"), (35, 41, "china"), (41, 60, "scarlet")]:
        p(paint, -144, -110, y, h, 24, 25)
        for x in (-144, -111):
            b(paint, x, x + 1, y, h, -24, 24)
    b("mint", -143, -111, 28, 60, -24, 24)
    b(None, -142, -112, 28, 60, -23, 23)
    b("graphite", -138, -116, 68, 69, -9, 9)
    b("steel", -138, -116, 69, 70, -9, 9)
    b("oil", -138, -116, 69, 70, -8, 8)
    b("nickel", -138, -116, 70, 71, -9, 9)
    for x in range(-137, -116, 3):
        p("iron", x, x + 1, 69, 70, 8, 9)
    for x in (-144, -112):
        p(None, x, x + 2, 43, 57, 14, 24)
    p(None, -144, -142, 48, 58, 1, 13)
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
    b("iron", -144, -141, 65, 67, -6, 6)
    # Marker lights and recesses under the cab eaves.
    p("wine", -145, -144, 57, 60, 18, 22)
    p("graphite", -146, -145, 57, 60, 18, 21)
    p("red", -147, -146, 58, 59, 19, 20)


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
    b("crimson", 146, 147, 42, 61, -16, 16)
    b("royal", 146, 147, 28, 35, -16, 16)
    b("china", 146, 147, 35, 42, -16, 16)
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
        end(m, "safe" if s < 0 else "check", -9.944, 0.941, s * 0.843, 0.351, 0.163)
        for z, h, reach in ((0.49, 3.566, 0.408), (1.24, 3.488, 0.607)):
            m.box("soot", -9.048, h, s * z, 0.102, 0.054, 0.077)
            pipe(
                m,
                "black",
                0.014,
                (-9.073, h, s * z),
                (-9.073, h - reach + 0.026, s * (z - 0.167)),
            )
            m.box("rubber", -9.09, h - reach, s * (z - 0.151), 0.032, 0.031, 0.242)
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
        for t in SIDES:
            side(m, "glass", -7.906, 3.125, s * 1.477, 1.566, 0.633, t)
        m.group = "SHELL_1"
    roof(m)
    short_hood(m)
    windscreens(m)
    number_boards(m)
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
        m.cylinder(
            "bulb", -9.262, 3.719 + (i - 1) * 0.1875, 0, 0.063, 0.03, longitudinal=True
        )
    m.group = "EXHAUST_1"
    m.box("black", -2.375, 4.259, 0, 0.31, 0.018, 0.70)
    m.group = "ENGINE_BLOCK"
    m.box("iron", -0.6, 2.15, 0, 3.35, 1.13, 1.22)


def roof(m):
    def cover(x0, x1, shape, paint, lining):
        # Follow the shoulders across the centre line. The bottom closes the ceiling.
        def section(x):
            return [(x, y, -z) for y, z in shape] + [
                (x, y, z) for y, z in reversed(shape)
            ]

        a, b = section(x0), section(x1)
        for i in range(len(a)):
            m.face(paint if i else lining, a[i - 1], a[i], b[i], b[i - 1])
        for i in range(1, len(a) - 1):
            m.face(paint, a[0], a[i + 1], a[i])
            m.face(paint, b[0], b[i], b[i + 1])

    cover(
        -9.068,
        -6.84,
        [(3.75, 1.576), (3.801, 1.576), (4.196, 0.737), (4.25, 0.59)],
        "scarlet",
        "mint",
    )
    cover(
        -6.875,
        9.189,
        [(3.8125, 0.997), (3.888, 0.964), (3.998, 0.842), (4.063, 0.713)],
        "royal",
        "iron",
    )
    for s in SIDES:
        pipe(
            m, "crimson", 0.023, (-9.063, 3.779, s * 1.578), (-6.862, 3.779, s * 1.578)
        )
        # The white side panel sweeps up under the red rear corner.
        last = None
        for x, y in (
            (6.66, 3.82),
            (7.023, 3.793),
            (7.386, 3.67),
            (7.694, 3.504),
            (8.027, 3.29),
            (8.33, 3.007),
            (8.65, 2.639),
            (9.18, 2.639),
        ):
            lower = (x, y, s * 1.012)
            upper = (x, 3.835, s * 1.012)
            if last:
                m.face("scarlet", last[0], lower, upper, last[1], reverse=s < 0)
            last = (lower, upper)
        for x in (-5.94, -3.3, -1.08, 1.02, 3.124, 5.19, 8.72):
            pipe(
                m,
                "navy",
                0.013,
                (x, 3.817, s * 0.997),
                (x, 3.89, s * 0.963),
                (x, 4.0, s * 0.842),
                (x, 4.066, s * 0.713),
                (x, 4.066, 0),
                steps=6,
            )


def short_hood(m):
    def edge(y, inset=0):
        corners = [
            (-9.6875 + inset, 0.625 - inset),
            (-9.67 + inset, 0.706 - inset),
            (-9.612 + inset, 0.773 - inset),
            (-9.521 + inset, 0.808 - inset),
            (-9.0, 0.808 - inset),
        ]
        return [(x, y, -z) for x, z in reversed(corners)] + [
            (x, y, z) for x, z in corners
        ]

    prev = edge(1.75)
    for color, y, offset in (
        ("royal", 2.1875, 0),
        ("china", 2.5625, 0),
        ("scarlet", 2.905, 0),
        ("scarlet", 2.966, 0.024),
        ("scarlet", 2.998, 0.085),
    ):
        ring = edge(y, offset)
        for a, b, c, d in zip(prev, prev[1:], ring[1:], ring):
            m.face(color, a, b, c, d)
        prev = ring
    for i in range(1, len(prev) - 1):
        m.face("scarlet", prev[0], prev[i], prev[i + 1])
    m.box("crimson", -9.264, 3.009, 0, 0.411, 0.027, 0.742)
    m.box("wine", -9.503, 3.041, 0, 0.022, 0.094, 0.238, -0.028)
    end(m, "warning", -9.531, 3.041, 0, 0.208, 0.076)
    for s in SIDES:
        m.box("crimson", -9.477, 2.676, s * 0.808, 0.129, 0.089, 0.058)
        pipe(
            m,
            "crimson",
            0.018,
            (-9.409, 2.785, s * 0.806),
            (-9.385, 2.785, s * 0.857),
            (-9.159, 2.785, s * 0.857),
            (-9.132, 2.785, s * 0.806),
        )


def window(m, x, sign, s, center, y, w, h):
    def ring(depth, inset, r):
        return [
            (x + sign * depth, b, -sign * a)
            for a, b in rounded_rect(-sign * s * center, y, w - inset, h - inset, r, 4)
        ]

    sheet = ring(0, 0, 0.001)
    edge = ring(0.014, 0.044, 0.113)
    seal = ring(0.017, 0.109, 0.088)
    glass = ring(-0.045, 0.131, 0.079)
    m.join("scarlet", sheet, edge)
    m.join("rubber", edge, seal)
    m.join("iron", seal, glass)
    m.join("rubber", glass, ring(-0.125, 0.09, 0.094))
    m.join("mint", ring(-0.125, 0.09, 0.094), ring(-0.125, 0, 0.001))
    m.group = "SHELL_2_ALPHA"
    for i in range(1, len(glass) - 1):
        for rev in (True, False):
            m.face("glass", glass[0], glass[i], glass[i + 1], reverse=rev)
    m.group = "SHELL_1"


def windscreens(m):
    for sign in SIDES:
        spans = [(1.1875, 3.125, 0.625, 0.875)]
        if sign < 0:
            spans.append((0.4375, 3.3125, 0.75, 0.625))
        x = -9 if sign < 0 else -6.875
        for s in SIDES:
            for center, y, w, h in spans:
                window(m, x, sign, s, center, y, w, h)
            if sign > 0:
                # The crew enters from the long-hood walkway.
                for z in (0.895, 1.479):
                    m.box("wine", x + 0.012, 2.225, s * z, 0.024, 0.931, 0.024)
                for h in (1.91, 2.46, 3.32):
                    m.cylinder("steel", x + 0.03, h, s * 1.467, 0.021, 0.132, True, 8)
                m.box("nickel", x + 0.045, 2.486, s * 1.01, 0.046, 0.039, 0.168)


def number_boards(m):
    for sign, base, height in ((-1, -9.0, 3.81275), (1, 9.1875, 3.556)):
        m.box("wine", base + sign * 0.058, height, 0, 0.172, 0.419, 0.258)
        for delta in (-0.09375, 0.09375):
            for dx, r, c in (
                (0.155, 0.105, "iron"),
                (0.207, 0.088, "steel"),
                (0.226, 0.071, "soot"),
            ):
                m.cylinder(
                    c, base + sign * dx, height + delta, 0, r, 0.049, longitudinal=True
                )
            if sign > 0:
                m.cylinder(
                    "bulb",
                    base + 0.253,
                    height + delta,
                    0,
                    0.061,
                    0.017,
                    longitudinal=True,
                )
        for side in SIDES:
            # The boards turn away from the central lamps on both ends.
            def board(u, v, depth=0, side=side, sign=sign, base=base, height=height):
                return (
                    base + sign * (0.159 + depth - side * u * 0.204),
                    height + v,
                    -sign * (side * 0.426 + u),
                )

            rim = [board(u, v) for u, v in rounded_rect(0, 0, 0.61, 0.256, 0.074, 3)]
            m.join("crimson", [(base, y, z) for _, y, z in rim], rim)
            for i in range(1, len(rim) - 1):
                m.face("soot", rim[0], rim[i], rim[i + 1])
            for j, row in enumerate(NUMBER):
                for i, bit in enumerate(row):
                    if bit == "#":
                        u = (i - len(row) / 2) * 0.023
                        v = (len(NUMBER) / 2 - j - 1) * 0.03
                        m.face(
                            "white",
                            board(u, v, 0.006),
                            board(u + 0.023, v, 0.006),
                            board(u + 0.023, v + 0.03, 0.006),
                            board(u, v + 0.03, 0.006),
                        )
    end(m, "warning", 9.198, 3.226, 0, 0.408, 0.145, 1)
    for z in (-0.27, 0.27):
        m.box("wine", 9.2, 2.875, z, 0.022, 0.476, 0.021)
    m.box("wine", 9.2, 3.113, 0, 0.022, 0.021, 0.562)
    m.box("iron", 9.231, 3.021, 0.084, 0.061, 0.105, 0.048)
