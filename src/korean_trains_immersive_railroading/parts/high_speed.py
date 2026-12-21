from korean_trains_immersive_railroading.geometry.mesh import SIDES


def truck(m, x, side, motor, *, independent=False):
    """Two axles and their suspension. Only shared bogies carry a gangway."""
    group = "BOGEY_" + side
    m.group = group
    m.box("dark", x, 0.55, 0, 2.85, 0.21, 1.65)
    m.box("iron", x, 0.675, 0, 0.79, 0.28, 2.25)
    if not motor and not independent:
        # Follow the bisector of the joint as IR rotates the truck.
        m.box("rubber", x, 2.205, 0, 0.604, 2.192, 2.138)
        for d in SIDES:
            m.box("steel", x, 2.19, d * 1.111, 0.187, 2.222, 0.12)
    for s in SIDES:
        m.box("iron", x, 0.455, s * 1.04, 2.96, 0.265, 0.265)
        m.box("steel", x, 0.366, s * 1.16, 2.13, 0.092, 0.066)
        m.box("dark", x, 0.56, s * 1.07, 1.40, 0.22, 0.25)
        # Paired dampers and a broad central air spring under the joint.
        for i in range(5):
            m.cylinder(
                ("iron", "steel", "silver", "steel", "iron")[i],
                x,
                0.74 + i * 0.075,
                s * 1.048,
                (0.25, 0.31, 0.335, 0.31, 0.25)[i],
                0.075,
                True,
            )
        for h, dx in ((0.595, -0.18), (0.392, 0.32)):
            m.cylinder(
                "silver", x + dx, h, s * 1.239, 0.042, 1.36, steps=10, longitudinal=True
            )
            m.cylinder(
                "spring",
                x + dx + 0.305,
                h,
                s * 1.239,
                0.074,
                0.78,
                steps=12,
                longitudinal=True,
            )
            for d in SIDES:
                m.cylinder("iron", x + dx + d * 0.683, h, s * 1.246, 0.083, 0.112)
                m.cylinder("silver", x + dx + d * 0.683, h, s * 1.313, 0.036, 0.03)
        for d in SIDES:
            a = x + d * 1.50
            m.box("iron", a, 0.65, s * 1.04, 0.685, 0.13, 0.27)
            m.box("steel", a - d * 0.56, 0.608, s * 1.078, 0.42, 0.128, 0.2, d * 0.19)
            for i in range(5):
                m.cylinder(
                    "dark" if i % 2 else "steel",
                    a - d * 0.33,
                    0.67 + i * 0.053,
                    s * 1.085,
                    0.108,
                    0.053,
                    True,
                    12,
                )
            m.box("spring", a, 0.46, s * 1.086, 0.336, 0.29, 0.265)
            for r, z, c in (
                (0.16, 1.21, "iron"),
                (0.121, 1.27, "steel"),
                (0.062, 1.31, "silver"),
            ):
                m.cylinder(c, a, 0.46, s * z, r, 0.068)
            for u in SIDES:
                m.box("dark", a + u * 0.072, 0.44, s * 1.31, 0.022, 0.033, 0.038)
    for i, d in enumerate(SIDES, 1):
        m.group = f"{group}_WHEEL_{i}"
        a = x + 1.5 * d
        m.cylinder("iron", a, 0.46, 0, 0.097, 2.16)
        for s in SIDES:
            m.cylinder("silver", a, 0.46, s * 0.758, 0.46, 0.134, steps=32)
            m.cylinder("iron", a, 0.46, s * 0.83, 0.414, 0.04, steps=24)
            m.cylinder("steel", a, 0.46, s * 0.86, 0.274, 0.031, steps=24)
        if motor:
            m.cylinder("dark", a, 0.46, 0, 0.298, 0.87)
        else:
            for z in (-0.405, 0, 0.405):
                m.cylinder("steel", a, 0.46, z, 0.29, 0.094)
