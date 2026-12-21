"""Oil barrel and dry bulk pressure vessel with separate discharge cones."""

import math

from korean_trains_immersive_railroading.geometry.mesh import SIDES
from korean_trains_immersive_railroading.parts.coach import sign


def vessel(m, bulk):
    r = 1.139 if bulk else 1.226
    y = 2.349 if bulk else 2.438
    end = 5.035 if bulk else 4.516
    paint, accent, seam = (
        ("cement", "cap", "shadow") if bulk else ("oil", "blue", "navy")
    )

    def ring(x, radius):
        return [
            (
                x,
                y + radius * math.cos(math.tau * i / 20),
                radius * math.sin(math.tau * i / 20),
            )
            for i in range(20)
        ]

    for j in range(20):
        a, b = ring(-end, r), ring(end, r)
        color = accent if j in (0, 1, 2, 18, 19) else seam if 8 <= j <= 12 else paint
        m.face(color, a[j - 1], a[j], b[j], b[j - 1])
    for s in SIDES:
        last = ring(s * end, r)
        for dx, scale in ((0.18, 0.95), (0.345, 0.81), (0.478, 0.53), (0.53, 0.23)):
            now = ring(s * (end + dx), r * scale)
            m.join(paint, last, now, reverse=s < 0)
            last = now
        for j in range(1, 19):
            m.face(paint, last[0], last[j], last[j + 1], reverse=s < 0)
        m.box(seam, s * (end + 0.53), y, 0, 0.062, 0.077, 1.17)
        for x in (end - 0.07, 1.695):
            m.join(seam, ring(s * x - 0.035, r + 0.013), ring(s * x + 0.035, r + 0.013))
        for dx in (1.24, 3.4) if bulk else (1.85, 3.85):
            m.box(seam, s * dx, 1.137, 0, 0.545, 0.265, 1.722)
            for k in SIDES:
                m.box(seam, s * dx, 1.343, k * 0.818, 0.429, 0.539, 0.146)
        m.box(paint, s * (end - 0.674), 1.152, 0, 0.147, 0.225, 2.541)
        # Placards stand off the faceted shell, as on the Korean bulk wagons.
        for label, x, height, width in [
            ("number", 2.844, 2.56, 1.39),
            ("cargo", -2.853, 2.513, 0.956),
            ("weight", 3.783, 1.999, 0.724),
        ]:
            z = r + 0.029
            m.box(
                "dark",
                x * s,
                height,
                s * z,
                width,
                0.389 if label == "number" else 0.247,
                0.079,
            )
            sign(
                m,
                label,
                x * s,
                height,
                s * (z + 0.042),
                width - 0.038,
                0.329 if label == "number" else 0.204,
            )
        m.box(
            "gold" if not bulk else "red",
            s * 1.477,
            y + 0.173,
            s * (r + 0.014),
            0.133,
            0.439,
            0.052,
        )
    return end, y + r


def discharge(m, bulk):
    for side in SIDES:
        z = 1.196 * side
        m.cylinder(
            "strap" if bulk else "steel",
            0,
            0.656,
            z,
            0.073,
            4.257,
            steps=8,
            longitudinal=True,
        )
        for x in (-1.98, 0, 1.98):
            m.cylinder("iron", x, 0.656, z, 0.106, 0.108, steps=8, longitudinal=True)
        m.cylinder("iron", side * 1.45, 0.656, side * 1.28, 0.122, 0.376, steps=10)
        m.cylinder("red", side * 1.45, 0.656, side * 1.483, 0.084, 0.045, steps=8)
    if not bulk:
        m.box("navy", 0, 1.14, 0, 2.53, 0.311, 2.093)
        return
    for x in (-1.54, 1.54):
        for j in range(6):
            size = 0.487 + 0.33 * j
            m.box(
                "shadow" if j == 0 else "cement",
                x,
                0.641 + 0.145 * j,
                0,
                size,
                0.149,
                size * 0.89,
            )
        m.cylinder("strap", x, 0.559, 0, 0.193, 0.183, True, steps=8)
        m.cylinder("strap", x, 0.5, 0, 0.083, 2.364, steps=8)
        for s in SIDES:
            m.box("strap", x, 0.572, s * 1.148, 0.177, 0.211, 0.137)


