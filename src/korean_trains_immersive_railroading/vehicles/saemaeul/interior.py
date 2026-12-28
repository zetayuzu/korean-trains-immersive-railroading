import itertools

from korean_trains_immersive_railroading.geometry.mesh import SIDES

from .layout import FIRST_WINDOW, WINDOW_PITCH


def cabin(m):
    m.group = "INTERIOR_1"
    for x in (-10.245, 8.279):
        m.box("ivory", x, 2.982, 0, 0.084, 0.335, 2.778)
        for s in SIDES:
            m.box("pearl", x, 2, s * 0.909, 0.078, 1.63, 0.975)
            m.box("sand", x, 2, s * 0.435, 0.11, 1.63, 0.053)
            m.box("steel", x, 2.81, s * 0.95, 0.115, 0.042, 1.02)
            q = x + s * 0.046
            m.face(
                "exit",
                (q, 2.865, 0.205 * s),
                (q, 2.865, -0.205 * s),
                (q, 3.042, -0.205 * s),
                (q, 3.042, 0.205 * s),
            )
    for s in SIDES:
        # Curve the lining down to the window band behind the luggage rack.
        lining = [(1.01, 3.155), (1.19, 3.136), (1.302, 3.09), (1.38, 2.995)]
        for (z0, y0), (z1, y1) in itertools.pairwise(lining):
            m.face(
                "ivory",
                (-10.245, y0, s * z0),
                (8.279, y0, s * z0),
                (8.279, y1, s * z1),
                (-10.245, y1, s * z1),
                reverse=s < 0,
            )
        m.box("pearl", -0.983, 2.885, s * 1.098, 18.45, 0.064, 0.58)
        m.box("rim", -0.983, 2.917, s * 0.816, 18.45, 0.126, 0.058)
        m.box("red", -0.983, 2.934, s * 0.786, 18.45, 0.034, 0.016)
        m.box("silver", 0, 3.12, s * 0.569, 22.83, 0.078, 0.257)
        m.box("shadow", 0, 3.142, s * 0.36, 22.83, 0.027, 0.022)
        for i in range(8):
            x = FIRST_WINDOW + i * WINDOW_PITCH
            m.box("rim", x, 3.148, s * 0.24, 0.04, 0.023, 0.44)
            m.box("steel", x, 2.931, s * 0.776, 0.107, 0.067, 0.02)
            m.box("ivory", x, 2.931, s * 0.764, 0.065, 0.029, 0.01)
        for row in range(16):
            x = FIRST_WINDOW + (row - 0.5) * WINDOW_PITCH / 2
            m.box("dark", x, 1.367, s * 0.842, 0.27, 0.36, 0.58)
            m.box("wine", x, 1.507, s * 0.842, 0.51, 0.121, 1.028)
            for z in (0.315, 0.844, 1.36):
                m.box("rim", x - 0.04, 1.697, s * z, 0.492, 0.214, 0.055)
                m.box("steel", x - 0.266, 1.73325, s * z, 0.062, 0.1035, 0.059)
                m.box("dark", x - 0.002, 1.811, s * z, 0.454, 0.052, 0.061)
            for z in (s * 0.578, s * 1.106):
                m.box("red", x - 0.041, 1.591, z, 0.515, 0.122, 0.456)
                m.box("velvet", x + 0.234, 1.936, z, 0.131, 0.819, 0.456, 0.179)
                m.box("berry", x + 0.151, 1.969, z, 0.052, 0.597, 0.379, 0.129)
                m.box("wine", x + 0.207, 1.936, z - 0.214, 0.173, 0.758, 0.051, 0.162)
                m.box("wine", x + 0.207, 1.936, z + 0.214, 0.173, 0.758, 0.051, 0.162)
                m.box("red", x + 0.295, 2.264, z, 0.206, 0.202, 0.431, 0.045)
                m.box(
                    "ivory",
                    x + 0.272,
                    2.25,
                    z,
                    0.252,
                    0.245,
                    0.314,
                    0.055,
                    rear="cover",
                )
                for wing in SIDES:
                    m.box(
                        "red",
                        x + 0.18,
                        2.24,
                        z + wing * 0.19,
                        0.184,
                        0.235,
                        0.069,
                        0.016,
                    )
                    m.box(
                        "velvet",
                        x + 0.137,
                        2.064,
                        z + wing * 0.197,
                        0.119,
                        0.135,
                        0.065,
                        -0.027,
                    )
                m.box("sand", x + 0.312, 1.88, z, 0.04, 0.242, 0.35, 0.053)
                m.box("steel", x + 0.35, 2, z, 0.028, 0.04, 0.069)
    m.group = "INTERIOR_2_FULLBRIGHT"
    for s in SIDES:
        for i in range(20):
            m.box("glow", -10.546 + i * 1.11, 3.082, s * 0.569, 1.035, 0.019, 0.18)
