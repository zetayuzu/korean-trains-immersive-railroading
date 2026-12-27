from korean_trains_immersive_railroading.geometry.mesh import SIDES

FLOOR = 1.786

DRIVER = 5.032


def speedometer(m, panel, rotate, z):
    panel("speed", 4.262, 2.629, z, 0.269, 0.269)
    m.group = "GAUGE_SPEED_" + str(1 if z < 0 else 2)
    # Red pointer, turning in the plane of the dial.
    m.face(
        "red",
        (4.269, 2.64, z - 0.009),
        (4.269, 2.620, z + 0.009),
        (4.269, 2.55, z + 0.09),
    )
    rotate(m.group, 4.269, 2.629, z, (-1, 0, 0), 260)
    m.group = "CAB_INTERIOR_1"


def instrument_panel(m, panel, rotate):
    m.box("rubber", 4.104, 2.809, 0, 0.192, 0.049, 2.094)
    for i in range(-2, 3):
        z = i * 0.382
        m.box("rubber", 4.129, 2.63, z, 0.165, 0.357, 0.373, -0.045)
        m.box("screen", 4.223, 2.632, z, 0.032, 0.282, 0.318, -0.036)
        if abs(i) == 1:
            speedometer(m, panel, rotate, z)
        elif not i:
            panel("pc", 4.259, 2.688, 0, 0.291, 0.061)
            for j in range(8):
                m.box(
                    "green" if j < 6 else "yellow",
                    4.26,
                    2.569,
                    (j - 3.5) * 0.034,
                    0.011,
                    0.046,
                    0.021,
                )
        else:
            for j in range(3):
                for k in range(5):
                    m.box(
                        ("aqua", "green", "ink", "yellow", "ruby")[(k + 2 * j) % 5],
                        4.264,
                        2.546 + j * 0.084,
                        z + (k - 2) * 0.055,
                        0.013,
                        0.043,
                        0.039,
                    )


def cab(m, *, walkthrough=False, compact=False, displays=instrument_panel):
    cfg = {}

    def panel(text, x, y, z, w, h):
        m.face(
            text,
            (x, y - h / 2, z + w / 2),
            (x, y - h / 2, z - w / 2),
            (x, y + h / 2, z - w / 2),
            (x, y + h / 2, z + w / 2),
        )

    def rotate(name, x, y, z, axis, angle):
        cfg[name] = {
            "ROT": {
                "POINT": dict(zip("XYZ", (x + m.origin[0], y + m.origin[1], z))),
                "AXIS": dict(zip("XYZ", axis)),
                "DEGREES": angle,
            }
        }

    m.group = "CAB_INTERIOR_1"
    if compact:
        # The ITX side lights and crew doors extend behind the driver.
        # Leave this recess and the aisle open to the passenger compartment.
        m.box("lamp", 4.68, 3.802, 0, 0.234, 0.032, 0.98)
        m.box("pearl", 4.68, 3.871, 0, 0.34, 0.10, 1.06)
    else:
        m.box("shadow", 4.706, FLOOR - 0.062, 0, 3.06, 0.124, 2.461)
        if walkthrough:
            for side in SIDES:
                m.box("pearl", 5.863, 2.71, side * 0.946, 0.10, 2.32, 0.96)
                m.box("mask", 5.805, 2.71, side * 0.449, 0.06, 2.32, 0.055)
            m.box("slate", 5.863, 3.78, 0, 0.12, 0.18, 0.90)
        else:
            m.box("pearl", 5.863, 2.563, 0, 0.079, 1.989, 2.482)
            m.box("mask", 5.805, 2.51, 0, 0.055, 1.85, 0.804)
            m.box("ink", 5.766, 2.757, 0, 0.026, 0.801, 0.558)
        m.box("silver", 5.36, 3.571, 0, 0.994, 0.084, 2.256)
        m.box("lamp", 5.401, 3.521, 0, 0.184, 0.031, 0.783)
        for s in SIDES:
            m.box("mask", 4.916, 2.247, s * 1.193, 1.931, 0.919, 0.052)
            m.box("slate", 5.494, 3.034, s * 1.177, 0.895, 0.793, 0.071)
            z = s * 0.406
            m.cylinder("iron", DRIVER + 0.12, 1.914, z, 0.073, 0.506, True)
            m.box("seat", DRIVER + 0.12, 2.077, z, 0.491, 0.138, 0.501)
            m.box("slate", DRIVER + 0.435, 2.468, z, 0.138, 0.859, 0.52, 0.097)
            m.box("seat", DRIVER + 0.365, 2.521, z, 0.061, 0.795, 0.492, 0.097)
            m.box("seat", DRIVER + 0.483, 2.935, z, 0.19, 0.196, 0.307)
            for a in SIDES:
                m.box("iron", DRIVER + 0.148, 2.277, z + a * 0.271, 0.386, 0.07, 0.072)
            if walkthrough or displays is not instrument_panel:
                # Leave the wings of the wraparound display visible.
                m.box("slate", 4.168, 2.048, s * 0.93, 0.835, 0.745, 0.368)
            else:
                m.box("slate", 4.168, 2.251, s * 0.93, 0.835, 1.151, 0.368)
            m.box("dark", 3.908, 2.75, s * 0.924, 0.309, 0.234, 0.397)
            for i in range(6):
                m.box("chrome", 4.67 + 0.084 * i, 2.378, s * 1.157, 0.052, 0.034, 0.056)
    m.box("dark", 3.864, 2.184, 0, 0.611, 1.194, 2.133)
    m.box("slate", 4.272, 2.404, 0, 0.706, 0.102, 2.06)
    m.box("mask", 4.57, 2.377, 0, 0.128, 0.082, 2.04)
    displays(m, panel, rotate)
    for i, (tag, title, z, paint) in enumerate(
        (
            ("THROTTLE_1", "견인", -0.62, "dark"),
            ("REVERSER_1", "역전", 0, "yellow"),
            ("TRAIN_BRAKE_1", "제동", 0.624, "red"),
        )
    ):
        m.group = "CAB_INTERIOR_1"
        m.box("iron", 4.45, 2.489, z, 0.29, 0.066, 0.174)
        m.box("ink", 4.45, 2.524, z, 0.235, 0.022, 0.034)
        for k in range(7):
            m.box("chrome", 4.351 + k * 0.033, 2.525, z - 0.042, 0.009, 0.012, 0.032)
        panel(title, 4.637, 2.397, z, 0.126, 0.054)
        m.group = tag
        m.box("steel", 4.45, 2.575, z, 0.039, 0.176, 0.037)
        m.cylinder(paint, 4.45, 2.673, z, 0.042, 0.139, steps=10)
        rotate(tag, 4.45, 2.493, z, (0, 0, 1), -36)
    for tag, title, z, paint in (
        ("HORN_CONTROL_1_PRESS", "기적", 0.266, "yellow"),
        ("ENGINE_START_1_TOGGLE", "시동", -0.26, "green"),
    ):
        m.group = "CAB_INTERIOR_1"
        m.cylinder("ink", 4.514, 2.464, z, 0.059, 0.047, True)
        panel(title, 4.637, 2.397, z, 0.126, 0.054)
        m.group = tag + "_TL_-0.018_Y"
        m.cylinder(paint, 4.514, 2.51, z, 0.042, 0.056, True)
    return cfg
