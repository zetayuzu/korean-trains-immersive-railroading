"""EMU-150 running gear, assembled around the truck pivot in metres."""

from itertools import pairwise
from math import cos, sin, tau

from korean_trains_immersive_railroading.geometry.mesh import SIDES
from korean_trains_immersive_railroading.parts.coach import wheelset
from korean_trains_immersive_railroading.parts.itx_gear import underframe

from .surfaces import panel

HALF_BASE = 1.25


def axlebox(m, d, s):
    a = d * HALF_BASE
    m.box("iron", a, 0.49, s * 1.01, 0.476, 0.29, 0.30)
    # Axle guide, primary coil spring and the brake shoe behind the flange.
    m.box("spring", a - 0.29 * d, 0.435, s * 1.15, 0.46, 0.125, 0.12)
    m.box("steel", a - 0.29 * d, 0.535, s * 1.15, 0.48, 0.13, 0.12, 0.15 * d)
    m.box("dark", a + 0.414 * d, 0.44, s * 0.79, 0.09, 0.37, 0.19, -d * 0.05)
    for i in range(7):
        m.cylinder(
            "iron" if i % 2 else "spring",
            a,
            0.63 + i * 0.048,
            1.047 * s,
            0.18 if i % 2 else 0.192,
            0.048,
            True,
            12,
        )
    for r, z, col in (
        (0.184, 1.178, "steel"),
        (0.151, 1.244, "iron"),
        (0.088, 1.285, "alloy"),
        (0.046, 1.312, "steel"),
    ):
        m.cylinder(col, a, 0.43, z * s, r, 0.052, steps=12)
    for x, y in ((0, 0.106), (0.106, 0), (-0.106, 0), (0, -0.106)):
        m.cylinder("nickel", a + x, 0.43 + y, 1.276 * s, 0.017, 0.027, steps=6)
    m.box("dark", a + 0.073 * d, 0.337, 1.347 * s, 0.036, 0.212, 0.043, -0.145 * d)


def suspension(m, s):
    m.box("spring", 0, 0.552, 1.047 * s, 2.65, 0.25, 0.246)
    m.box("alloy", 0, 0.417, 1.172 * s, 1.865, 0.052, 0.08)
    m.box("steel", 0, 0.648, 1.172 * s, 1.84, 0.065, 0.064)
    for d in SIDES:
        axlebox(m, d, s)
        m.box("spring", d * 0.938, 0.693, s * 1.057, 0.421, 0.279, 0.259, 0.173 * d)
        m.box("iron", d * 1.24, 0.916, 1.051 * s, 0.485, 0.064, 0.328)
    # Secondary air spring and vertical damper, independent of the axleboxes.
    for i, r in enumerate((0.29, 0.363, 0.371, 0.35, 0.30)):
        m.cylinder(
            "iron" if i in (0, 4) else "rubber",
            0,
            0.714 + i * 0.055,
            1.03 * s,
            r,
            0.055,
            True,
            16,
        )
    m.box("iron", 0.46, 0.551, 1.235 * s, 0.129, 0.127, 0.172)
    for y, r, h, col in (
        (0.604, 0.045, 0.241, "silver"),
        (0.796, 0.068, 0.285, "steel"),
        (0.951, 0.082, 0.043, "rubber"),
    ):
        m.cylinder(col, 0.46, y, 1.307 * s, r, h, True, 10)
    # Inclined yaw damper with a bright piston and captive ends.
    for col, x0, x1, r in (
        ("silver", -0.21, 0.028, 0.042),
        ("steel", -0.787, -0.21, 0.071),
    ):
        tube(m, col, x0, 0.53 - 0.098 * x0, x1, 0.53 - 0.098 * x1, s * 1.302, r)
    for x, y in ((0.028, 0.53), (-0.787, 0.607)):
        m.cylinder("dark", x, y, 1.3 * s, 0.084, 0.145, steps=10)
        m.cylinder("nickel", x, y, 1.377 * s, 0.035, 0.026, steps=8)


def bogie(m, end, motor):
    tag = "BOGEY_" + end
    m.group = tag
    for d in SIDES:
        m.box("dark", d * 0.341, 0.581, 0, 0.23, 0.24, 1.94)
    m.cylinder("iron", 0, 0.682, 0, 0.30, 0.33, True)
    for s in SIDES:
        suspension(m, s)
    for i, d in enumerate(SIDES, 1):
        m.group = tag
        a = d * HALF_BASE
        if motor:
            m.cylinder("iron", a - 0.346 * d, 0.466, 0, 0.248, 1.01, steps=12)
            m.box("steel", a - 0.166 * d, 0.433, d * 0.426, 0.583, 0.372, 0.25)
        for s in SIDES:
            m.box("iron", a + 0.212 * d, 0.495, 0.63 * s, 0.205, 0.267, 0.125)
        m.group = f"{tag}_WHEEL_{i}"
        wheelset(m, a)
        for s in SIDES:
            m.cylinder("steel", a, 0.43, 0.668 * s, 0.32, 0.047, steps=24)
            m.cylinder("iron", a, 0.43, 0.638 * s, 0.197, 0.019)


def tube(m, paint, x, y, u, v, z, r):
    def ring(x, y):
        return [
            (x, y + r * cos(i * tau / 10), z + r * sin(i * tau / 10)) for i in range(10)
        ]

    m.join(paint, ring(x, y), ring(u, v), reverse=x > u)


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


def running_gear(m, c):
    motor = not c.cab
    for x, end in zip(c.pivots, ("FRONT", "REAR"), strict=True):
        bogie(m.translated((x, 0, 0)), end, motor)
        # Body-mounted yaw brackets must not rotate with the wheels.
        m.group = "FRAME_1"
        for s in SIDES:
            cx = x - 0.787
            panel(
                m,
                "alloy",
                s,
                (cx - 0.05, cx + 0.05, 0.628, 1.362),
                (cx - 0.201, cx + 0.201, 0.997, 1.476),
                lining="iron",
            )
            m.box("dark", x - 0.787, 0.933, 1.475 * s, 0.17, 0.035, 0.019)
    underframe(m, c, motor)
    m.group = "SHELL_1"
    climate_unit(m, 13.1 if c.cab else 11.75, 2.88)
    if motor:
        collector(m, 4.1 if c.number == 2 else 19.4, 1 if c.number == 2 else -1)
        m.box("iron", 21.12, 3.883, 0, 1, 0.269, 1.4)
        for i in range(6):
            m.box("steel", 20.72 + i * 0.157, 4.041, 0, 0.062, 0.062, 1.427)
    else:
        climate_unit(m, 6.96, 1.048)
        m.box("steel", 5.42, 3.785, 0, 0.341, 0.095, 0.243)
        m.cylinder("alloy", 5.42, 3.896, 0, 0.081, 0.155, True, 10)
