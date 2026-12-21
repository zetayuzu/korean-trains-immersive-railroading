from korean_trains_immersive_railroading.geometry.mesh import SIDES
from korean_trains_immersive_railroading.parts.coach import sign, wheelset
from korean_trains_immersive_railroading.parts.markings import relief

from .layout import HALF, PITCH, PIVOT, WIDTH


def sides(m):
    # The boarding door is on the viewer's right on BOTH sides. Rotate the
    # whole layout, including vestibule windows, 180 degrees about the vertical.
    for s in SIDES:

        def strip(color, a, b, lo, hi, depth=0.12, z=WIDTH - 0.06, side=s):
            m.box(
                color,
                side * (a + b) / 2,
                (lo + hi) / 2,
                side * z,
                b - a,
                hi - lo,
                depth,
            )

        def glass(a, b, lo, hi, side=s):
            m.group = "SHELL_2_ALPHA"
            for normal in SIDES:
                points = [
                    (side * x, y, side * 1.555)
                    for x, y in ((a, lo), (b, lo), (b, hi), (a, hi))
                ]
                m.face("glass", *points, reverse=normal < 0)
            m.group = "SHELL_1"

        m.group = "SHELL_1"
        strip("enamel", -HALF, 9.98, 1.0, 1.925)
        strip("shade", -HALF, 9.98, 0.94, 1.0)
        strip("red", -HALF, 9.98, 1.925, 2.055)
        strip("red", -HALF, 9.98, 2.89, 3.055)
        strip("blue", -HALF, 9.98, 3.055, 3.235)
        strip("blue_light", -HALF, 9.98, 3.218, 3.244, 0.02, 1.606)
        strip("white", -HALF, 9.98, 3.235, 3.31)
        strip("red_light", -HALF, 9.98, 2.995, 3.022, 0.014, 1.604)
        for a, b in ((-HALF, -10.68), (-9.98, -8.82), (8.82, 9.98)):
            strip("red", a, b, 2.055, 2.89)
            strip("hall", a, b, 2.055, 2.89, 0.024, 1.475)
        strip("hall", -HALF, 9.98, 1.2, 2.055, 0.028, 1.473)
        strip("hall", -HALF, 9.98, 2.89, 3.24, 0.028, 1.473)
        for y in (2.055, 2.89):
            strip("rubber", -8.82, 8.82, y - 0.055, y + 0.055, 0.165, 1.53)
            strip("seal", -8.82, 8.82, y - 0.016, y + 0.016, 0.019, 1.617)
        # Nine flush panes, two rows per pane with a slim central blind guide.
        for i in range(10):
            a = (i - 4.5) * 2 * PITCH
            strip("rubber", a - 0.096, a + 0.096, 2.055, 2.89, 0.158, 1.528)
            strip("seal", a - 0.014, a + 0.014, 2.055, 2.89, 0.012, 1.612)
            strip("white", a - 0.104, a + 0.104, 2.02, 2.90, 0.065, 1.433)
            for j in range(5):
                strip(
                    "steel",
                    a - 0.058,
                    a + 0.058,
                    2.68 + 0.028 * j,
                    2.694 + 0.028 * j,
                    0.016,
                    1.396,
                )
            if i < 9:
                glass(a + 0.096, a + 1.864, 2.11, 2.835)
                strip("night", a + 0.966, a + 0.994, 2.11, 2.835, 0.024, 1.523)
                strip("silver", a + 0.97, a + 0.99, 2.11, 2.835, 0.02, 1.503)
                strip("trim", a + 0.095, a + 1.865, 2.822, 2.855, 0.12, 1.49)
                strip("steel", a + 0.095, a + 1.865, 2.045, 2.096, 0.16, 1.407)
        # Narrow service window at the end opposite the blue plug door.
        for x in (-10.64, -10.02):
            strip("trim", x - 0.04, x + 0.04, 2.055, 2.89)
        for y in (2.09, 2.855):
            strip("trim", -10.60, -10.06, y - 0.035, y + 0.035)
        glass(-10.60, -10.06, 2.125, 2.82)
        strip("silver", -10.66, -10.0, 2.245, 2.282, 0.045, 1.422)
        strip("steel", -10.66, -10.0, 2.205, 2.227, 0.045, 1.422)
        for a, b in ((9.98, 10.12), (11.26, HALF)):
            strip("enamel", a, b, 0.94, 1.925)
            strip("blue", a, b, 1.925, 3.31)
        strip("blue", 10.12, 11.26, 2.785, 3.31)
        strip("blue", 10.12, 11.26, 1.925, 1.965)
        strip("shade", 10.12, 11.26, 0.59, 1.925)
        strip("edge", 10.17, 11.21, 0.66, 1.925, 0.05, 1.587)
        strip("navy", 9.98, HALF, 3.09, 3.185, 0.095, 1.6)
        strip("blue_light", 9.98, HALF, 3.18, 3.214, 0.09, 1.6)
        strip("blue", 9.98, HALF, 3.31, 3.38, 0.2, 1.48)
        for x in (10.12, 11.26):
            strip("rubber", x - 0.019, x + 0.019, 0.58, 3.094, 0.035, 1.619)
            strip("steel", x - 0.025, x + 0.025, 0.94, 1.85, 0.044, 1.653)
            for y in (1.00, 1.77):
                strip("iron", x - 0.04, x + 0.04, y, y + 0.05, 0.09, 1.638)
        for a, b in ((10.12, 10.385), (10.995, 11.26)):
            strip("blue", a, b, 1.965, 2.785)
        for x in (10.41, 10.97):
            strip("rubber", x - 0.025, x + 0.025, 1.965, 2.785)
        for y in (1.99, 2.76):
            strip("rubber", 10.435, 10.945, y - 0.025, y + 0.025)
        for x in (10.45, 10.93):
            for y in (2.032, 2.718):
                strip("rubber", x - 0.018, x + 0.018, y - 0.018, y + 0.018)
        glass(10.435, 10.945, 2.015, 2.735)
        strip("iron", 10.94, 11.085, 1.47, 1.69, 0.03, 1.625)
        strip("silver", 10.96, 11.008, 1.485, 1.655, 0.035, 1.645)
        strip("trim", 10.045, 11.33, 0.515, 0.59, 0.31, 1.452)
        strip("rim", 10.055, 11.32, 0.54, 0.58, 0.07, 1.617)
        strip("steel", 10.5, 10.87, 3.197, 3.276, 0.105, 1.627)
        strip("light", 10.58, 10.79, 3.211, 3.258, 0.03, 1.69)
        strip("steel", -11.45, -11.39, 1.18, 1.95, 0.062, 1.627)
        # The livery and wordmark face the platform, not the car's local +X.
        relief(m, (s * 7.915, 1.51, s * 1.601), 2.36, "logo", side=s)
        strip("steel", -0.92, 0.92, 1.466, 1.832, 0.046, 1.615)
        sign(m, "board", 0, 1.65, s * 1.641, 1.77, 0.312)
        sign(m, "number", 0, 1.23, s * 1.61, 0.778, 0.201)
        sign(m, "car", s * 11.125, 2.036, s * 1.611, 0.154, 0.154)


