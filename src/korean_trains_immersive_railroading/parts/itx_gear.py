from korean_trains_immersive_railroading.geometry.mesh import SIDES
from korean_trains_immersive_railroading.parts.coach import wheelset


def truck(m, x, end, motor):
    tag = "BOGEY_" + end
    m.group = tag
    m.box("dark", x, 0.631, 0, 2.67, 0.284, 1.481)
    for s in SIDES:
        m.box("steel", x, 0.556, 1.054 * s, 2.743, 0.204, 0.225)
        m.box("alloy", x, 0.495, 1.174 * s, 1.794, 0.067, 0.076)
        m.box("iron", x, 0.406, 1.107 * s, 1.724, 0.094, 0.141)
        for i, r in enumerate((0.292, 0.327, 0.314, 0.327, 0.28)):
            m.cylinder(
                "rubber" if i % 2 else "iron",
                x,
                0.684 + i * 0.063,
                s * 1.047,
                r,
                0.063,
                True,
                12,
            )
        m.cylinder(
            "steel", x, 0.57, 1.283 * s, 0.067, 1.088, steps=10, longitudinal=True
        )
        m.cylinder(
            "silver",
            x + 0.668,
            0.57,
            1.283 * s,
            0.037,
            0.249,
            steps=10,
            longitudinal=True,
        )
        for d in SIDES:
            a = x + 1.25 * d
            if motor:
                m.cylinder(
                    "iron", a - 0.32 * d, 0.444, s * 0.297, 0.242, 0.56, steps=12
                )
            m.box("steel", a, 0.493, s * 1.096, 0.465, 0.244, 0.27)
            m.box("alloy", a, 0.785, s * 1.071, 0.551, 0.092, 0.245)
            for col, r, z in [
                ("iron", 0.167, 1.226),
                ("alloy", 0.117, 1.27),
                ("steel", 0.071, 1.31),
            ]:
                m.cylinder(col, a, 0.43, s * z, r, 0.057, steps=12)
            m.box("iron", a + d * 0.362, 0.453, s * 0.912, 0.159, 0.382, 0.172)
            m.box(
                "steel", a - d * 0.493, 0.604, s * 1.21, 0.112, 0.569, 0.125, d * 0.123
            )
            for j in range(4):
                m.cylinder(
                    "alloy" if j % 2 else "iron",
                    a - 0.267 * d,
                    0.673 + j * 0.053,
                    s * 1.124,
                    0.096,
                    0.053,
                    True,
                    10,
                )
            m.cylinder("dark", x + d * 0.726, 0.574, s * 1.29, 0.083, 0.131, steps=10)
    for i, d in enumerate(SIDES, 1):
        m.group = f"{tag}_WHEEL_{i}"
        wheelset(m, x + 1.25 * d)


def hvac(m, x):
    for y, length, w, h, col in (
        (3.805, 3.84, 2.13, 0.15, "steel"),
        (3.93, 3.69, 2.07, 0.189, "alloy"),
        (4.049, 3.48, 1.93, 0.053, "nickel"),
    ):
        m.box(col, x, y, 0, length, h, w)
    for s in SIDES:
        for dz in (0.51, 1.41):
            m.box("iron", x + s * dz, 3.916, 1.044 * s, 0.711, 0.151, 0.026)
            for i in range(3):
                m.box(
                    "silver",
                    x + s * dz,
                    3.873 + 0.046 * i,
                    1.063 * s,
                    0.708,
                    0.018,
                    0.021,
                )
        m.cylinder("iron", x + s * 0.855, 4.085, 0, 0.59, 0.027, True)
        for i in range(-6, 7):
            m.box(
                "alloy",
                x + s * 0.855 + i * 0.084,
                4.104,
                0,
                0.04,
                0.019,
                1.122 - 0.018 * i * i,
            )
        m.box("nickel", x, 4.083, s * 0.855, 3.271, 0.029, 0.049)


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