def walk(m, bulk, end, top):
    paint, hi = ("shadow", "rail") if bulk else ("blue", "sky")
    h = end + 0.625 if bulk else 1.323
    y = top + 0.052
    for s in SIDES:
        z = s * 0.739
        m.box(paint, 0, y - 0.072, z, h * 2, 0.118, 0.529)
        for k in (-1, 0, 1):
            m.box(hi, 0, y, z + 0.155 * k, 2 * h, 0.044, 0.091)
        for j in range(-5, 6) if bulk else (-1, 0, 1):
            x = (h - 0.05) * j / (5 if bulk else 1)
            m.box(paint, x, y - 0.226, z, 0.068, 0.39, 0.067)
            if j:
                m.box(hi, x, y + 0.309, s * 0.966, 0.046, 0.653, 0.052)
        # Keep the ladder entry open between the stanchions.
        for k in SIDES:
            m.box(hi, k * 0.261, y + 0.308, s * 0.966, 0.055, 0.66, 0.051)
            for yy in (0.342, 0.628):
                m.box(
                    hi, k * (h + 0.261) / 2, y + yy, s * 0.966, h - 0.261, 0.046, 0.051
                )
        m.box(paint, s * (h - 0.226), y - 0.059, 0, 0.418, 0.108, 1.456)
        # Twin ladder uprights follow the cylinder shoulder up to the handrail.
        for k in SIDES:
            m.box(hi, 0.261 * k, 1.944, s * 1.401, 0.054, 2.724, 0.055)
            m.box(
                "red" if bulk else hi,
                0.261 * k,
                (3.306 + y) / 2,
                s * 1.401,
                0.055,
                y - 3.306,
                0.056,
            )
            m.box(hi, 0.261 * k, y + 0.315, s * 1.401, 0.054, 0.63, 0.054)
            m.box(hi, 0.261 * k, y + 0.628, s * 1.178, 0.061, 0.055, 0.502)
        for j in range(11):
            m.box(hi, 0, 0.626 + (y - 0.68) * j / 10, s * 1.403, 0.516, 0.053, 0.065)
        for yy in (1.074, 2.633, 3.288):
            m.box(paint, 0, yy, s * 1.041, 0.546, 0.053, 0.718)
        for k in SIDES:
            x = s * (6.58 if bulk else 6)
            m.box("steel", x - s * 0.949, 1.142, k * 0.926, 0.982, 0.071, 0.778)
            m.box("rail", x - s * 0.522, 1.547, k * 1.234, 0.054, 0.808, 0.051)
            m.box("white", x - s * 0.522, 1.943, k * 0.92, 0.061, 0.059, 0.666)
            m.box("rail", x - s * 0.522, 1.577, k * 0.597, 0.052, 0.737, 0.046)
            m.box("red", x - s * 0.522, 1.934, k * 1.231, 0.062, 0.079, 0.072)
        if bulk:
            m.box(
                "strap", s * (end + 0.32), top - 0.31, 0, 0.062, 0.686, 0.093, -s * 0.38
            )
    for x in (-3.48, -1.16, 1.16, 3.48) if bulk else (0,):
        m.cylinder(paint, x, y, 0, 0.44, 0.207, True, steps=12)
        m.cylinder(hi, x, y + 0.12, 0, 0.39, 0.104, True, steps=12)
        m.box(paint, x, y + 0.207, 0, 0.811, 0.075, 0.119)
        for k in SIDES:
            m.box("steel", x + k * 0.329, y + 0.197, 0, 0.071, 0.152, 0.211)


def tank(m, bulk):
    end, top = vessel(m, bulk)
    discharge(m, bulk)
    walk(m, bulk, end, top)