def shell(m):
    m.group = "FRAME_1"
    m.box("trim", 0, 1.01, 0, 22.98, 0.22, 2.98)
    m.box("floor", 0, 1.16, 0, 23, 0.08, 2.98)
    for s in SIDES:
        m.box("floor_edge", 0, 1.201, 0.405 * s, 18.42, 0.004, 0.043)
        m.box("silver", 0, 1.202, 0.38 * s, 18.42, 0.004, 0.009)
        # Fairing surrounds the underfloor climate unit and leaves the trucks exposed.
        for end in SIDES:
            for i in range(7):
                m.box(
                    "shade",
                    end * (5.82 + i * 0.068),
                    0.715 + i * 0.024,
                    s * 1.49,
                    0.068,
                    0.546 - i * 0.048,
                    0.122,
                )
        m.box("enamel", 0, 0.715, s * 1.49, 11.572, 0.546, 0.122)
        m.box("edge", 0, 0.425, s * 1.429, 11.57, 0.057, 0.18)
        m.box("seam", 0, 0.873, s * 1.555, 11.57, 0.024, 0.018)
        for i in range(-3, 4):
            x = i * 1.592
            m.box("shade", x, 0.665, s * 1.554, 1.558, 0.35, 0.014)
            m.box("silver", x - 0.569, 0.756, s * 1.573, 0.16, 0.035, 0.031)
            if i in (-2, 0, 2):
                m.box("slot", x, 0.63, s * 1.565, 1.2, 0.23, 0.025)
                for j in range(5):
                    m.box("edge", x, 0.542 + j * 0.046, s * 1.579, 1.2, 0.016, 0.028)
            for d in SIDES:
                m.box("steel", x + d * 0.66, 0.507, s * 1.574, 0.086, 0.042, 0.019)
        m.box("dark", 0, 0.705, s * 0.712, 11.64, 0.485, 1.318)
        m.box("iron", 0, 0.448, s * 0.676, 11.2, 0.055, 1.245)
        for i in range(-3, 4):
            m.box("dark", i * 1.571, 0.41, s * 0.67, 0.083, 0.082, 1.32)
        m.box("dark", s * 10.795, 0.824, 0, 1.33, 0.162, 2.64)
        m.box("iron", s * 11.247, 0.855, 0, 0.728, 0.179, 0.224)
        m.box("trim", s * 11.63, 0.89, 0, 0.183, 0.205, 0.316)
        m.box("iron", s * 11.715, 0.89, s * 0.11, 0.07, 0.165, 0.153)
        for d in SIDES:
            m.box("steel", s * 11.266, 0.844, d * 0.804, 0.423, 0.072, 0.08)
            m.box("rubber", s * 11.412, 0.669, d * 0.804, 0.077, 0.323, 0.063)
            m.box("iron", s * 11.418, 0.524, d * 0.729, 0.088, 0.074, 0.176)
            m.box("red", s * 11.44, 0.839, d * 0.803, 0.089, 0.101, 0.094)
    m.group = "SHELL_1"
    # Stepped eaves with a continuous, low roof. No rooftop A/C on this type.
    for y, half in enumerate((1.575, 1.53, 1.469, 1.375, 1.238, 1.034, 0.72)):
        m.box(
            "roof" if y > 1 else "shade",
            0,
            3.335 + y * 0.055,
            0,
            2 * HALF,
            0.055,
            half * 2,
        )
    for i in range(-7, 8):
        m.box("edge", i * 1.47, 3.689, 0, 0.018, 0.017, 1.442)
    for s in SIDES:
        m.box("silver", 0, 3.313, s * 1.584, 22.97, 0.045, 0.07)
        m.box("enamel", s * 11.18, 3.6725, 0, 0.331, 0.055, 0.56)
        m.box("steel", s * 11.18, 3.688, 0, 0.176, 0.024, 0.39)
        # Steel end face, concertina, marker lamps, orange vestibule door.
        for d in SIDES:
            m.box("shade", s * 11.465, 2.126, d * 1.011, 0.10, 2.354, 0.97)
            m.box("silver", s * 11.522, 2.097, d * 1.406, 0.024, 2.23, 0.062)
            m.box("edge", s * 11.523, 1.316, d * 0.99, 0.018, 0.093, 0.91)
            for i in range(5):
                m.box(
                    "dark" if i % 2 else "rubber",
                    s * (11.533 + i * 0.036),
                    2.206,
                    d * 0.563,
                    0.036,
                    2.092,
                    0.17 if i % 2 else 0.211,
                )
            m.box("steel", s * 11.539, 1.537, d * 1.225, 0.051, 0.213, 0.246)
            m.box("trim", s * 11.568, 1.54, d * 1.225, 0.023, 0.157, 0.19)
            m.cylinder(
                "lamp",
                s * 11.589,
                1.54,
                d * 1.225,
                0.068,
                0.028,
                steps=12,
                longitudinal=True,
            )
            m.box("silver", s * 11.554, 2.563, d * 0.781, 0.086, 0.43, 0.04)
            for h in (2.35, 2.77):
                m.box("steel", s * 11.551, h, d * 0.781, 0.091, 0.053, 0.075)
        for i in range(5):
            m.box(
                "dark" if i % 2 else "rubber",
                s * (11.533 + i * 0.036),
                3.29,
                0,
                0.036,
                0.122 if i % 2 else 0.155,
                1.335,
            )
        m.box("iron", s * 11.592, 1.162, 0, 0.257, 0.08, 1.181)
        m.box("rim", s * 11.642, 1.201, 0, 0.147, 0.022, 0.945)
        m.box("orange", s * 11.416, 2.22, 0, 0.101, 2.07, 1.066)
        m.box("rubber", s * 11.416, 2.446, 0, 0.13, 0.84, 0.533)
        m.box("night", s * 11.416, 2.446, 0, 0.142, 0.761, 0.462)
        m.box("steel", s * 11.42, 1.885, s * 0.345, 0.16, 0.039, 0.221)
        m.box("trim", s * 11.349, 1.55, -s * 0.273, 0.058, 0.156, 0.232)


