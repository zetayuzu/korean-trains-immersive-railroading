"""Single-deck ITX running gear, assembled around the truck pivot in metres."""

from korean_trains_immersive_railroading.geometry.mesh import SIDES
from korean_trains_immersive_railroading.parts.coach import wheelset
from korean_trains_immersive_railroading.parts.itx import tube
from korean_trains_immersive_railroading.parts.itx_shell import panel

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


def running_bogies(m, pivots, motor):
    for x, end in zip(pivots, ("FRONT", "REAR"), strict=True):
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
