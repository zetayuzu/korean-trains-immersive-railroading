from itertools import pairwise

from korean_trains_immersive_railroading.geometry.mesh import SIDES

from .layout import PITCH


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
    # Taper the shoulder above each bolster, keeping the printed cover flat.
    shoulder = [
        (0.196, -0.222),
        (0.076, -0.222),
        (0, -0.19),
        (-0.004, -0.143),
        (-0.004, 0.143),
        (0, 0.19),
        (0.076, 0.222),
        (0.196, 0.222),
    ]
    front = [(0.175 - dy * 0.17, 2.392 - dy, z) for dy, z in shoulder]
    rear = [(x + 0.153, y, z) for x, y, z in front]
    m.join("cobalt", front, rear)
    for i in range(1, len(front) - 1):
        m.face("cloth", front[0], front[i + 1], front[i])
        m.face("cobalt", rear[0], rear[i], rear[i + 1])
    m.box("white", 0.245, 2.304, 0, 0.209, 0.207, 0.318, 0.049, rear="cover")
    m.box("white", 0.221, 2.177, 0, 0.212, 0.089, 0.315, 0.014)
    m.box("tray", 0.286, 1.934, 0, 0.054, 0.255, 0.311, 0.044)
    m.box("silver", 0.313, 1.939, 0, 0.023, 0.206, 0.278, 0.034)
    m.box("dark", 0.336, 2.047, 0, 0.027, 0.042, 0.064)
    m.box("marine", 0.252, 1.716, 0, 0.065, 0.109, 0.343, 0.018)


def cabin(m):
    m.group = "INTERIOR_1"
    # Sills at the two ends close the vestibules above the glass partitions.
    for s in SIDES:
        m.box("hall", s * 10.30, 3.29, 0, 2.395, 0.071, 2.96)
    m.box("silver", 0, 3.357, 0, 18.28, 0.082, 0.68)
    m.box("steel", 0, 3.30, 0, 18.28, 0.054, 0.252)
    for s in SIDES:
        arch = [
            (0.30, 3.365),
            (0.46, 3.364),
            (0.65, 3.346),
            (0.84, 3.309),
            (1.03, 3.251),
            (1.18, 3.19),
            (1.31, 3.112),
            (1.4, 3.012),
            (1.46, 2.88),
        ]
        for (z, y), (w, h) in pairwise(arch):
            m.face(
                "white",
                (-9.14, y, s * z),
                (9.14, y, s * z),
                (9.14, h, s * w),
                (-9.14, h, s * w),
                reverse=s < 0,
            )
            for end in SIDES:
                m.face(
                    "hall",
                    (end * 9.14, y, s * z),
                    (end * 9.14, h, s * w),
                    (end * 9.14, 3.445, s * w),
                    (end * 9.14, 3.445, s * z),
                    reverse=s == end,
                )
        m.group = "SHELL_2_ALPHA"
        m.box("acrylic", 0, 2.921, s * 1.157, 17.92, 0.032, 0.586)
        m.group = "INTERIOR_1"
        m.box("rail", 0, 2.952, s * 0.862, 17.92, 0.102, 0.064)
        m.box("cyan", 0, 2.979, s * 0.858, 17.92, 0.038, 0.081)
        m.box("ink", 0, 2.903, s * 0.881, 17.92, 0.029, 0.069)
        m.box("teal", 0, 2.899, s * 1.393, 17.92, 0.055, 0.116)
        for n in range(10):
            x = (n - 4.5) * 2 * PITCH
            m.box("silver", x, 2.947, s * 1.145, 0.056, 0.039, 0.592)
            m.box("steel", x, 3.015, s * 1.333, 0.044, 0.128, 0.068)
            for (z, y), (w, h) in pairwise(arch):
                m.face(
                    "seam",
                    (x - 0.009, y - 0.006, s * z),
                    (x + 0.009, y - 0.006, s * z),
                    (x + 0.009, h - 0.006, s * w),
                    (x - 0.009, h - 0.006, s * w),
                    reverse=s < 0,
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
    washrooms(m)
    luggage_rack(m)
    m.group = "INTERIOR_2_FULLBRIGHT"
    for s in SIDES:
        for i in range(18):
            m.box("bulb", (i - 8.5) * PITCH, 3.311, s * 0.224, 0.971, 0.027, 0.15)
            m.box("ice", (i - 8.5) * PITCH, 2.877, s * 1.349, 0.925, 0.025, 0.10)
        m.box("bulb", s * 10.32, 3.253, 0, 0.624, 0.025, 0.346)


def washrooms(m):
    # Two doors and a recessed washbasin opposite the +X boarding door.
    for x in (9.555, 10.996):
        m.box("hall", x, 2.239, -0.983, 0.81, 2.074, 0.10)
        m.box("seam", x, 2.115, -0.918, 0.70, 1.81, 0.039)
        m.box("white", x, 2.115, -0.888, 0.625, 1.764, 0.028)
        m.box("teal", x, 2.713, -0.87, 0.189, 0.116, 0.014)
        m.box("steel", x - 0.23, 2.115, -0.844, 0.054, 0.19, 0.062)
        for i in range(5):
            m.box("edge", x, 1.40 + i * 0.039, -0.868, 0.398, 0.022, 0.018)
        for side in SIDES:
            m.box("shade", x + side * 0.38, 2.238, -1.202, 0.06, 2.076, 0.536)
    m.box("blue", 10.276, 1.972, -1.197, 0.634, 0.092, 0.494)
    m.box("dark", 10.276, 2.02, -1.172, 0.421, 0.025, 0.307)
    m.box("steel", 10.276, 2.071, -1.371, 0.075, 0.184, 0.082)
    m.box("silver", 10.276, 2.157, -1.298, 0.075, 0.055, 0.217)


def luggage_rack(m):
    # At the opposite end a low steel rack and a bin leave the aisle open.
    for level in (1.31, 1.779):
        for z in range(5):
            m.box("silver", -9.65, level, 0.968 + 0.094 * z, 0.841, 0.038, 0.047)
    for x in (-9.257, -10.04):
        for z in (0.974, 1.33):
            m.box("steel", x, 1.58, z, 0.028, 0.752, 0.031)
        m.box("steel", x, 1.956, 1.152, 0.032, 0.038, 0.389)
    m.box("shade", -10.36, 1.587, 1.235, 0.429, 0.77, 0.379)
    m.box("steel", -10.36, 1.981, 1.235, 0.441, 0.037, 0.388)
    m.box("slot", -10.36, 1.872, 1.041, 0.29, 0.085, 0.012)