def bogies(m):
    for direction, x in (("FRONT", -PIVOT), ("REAR", PIVOT)):
        group = "BOGEY_" + direction
        m.group = group
        m.box("iron", x, 0.584, 0, 0.659, 0.254, 2.302)
        for s in SIDES:
            # KT-23 recessed air spring, radius rods, damper and side frames.
            m.box("dark", x, 0.427, s * 1.09, 1.81, 0.204, 0.287)
            m.box("iron", x, 0.351, s * 1.097, 1.81, 0.082, 0.304)
            m.box("dust", x, 0.396, s * 1.241, 0.431, 0.115, 0.035)
            m.box("steel", x, 0.391, s * 1.261, 0.251, 0.063, 0.023)
            for y, r, h, color in (
                (0.562, 0.345, 0.055, "dust"),
                (0.675, 0.362, 0.169, "rubber"),
                (0.775, 0.35, 0.04, "iron"),
                (0.841, 0.319, 0.085, "dark"),
            ):
                m.cylinder(color, x, y, s * 1.019, r, h, True, 16)
            for d in SIDES:
                a = x + d * 1.25
                m.box("iron", a, 0.743, s * 1.075, 1.277, 0.126, 0.302)
                m.box("dust", a, 0.815, s * 1.075, 1.285, 0.039, 0.313)
                m.box(
                    "iron",
                    x + d * 0.7,
                    0.555,
                    s * 1.076,
                    0.286,
                    0.41,
                    0.297,
                    -d * 0.184,
                )
                for y, h, r, paint in (
                    (0.357, 0.101, 0.081, "dark"),
                    (0.524, 0.25, 0.056, "steel"),
                    (0.706, 0.197, 0.07, "dust"),
                ):
                    m.cylinder(paint, x + d * 0.574, y, s * 1.293, r, h, True, 8)
                for y in (0.318, 0.796):
                    m.box("iron", x + d * 0.574, y, s * 1.254, 0.168, 0.048, 0.24)
                # Paired angled elastomer blocks either side of each axle box.
                for k in SIDES:
                    for j in range(4):
                        m.box(
                            "dark" if j % 2 == 0 else "dust",
                            a + k * (0.267 + j * 0.038),
                            0.5,
                            s * 1.096,
                            0.038,
                            0.349,
                            0.24,
                            -k * 0.148,
                        )
                    m.box("iron", a + k * 0.234, 0.331, s * 1.122, 0.136, 0.076, 0.27)
                m.box("iron", a, 0.44, s * 1.107, 0.429, 0.359, 0.254)
                m.cylinder("dark", a, 0.43, s * 1.242, 0.18, 0.066, steps=12)
                m.cylinder("dust", a, 0.43, s * 1.288, 0.139, 0.03, steps=12)
                m.cylinder("iron", a, 0.43, s * 1.307, 0.091, 0.021, steps=10)
                for y in (0.349, 0.511):
                    for k in SIDES:
                        m.box("rim", a + k * 0.082, y, s * 1.315, 0.039, 0.039, 0.026)
                m.box("dark", a + d * 0.491, 0.471, s * 0.824, 0.136, 0.385, 0.148)
                m.box("dust", a + d * 0.48, 0.593, s * 1.088, 0.081, 0.264, 0.06)
                m.box("slot", a + d * 0.487, 0.477, s * 1.262, 0.088, 0.349, 0.067)
                m.box("grease", a + d * 0.361, 0.296, s * 1.262, 0.33, 0.052, 0.076)
        for i, d in enumerate(SIDES, 1):
            m.group = f"{group}_WHEEL_{i}"
            wheelset(m, x + d * 1.25)


