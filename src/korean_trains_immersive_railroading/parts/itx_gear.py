from itertools import pairwise

from korean_trains_immersive_railroading.geometry.mesh import SIDES
from korean_trains_immersive_railroading.parts.itx import tube
from korean_trains_immersive_railroading.parts.itx_shell import panel


def underframe(m, c, motor):
    """Cabinet bank between the bogies, with room for the cab nose."""
    a = 2.67 if c.cab else 0.25
    b = c.length - 0.25
    m.box("iron", (a + b) / 2, 1.055, 0, b - a, 0.15, 2.717)
    u, v = c.pivots
    for s in SIDES:
        m.box("steel", (u + v) / 2, 0.966, s * 1.133, v - u - 4, 0.074, 0.176)
    step = (v - u - 4) / 7
    for i in range(7):
        x = u + 2 + (i + 0.5) * step
        m.group = ("ENGINE_BLOCK", "FUEL_TANK")[i] if c.cab and i < 2 else "FRAME_1"
        h = 0.55 if (i % 3 or motor) else 0.393
        m.box("iron", x, 0.958 - h / 2, 0, step - 0.093, h, 2.404)
        for s in SIDES:
            if not motor and i in (2, 5):
                m.cylinder(
                    "steel",
                    x,
                    0.705,
                    1.207 * s,
                    0.184,
                    step - 0.13,
                    steps=12,
                    longitudinal=True,
                )
                continue
            m.box("alloy", x, 0.958 - h / 2, 1.25 * s, step - 0.148, h - 0.025, 0.139)
            if (i % 3 == 0 and motor) or i == 3:
                for j in range(6):
                    m.box(
                        "iron",
                        x,
                        0.526 + 0.058 * j,
                        1.324 * s,
                        step - 0.416,
                        0.031,
                        0.017,
                    )
            else:
                for d in SIDES:
                    m.box(
                        "iron",
                        x + (step * 0.5 - 0.189) * d,
                        0.581,
                        1.332 * s,
                        0.048,
                        0.103,
                        0.044,
                    )
                m.box("slate", x, 0.762, 1.33 * s, 0.257, 0.084, 0.022)


def collector(m, x, d):
    # The folded elbows face opposite directions on the two motor cars.
    for s in SIDES:
        for t in (-0.37, 0.39):
            for i in range(5):
                m.cylinder(
                    "ceramic",
                    x + d * t,
                    3.772 + i * 0.044,
                    s * 0.49,
                    0.123 if i % 2 else 0.08,
                    0.044,
                    True,
                    12,
                )
        m.box("steel", x, 3.995, s * 0.49, 1.05, 0.073, 0.121)
        tube(m, "steel", x, 4.03, x + 1.36 * d, 4.135, s * 0.26, 0.048)
        tube(m, "iron", x + 1.36 * d, 4.135, x, 4.23, s * 0.26, 0.039)
        m.cylinder("iron", x + 1.36 * d, 4.135, s * 0.26, 0.076, 0.14)
        m.box("steel", x, 4.245, s * 0.83, 0.437, 0.048, 0.331)
    m.cylinder("rubber", x, 4.034, 0, 0.071, 1.025)
    for dx in (-0.163, 0.163):
        m.box("iron", x + dx, 4.248, 0, 0.079, 0.035, 1.99)
        m.box("rubber", x + dx, 4.275, 0, 0.067, 0.019, 1.77)


def climate_unit(m, x, length):
    # Taper both ends and the shoulders of the rooftop shroud.
    rings = [
        (3.75, 1.074, 0),
        (3.888, 1.06, 0.088),
        (4.047, 1.01, 0.237),
        (4.106, 0.911, 0.337),
    ]
    for s in SIDES:
        for (y, w, t), (h, b, u) in pairwise(rings):
            panel(
                m,
                "alloy",
                s,
                (x - length + t, x + length - t, y, w),
                (x - length + u, x + length - u, h, b),
                lining=None,
            )
            a = x + s * (length - t)
            c = x + s * (length - u)
            m.face("steel", (a, y, -w), (a, y, w), (c, h, b), (c, h, -b), reverse=s > 0)
        for d in SIDES:
            cx = x + d * length * 0.4
            m.box("iron", cx, 3.93, 1.042 * s, 0.94, 0.158, 0.054)
            for i in range(3):
                m.box("silver", cx, 3.88 + i * 0.05, 1.072 * s, 0.94, 0.017, 0.019)
        if length > 2:
            for dz in (-0.417, 0.417):
                cx = x + s * 1.65
                m.cylinder("iron", cx, 4.112, dz, 0.32, 0.02, True, 16)
                for i in range(-4, 5):
                    m.box(
                        "alloy",
                        cx + i * 0.064,
                        4.13,
                        dz,
                        0.024,
                        0.015,
                        0.62 - 0.015 * i * i,
                    )
    m.box("nickel", x, 4.096, 0, 2 * (length - 0.337), 0.02, 1.822)
