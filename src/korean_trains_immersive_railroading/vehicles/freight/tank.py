"""Oil and dry bulk wagons, access platforms and discharge fittings."""

import math

from korean_trains_immersive_railroading.geometry.mesh import SIDES
from korean_trains_immersive_railroading.parts.coach import sign
from korean_trains_immersive_railroading.parts.markings import relief


def vessel(m, bulk):
    r, y, end = (1.139, 2.349, 5.035) if bulk else (1.226, 2.438, 4.516)
    paint, accent, seam = (
        ("cement", "cap", "shadow") if bulk else ("oil", "oil+", "oil-")
    )
    # A vertical facet at mid-height takes the oil lettering on both sides.
    steps = 22

    def ring(x, radius):
        return [
            (
                x,
                y + radius * math.cos(math.tau * i / steps),
                radius * math.sin(math.tau * i / steps),
            )
            for i in range(steps)
        ]

    a, b = ring(-end, r), ring(end, r)
    for j in range(steps):
        color = accent if j in (0, 1, 2, 20, 21) else seam if 9 <= j <= 13 else paint
        m.face(color, a[j - 1], a[j], b[j], b[j - 1])
    for s in SIDES:
        last = ring(s * end, r)
        for dx, scale in ((0.18, 0.95), (0.345, 0.81), (0.478, 0.53), (0.53, 0.23)):
            now = ring(s * (end + dx), r * scale)
            m.join(paint, last, now, reverse=s < 0)
            last = now
        for j in range(1, steps - 1):
            m.face(paint, last[0], last[j], last[j + 1], reverse=s < 0)
        m.box(seam, s * (end + 0.53), y, 0, 0.062, 0.077, 1.17)
        saddle = 4.38 if bulk else 3.9
        x = s * saddle
        m.box(seam, x, 1.18, 0, 0.693, 0.182, 2.385)
        for k in SIDES:
            m.box(paint, x, 1.493, k * 1.056, 0.714, 0.657, 0.155, 0.157 * s)
            m.box(seam, x, 1.484, k * 1.172, 0.068, 0.624, 0.245)
        if bulk:
            # Ribs run only around the lower half, clear of the name boards.
            for dx in (0.54, 1.59, 2.65):
                lo, hi = s * dx - 0.036, s * dx + 0.036
                for left, right in (
                    (ring(lo, r), ring(lo, r + 0.066)),
                    (ring(lo, r + 0.066), ring(hi, r + 0.066)),
                    (ring(hi, r + 0.066), ring(hi, r)),
                ):
                    for j in range(7, 16):
                        m.face("strap", left[j - 1], left[j], right[j], right[j - 1])
        else:
            m.join("iron", ring(x - 0.042, r + 0.014), ring(x + 0.042, r + 0.014))
            m.box("steel", x, 1.732, s * 1.204, 0.334, 0.106, 0.156)
        markings(m, s, bulk, y, r * math.cos(math.pi / steps))
    return end, y + r


def markings(m, s, bulk, y, r):
    if bulk:
        m.box("dark", -s * 3.363, y + 0.135, s * r, 1.392, 0.39, 0.063)
        relief(m, (-s * 3.363, y + 0.135, s * (r + 0.033)), 1.235, "light", side=s)
        m.box("dark", s * 1.939, y + 0.135, s * r, 1.797, 0.417, 0.064)
        sign(m, "number", s * 1.939, y + 0.135, s * (r + 0.036), 1.765, 0.394)
    else:
        sign(m, "number", s * 1.392, y, s * (r + 0.004), 1.401, 0.339)
        sign(m, "capacity", -s * 0.827, y, s * (r + 0.004), 0.406, 0.25)
    for label, dy in (("weight", -0.118), ("cargo", 0.151)):
        x = s * (4.39 if bulk else 3.119)
        m.box("dark", x, y + dy, s * r, 0.923, 0.251, 0.068)
        sign(m, label, x, y + dy, s * (r + 0.037), 0.911, 0.236)