def seat(m):
    # Locate each seat relative to the row centre. The head cover, fold-down tray,
    # wrap-around wings and pads all have their own depth.
    m.box("indigo", 0, 1.541, 0, 0.52, 0.102, 0.489)
    m.box("cobalt", -0.047, 1.616, 0, 0.495, 0.112, 0.481)
    m.box("rim_blue", -0.287, 1.59, 0, 0.048, 0.087, 0.454)
    m.box("indigo", 0.211, 1.966, 0, 0.123, 0.832, 0.481, 0.142)
    m.box("cloth", 0.145, 1.979, 0, 0.088, 0.671, 0.426, 0.116)
    m.box("cobalt", 0.089, 2.002, 0, 0.04, 0.571, 0.335, 0.094)
    for d in SIDES:
        m.box("cloth", 0.158, 1.987, d * 0.214, 0.161, 0.731, 0.064, 0.145)
        m.box("rim_blue", 0.109, 2.029, d * 0.199, 0.102, 0.531, 0.035, 0.089)
        m.box("marine", 0.186, 2.281, d * 0.213, 0.19, 0.211, 0.055, 0.047)
    m.box("cobalt", 0.252, 2.305, 0, 0.174, 0.199, 0.422, 0.051)
    m.box("white", 0.245, 2.304, 0, 0.209, 0.207, 0.318, 0.049, rear="cover")
    m.box("white", 0.221, 2.177, 0, 0.212, 0.089, 0.315, 0.014)
    m.box("tray", 0.286, 1.934, 0, 0.054, 0.255, 0.311, 0.044)
    m.box("silver", 0.313, 1.939, 0, 0.023, 0.206, 0.278, 0.034)
    m.box("dark", 0.336, 2.047, 0, 0.027, 0.042, 0.064)
    m.box("marine", 0.252, 1.716, 0, 0.065, 0.109, 0.343, 0.018)


