"""EMU-150 running gear, assembled around the truck pivot in metres."""

from korean_trains_immersive_railroading.geometry.mesh import SIDES
from korean_trains_immersive_railroading.parts.coach import wheelset
from korean_trains_immersive_railroading.parts.itx_gear import hvac, underframe
from korean_trains_immersive_railroading.parts.pantograph import pantograph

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
    for i in range(9):
        m.cylinder(
            "silver" if i < 2 else "steel",
            -0.036 - i * 0.084,
            0.53 + i * 0.008,
            s * 1.302,
            0.042 if i < 2 else 0.071,
            0.087,
            steps=10,
            longitudinal=True,
        )
    for x, y in ((0.028, 0.53), (-0.787, 0.607)):
        m.cylinder("dark", x, y, 1.3 * s, 0.084, 0.145, steps=10)
        m.cylinder("nickel", x, y, 1.377 * s, 0.035, 0.026, steps=8)


def bogie(m, end, motor):
    tag = "BOGEY_" + end
    m.group = tag
    m.box("dark", 0, 0.581, 0, 1.76, 0.24, 1.94)
    for s in SIDES:
        suspension(m, s)
    for i, d in enumerate(SIDES, 1):
        m.group = tag
        a = d * HALF_BASE
        if motor:
            m.cylinder("iron", a - 0.346 * d, 0.466, 0, 0.248, 1.01, steps=12)
            m.box("steel", a - 0.166 * d, 0.433, d * 0.426, 0.583, 0.372, 0.25)
        for s in SIDES:
            m.box("iron", a + 0.212 * d, 0.495, 0.476 * s, 0.205, 0.253, 0.19)
        m.group = f"{tag}_WHEEL_{i}"
        wheelset(m, a)
        for s in SIDES:
            m.cylinder("steel", a, 0.43, 0.547 * s, 0.29, 0.056, steps=16)
        if not motor:
            m.cylinder("iron", a, 0.43, 0, 0.284, 0.073, steps=16)


def running_gear(m, c):
    motor = not c.cab
    for x, end in zip(c.pivots, ("FRONT", "REAR"), strict=True):
        bogie(m.translated((x, 0, 0)), end, motor)
        # Body-mounted yaw brackets must not rotate with the wheels.
        m.group = "FRAME_1"
        for s in SIDES:
            for j in range(4):
                m.box(
                    "alloy",
                    x - 0.787,
                    0.73 + j * 0.064,
                    1.405 * s,
                    0.115 + j * 0.082,
                    0.066,
                    0.089,
                )
            m.box("dark", x - 0.787, 0.933, 1.455 * s, 0.17, 0.035, 0.019)
    underframe(m, c, motor)
    m.group = "SHELL_1"
    for x in (7.96 if c.cab else 7.16, c.length - 7.3):
        hvac(m, x)
    if motor:
        pantograph(m.translated((-14 if c.number == 2 else 1.27, 0.15, 0)))
        for s in SIDES:
            m.box("iron", 11.55, 3.874, s * 0.931, 4.12, 0.235, 0.117)
            for i in range(23):
                m.box("alloy", 9.55 + i * 0.18, 3.916, s * 1.002, 0.043, 0.312, 0.032)
    else:
        for x in (4.91, 5.9):
            m.box("steel", x, 3.785, 0, 0.341, 0.095, 0.243)
            m.cylinder("alloy", x, 3.896, 0, 0.081, 0.155, True, 10)