def discharge(m, bulk):
    if bulk:
        # Single central outlet in the conventional wagon side elevation.
        def throat(y, length, width):
            return [
                (
                    length * math.cos(math.tau * i / 16),
                    y,
                    -width * math.sin(math.tau * i / 16),
                )
                for i in range(16)
            ]

        m.join("shadow", throat(0.57, 0.27, 0.27), throat(1.56, 2.68, 0.91))
        m.cylinder("strap", 0, 0.564, 0, 0.317, 0.13, True)
        m.cylinder("iron", 0, 0.457, 0, 0.217, 0.107, True)
    else:
        m.cylinder("iron", 0, 0.924, 0, 0.216, 0.732, True)
        m.cylinder("steel", 0, 0.672, 0, 0.245, 0.085, True)
    m.cylinder(
        "strap" if bulk else "iron",
        0,
        0.59,
        0,
        0.091,
        2.76 if bulk else 2.035,
        steps=10,
    )
    for s in SIDES:
        x = 0 if bulk else s * 0.711
        m.cylinder("steel", x, 0.59, 1.304 * s, 0.139, 0.138, steps=10)
        m.cylinder("dark", x, 0.59, 1.392 * s, 0.108, 0.055, steps=10)
        if not bulk:
            m.cylinder(
                "iron", x / 2, 0.59, s * 0.99, 0.091, 0.76, steps=10, longitudinal=True
            )
            m.cylinder("iron", x, 0.59, s * 1.12, 0.091, 0.384, steps=10)
            m.box("steel", x, 0.785, s * 1.12, 0.102, 0.416, 0.092)
            continue
        # Sloping air line and valve drive on the outside of the sill.
        m.box("rail", -s * 0.287, 1.01, s * 1.342, 0.139, 0.712, 0.101, s * 0.644)
        m.box("strap", 0, 1.348, s * 1.098, 0.147, 0.129, 0.559)
        m.box("strap", -s * 0.622, 0.633, s * 1.332, 0.126, 0.185, 0.129)
        m.box("strap", -s * 0.298, 0.626, s * 1.322, 0.603, 0.075, 0.093)
        m.box("strap", s * 0.272, 0.599, s * 1.21, 0.552, 0.103, 0.085)
        m.cylinder("iron", s * 0.486, 0.606, s * 1.285, 0.065, 0.22, steps=8)
        handwheel(m.translated((s * 0.486, 0.606, s * 1.404)))


def handwheel(m):
    def rim(r, z):
        return [
            (r * math.cos(i * math.tau / 12), r * math.sin(i * math.tau / 12), z)
            for i in range(12)
        ]

    front, back = rim(0.222, 0.022), rim(0.222, -0.022)
    m.join("steel", back, front)
    m.join("steel", front, rim(0.184, 0.022))
    m.join("steel", rim(0.184, -0.022), back)
    m.join("steel", rim(0.184, 0.022), rim(0.184, -0.022))
    m.box("strap", 0, 0, 0, 0.386, 0.032, 0.036)
    m.box("strap", 0, 0, 0, 0.032, 0.386, 0.036)


def brace(m, paint, x, y, z, dx, dy, dz, size=0.055):
    """Connect two horizontal square sections of a sloping upright."""

    def square(u, v, w):
        return [
            (u + a * size / 2, v, w + b * size / 2)
            for a, b in ((1, 1), (1, -1), (-1, -1), (-1, 1))
        ]

    m.join(paint, square(x, y, z), square(x + dx, y + dy, z + dz))