def cabin(m):
    m.group = "INTERIOR_1"
    m.box("hall", 0, 3.318, 0, 22.89, 0.085, 2.96)
    m.box("silver", 0, 3.257, 0, 18.2, 0.079, 0.664)
    m.box("steel", 0, 3.206, 0, 18.2, 0.044, 0.281)
    for s in SIDES:
        # Stepped vault and overhead turquoise glass luggage shelves.
        for j in range(6):
            m.box(
                "white",
                0,
                3.267 - 0.013 * j * j,
                s * (0.431 + j * 0.19),
                18.1,
                0.096,
                0.194,
            )
        m.box("aqua", 0, 2.921, s * 1.157, 17.92, 0.049, 0.586)
        m.box("rail", 0, 2.952, s * 0.862, 17.92, 0.102, 0.064)
        m.box("cyan", 0, 2.979, s * 0.858, 17.92, 0.038, 0.081)
        m.box("ink", 0, 2.903, s * 0.881, 17.92, 0.029, 0.069)
        m.box("ice", 0, 2.902, s * 1.184, 17.92, 0.041, 0.405)
        for n in range(10):
            x = (n - 4.5) * 2 * PITCH
            m.box("silver", x, 3.002, s * 1.159, 0.057, 0.161, 0.642)
            for j in range(6):
                m.box(
                    "shade",
                    x,
                    3.215 - 0.013 * j * j,
                    s * (0.431 + j * 0.19),
                    0.039,
                    0.023,
                    0.19,
                )
        m.box("steel", 0, 1.845, s * 1.431, 17.96, 0.058, 0.058)
        for n in range(18):
            x = (n - 8.5) * PITCH
            m.box("trim", x, 2.948, s * 0.823, 0.117, 0.061, 0.026)
            m.box("white", x, 2.949, s * 0.808, 0.071, 0.025, 0.008)
            m.box("trim", x, 1.352, s * 0.894, 0.258, 0.304, 0.597)
            m.box("iron", x, 1.269, s * 0.894, 0.458, 0.115, 0.685)
            m.box("indigo", x, 1.501, s * 0.894, 0.483, 0.065, 1.06)
            for z in (0.359, 0.893, 1.427):
                m.box("tray", x, 1.714, s * z, 0.412, 0.239, 0.05)
                m.box("marine", x - 0.017, 1.826, s * z, 0.464, 0.065, 0.064)
                m.box("silver", x - 0.226, 1.736, s * z, 0.05, 0.129, 0.053)
            for z in (0.626, 1.16):
                seat(m.translated((x, 0, s * z)))

        # Open automatic doors, wall-mounted utilities and offset service rooms.
        x = s * 9.13
        m.box("hall", x, 3.098, 0, 0.091, 0.366, 2.96)
        for d in SIDES:
            m.box("hall", x, 2.057, d * 0.993, 0.091, 1.714, 0.966)
            m.box("steel", x, 2.064, d * 0.508, 0.122, 1.728, 0.049)
            m.box("night", x, 2.318, d * 0.712, 0.11, 1.049, 0.346)
            for y in (2.344, 2.388):
                m.box("silver", x, y, d * 0.712, 0.116, 0.017, 0.346)
            m.box("trim", x - s * 0.051, 1.79, d * 1.123, 0.048, 0.098, 0.157)
            for delta in SIDES:
                m.box(
                    "silver",
                    x - s * 0.08,
                    1.794,
                    d * 1.123 + delta * 0.038,
                    0.016,
                    0.053,
                    0.049,
                )
        a = x - s * 0.049
        m.face(
            "exit",
            (a, 2.967, -s * 0.202),
            (a, 2.967, s * 0.202),
            (a, 3.156, s * 0.202),
            (a, 3.156, -s * 0.202),
        )
        # Service partition opposite the boarding door. Keep the aisle open.
        m.box("shade", s * 9.95, 2.246, -s * 1.017, 1.44, 2.06, 0.078)
        m.box("white", s * 9.956, 2.168, -s * 0.964, 0.931, 1.88, 0.051)
        m.box("steel", s * 9.575, 2.116, -s * 0.926, 0.033, 0.312, 0.037)
        m.box("rail", s * 9.956, 2.669, -s * 0.926, 0.207, 0.153, 0.034)
        for i in range(6):
            m.box("seam", s * 9.98, 1.413 + i * 0.039, -s * 0.929, 0.501, 0.023, 0.035)
        for end in (9.24, 10.657):
            m.box("shade", s * end, 2.246, -s * 1.25, 0.08, 2.06, 0.47)
        for level in (1.31, 1.779):
            for z in range(5):
                m.box(
                    "silver",
                    s * 9.587,
                    level,
                    s * (0.968 + 0.094 * z),
                    0.698,
                    0.038,
                    0.032,
                )
        for xx in (9.275, 9.91):
            m.box("steel", s * xx, 1.56, s * 1.107, 0.028, 0.696, 0.031)
        m.box("silver", s * 9.594, 1.266, s * 1.293, 0.735, 0.085, 0.081)
    m.group = "INTERIOR_2_FULLBRIGHT"
    for s in SIDES:
        for i in range(18):
            m.box("bulb", (i - 8.5) * PITCH, 3.203, s * 0.248, 0.937, 0.029, 0.127)
            m.box("ice", (i - 8.5) * PITCH, 3.076, s * 1.041, 0.962, 0.026, 0.184)
        m.box("bulb", s * 10.32, 3.253, 0, 0.624, 0.025, 0.346)
