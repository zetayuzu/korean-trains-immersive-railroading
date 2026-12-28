from itertools import pairwise

from korean_trains_immersive_railroading.geometry.mesh import SIDES
from korean_trains_immersive_railroading.parts.coach import sign, window
from korean_trains_immersive_railroading.parts.markings import relief

from .layout import HALF, PITCH, WIDTH


def sides(m):
    # Look at each side from the platform. Both doors are on the right.
    # The washroom and its facing window are at the +X end only.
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
        # The -X luggage end has a blank steel panel behind the rack.
        if s < 0:
            strip("red", -HALF, -10.68, 2.055, 2.89)
            strip("red", -9.98, -8.82, 2.055, 2.89)
            strip("red", 8.82, 9.98, 2.055, 2.89)
            strip("hall", 8.82, 9.98, 2.055, 2.89, 0.024, 1.475)
            strip("rubber", -10.68, -9.98, 2.055, 2.89)
            strip("frost", -10.616, -10.044, 2.10, 2.845, 0.025, 1.594)
        else:
            strip("red", -HALF, -8.82, 2.055, 2.89)
            strip("hall", -HALF, -8.82, 2.055, 2.89, 0.024, 1.475)
            strip("red", 8.82, 9.0, 2.055, 2.89)
            strip("red", 10.16, 10.30, 2.055, 2.89)
            for y in (2.081, 2.864):
                strip("rubber", 9.0, 10.16, y - 0.026, y + 0.026)
            for x in (9.03, 10.13):
                strip("rubber", x - 0.03, x + 0.03, 2.107, 2.838)
            glass(9.06, 10.10, 2.107, 2.838)
            strip("silver", 9.0, 10.16, 2.222, 2.258, 0.042, 1.385)
            for x in (9.03, 9.58, 10.13):
                strip("steel", x - 0.019, x + 0.019, 2.059, 2.25, 0.073, 1.41)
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
        # Plug door, orange inner panel, recessed rounded glass and vertical grab.
        strip("enamel", 9.98, 10.30, 0.94, 1.925)
        strip("red", 9.98, 10.30, 1.925, 2.055)
        strip("red", 9.98, 10.30, 2.89, 3.055)
        strip("blue", 9.98, 10.30, 3.055, 3.31)
        if s < 0:
            strip("red", 9.98, 10.30, 2.055, 2.89)
        strip("enamel", 11.35, HALF, 0.94, 1.925)
        strip("blue", 11.35, HALF, 1.925, 3.31)
        strip("blue", 10.30, 11.35, 2.91, 3.31)
        strip("blue", 10.30, 11.35, 1.925, 2.005)
        strip("shade", 10.30, 11.35, 0.575, 1.925)
        strip("edge", 10.32, 11.33, 0.60, 1.925, 0.03, 1.587)
        strip("orange", 10.30, 11.35, 1.2, 2.005, 0.028, 1.463)
        strip("orange", 10.30, 11.35, 2.91, 3.22, 0.028, 1.463)
        window(
            m,
            s,
            s * 10.825,
            2.4575,
            0.56,
            0.83,
            0.145,
            (1.05, 0.905),
            "blue",
            "orange",
            skin=WIDTH,
            liner=1.449,
        )
        for x in (10.30, 11.35):
            strip("rubber", x - 0.016, x + 0.016, 0.58, 3.07, 0.032, 1.605)
        strip("navy", 10.30, 11.35, 3.055, 3.091, 0.04, 1.606)
        for x in (-11.34, 11.43):
            strip("steel", x - 0.021, x + 0.021, 1.30, 2.29, 0.044, 1.658)
            for y in (1.30, 2.29):
                strip("iron", x - 0.033, x + 0.033, y - 0.022, y + 0.022, 0.085, 1.634)
        strip("steel", 11.066, 11.251, 1.415, 1.661, 0.03, 1.622)
        strip("trim", 11.09, 11.227, 1.443, 1.636, 0.02, 1.644)
        strip("silver", 11.10, 11.14, 1.474, 1.608, 0.035, 1.661)
        m.cylinder("bronze", s * 10.829, 3.165, s * 1.61, 0.059, 0.07)
        m.cylinder("light", s * 10.829, 3.165, s * 1.655, 0.043, 0.028)
        strip("slot", -0.42, 0.42, 1.06, 1.34, 0.026, 1.606)
        for i in range(5):
            y = 1.09 + i * 0.052
            strip("silver", -0.39, 0.39, y, y + 0.02, 0.03, 1.628)
        # The livery and wordmark face the platform, not the car's local +X.
        relief(m, (s * 7.915, 1.51, s * 1.601), 2.36, "logo", side=s)
        strip("steel", -0.92, 0.92, 1.466, 1.832, 0.046, 1.615)
        sign(m, "board", 0, 1.65, s * 1.641, 1.77, 0.312)
        sign(m, "number", -s * 4.9, 1.215, s * 1.61, 0.778, 0.201)
        sign(m, "car", s * 10.825, 1.677, s * 1.611, 0.165, 0.165)


def roof(m):
    # Tangent changes are strongest at the eave. Continue the section
    # into both end walls, leaving a flat central strip for roof fittings.
    half = [
        (1.60, 3.31),
        (1.588, 3.395),
        (1.55, 3.468),
        (1.492, 3.529),
        (1.395, 3.583),
        (1.24, 3.625),
        (1.035, 3.658),
        (0.775, 3.681),
        (0.415, 3.694),
        (0, 3.70),
    ]
    section = half + [(-z, y) for z, y in reversed(half[:-1])]
    for (z, y), (v, h) in pairwise(section):
        m.face("roof", (-HALF, y, z), (HALF, y, z), (HALF, h, v), (-HALF, h, v))
        for s in SIDES:
            m.face(
                "shade",
                (s * HALF, 3.31, 0),
                (s * HALF, y, z),
                (s * HALF, h, v),
                reverse=s > 0,
            )
    for s in SIDES:
        m.box("silver", 0, 3.31, s * 1.6, 22.98, 0.036, 0.046)
        for x in (-10.76, 10.76):
            m.box("steel", x, 3.625, s * 1.115, 0.32, 0.109, 0.154)
            m.box("edge", x, 3.675, s * 1.115, 0.38, 0.036, 0.162)


def shell(m):
    m.group = "FRAME_1"
    m.box("trim", 0, 1.01, 0, 22.98, 0.22, 2.98)
    m.box("floor", 0, 1.16, 0, 23, 0.08, 2.98)
    for s in SIDES:
        m.box("floor_edge", 0, 1.201, 0.405 * s, 18.42, 0.004, 0.043)
        m.box("silver", 0, 1.202, 0.38 * s, 18.42, 0.004, 0.009)
        # Fairing surrounds the underfloor climate unit and leaves the trucks exposed.
        for end in SIDES:
            # Sloped cutouts clear the rotating side frames.
            a, b = 5.786 * end, 6.32 * end
            front = [(x, y, s * 1.551) for x, y in ((a, 0.442), (b, 0.94), (a, 0.988))]
            rear = [(x, y, s * 1.429) for x, y, _ in front]
            m.face("enamel", *front, reverse=s != end)
            m.face("shade", *rear, reverse=s == end)
            m.join("shade", front, rear, reverse=s == end)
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
    roof(m)
    for s in SIDES:
        # Steel end face, concertina, marker lamps, orange vestibule door.
        for d in SIDES:
            m.box("shade", s * 11.465, 2.125, d * 1.003, 0.10, 2.37, 0.954)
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