def walkway(m, bulk, end, top):
    paint, hi = ("shadow", "rail") if bulk else ("iron", "steel")
    h = end + 0.443 if bulk else 1.34
    y = top - 0.066 if bulk else top + 0.018
    rail = 3.927 if bulk else 4.446 - 0.024
    for s in SIDES:
        ladder = -s * 2.052 if bulk else 0
        z = s * 0.97
        m.box(paint, 0, y - 0.053, s * 0.733, h * 2, 0.084, 0.533)
        for k in (-1, 0, 1):
            m.box(
                "cap" if bulk else "axle",
                0,
                y,
                s * (0.734 + k * 0.168),
                h * 2,
                0.036,
                0.122,
            )
        for j in range(-5, 6) if bulk else (-1, 0, 1):
            x = (h - 0.04) * j / (5 if bulk else 1)
            if abs(x - ladder) > 0.32:
                m.box(hi, x, (rail + y) / 2, z, 0.045, rail - y, 0.045)
            if abs(x) < end:
                brace(m, paint, x, y - 0.419, s * 0.641, 0, 0.351, s * 0.259, 0.071)
        for k in SIDES:
            edge = ladder + k * 0.246
            m.box(hi, (k * h + edge) / 2, rail, z, abs(k * h - edge), 0.048, 0.046)
            m.box(hi, edge, (rail + y) / 2, z, 0.049, rail - y, 0.049)
            m.box(hi, edge, 1.704, s * 1.406, 0.048, 2.404, 0.058)
            brace(
                m,
                "rust" if bulk else hi,
                edge,
                2.905,
                s * 1.406,
                0,
                y - 2.905,
                -s * 0.436,
            )
            for yy, inner in ((1.046, 1.166), (2.57, 1.105)):
                m.box(
                    paint,
                    edge,
                    yy,
                    s * (inner + 1.406) / 2,
                    0.055,
                    0.057,
                    1.406 - inner,
                )
        for j in range(11):
            yy = 0.546 + (y - 0.553) * j / 10
            zz = 1.406 - 0.436 * max(0, yy - 2.905) / (y - 2.905)
            m.box(hi, ladder, yy, s * zz, 0.489, 0.042, 0.054)
        if bulk:
            m.box("shadow", s * (end + 0.207), y - 0.05, 0, 1.446, 0.063, 0.61)
            brace(
                m, "strap", s * (end + 0.398), y - 0.509, 0, s * 0.493, 0.435, 0, 0.079
            )
        else:
            m.box(paint, s * 1.06, y - 0.053, 0, 0.546, 0.084, 1.176)
            m.box(hi, s * (h - 0.04), rail, 0, 0.049, 0.048, 1.943)
    for x in (-3.641, -0.603, 0.603, 3.641) if bulk else (0,):
        if not bulk:
            m.cylinder("oil", x, top + 0.163, 0, 0.757, 0.606, True)
            m.cylinder("steel", x, top + 0.463, 0, 0.776, 0.051, True)
            m.cylinder("iron", -0.971, top + 0.213, 0, 0.146, 0.46, True, steps=10)
            m.cylinder("axle", -0.971, top + 0.457, 0, 0.17, 0.062, True, steps=10)
        cap = top + (0.108 if bulk else 0.574)
        m.cylinder(paint, x, cap - 0.115, 0, 0.382, 0.201, True, steps=12)
        m.cylinder(hi, x, cap, 0, 0.409, 0.063, True, steps=12)
        m.box(paint, x, cap + 0.074, 0, 0.922, 0.066, 0.089)
        for k in SIDES:
            m.box("steel", x + k * 0.426, cap, 0, 0.068, 0.182, 0.149)


def platforms(m, bulk):
    end = 6.058 if bulk else 5.478
    for s in SIDES:
        for k in SIDES:
            m.box("steel", s * (end - 0.427), 1.142, k * 0.926, 0.982, 0.071, 0.778)
            m.box("rail", s * end, 1.547, k * 1.234, 0.054, 0.808, 0.051)
            m.box("white", s * end, 1.943, k * 0.92, 0.061, 0.059, 0.666)
            m.box("rail", s * end, 1.577, k * 0.597, 0.052, 0.737, 0.046)
            m.box("red", s * end, 1.934, k * 1.231, 0.062, 0.079, 0.072)
            brace(
                m,
                "rail",
                s * (end - 0.475),
                1.159,
                k * 1.234,
                0.475 * s,
                0.763,
                0,
                0.041,
            )


def tank(m, bulk):
    end, top = vessel(m, bulk)
    discharge(m, bulk)
    walkway(m, bulk, end, top)
    platforms(m, bulk)
