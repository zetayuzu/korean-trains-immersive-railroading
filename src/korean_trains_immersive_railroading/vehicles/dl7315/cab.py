"""Crew space, instrument panel and interactive controls."""

import math

from korean_trains_immersive_railroading.geometry.mesh import SIDES
from korean_trains_immersive_railroading.parts.coach import rounded_rect

from .body import end, side
from .pipe import pipe


def cab_fittings(m):
    m.group = "CAB_INTERIOR_1"
    b = m.box
    # Conduit, gang switches and the entrance grab on the rear bulkhead.
    for s in SIDES:
        z = s * 1.321
        pipe(
            m,
            "pine",
            0.019,
            (-8.802, 2.753, z),
            (-8.802, 2.649, z),
            (-8.712, 2.583, z),
            (-8.515, 2.583, z),
            (-8.421, 2.678, z),
            (-8.421, 2.749, z),
        )
        pipe(
            m,
            "steel",
            0.022,
            (-7.035, 2.308, s * 0.918),
            (-7.132, 2.36, s * 0.918),
            (-7.132, 2.79, s * 0.918),
            (-7.035, 2.844, s * 0.918),
        )
        pipe(
            m,
            "pine",
            0.019,
            (-7.212, 3.08, s * 0.686),
            (-7.212, 3.655, s * 0.686),
            (-7.281, 3.786, s * 0.771),
            (-8.716, 3.786, s * 0.771),
            (-8.815, 3.662, s * 0.751),
        )
    b("iron", -7.226, 3.031, 0.41, 0.047, 0.526, 0.569)
    b("oil", -7.254, 3.036, 0.41, 0.021, 0.467, 0.518)
    for x in range(4):
        for y in range(3):
            z = 0.224 + 0.124 * x
            b("steel", -7.272, 2.884 + y * 0.127, z, 0.024, 0.086, 0.077)
            b("trim", -7.293, 2.891 + y * 0.127, z, 0.021, 0.046, 0.044)
    b("iron", -8.436, 1.781, -0.942, 0.262, 0.051, 0.451)
    for i in range(6):
        b("steel", -8.543 + i * 0.041, 1.811, -0.942, 0.016, 0.013, 0.413)
    # Rear electric cabinet, conduit and ceiling luminaires.
    b("sage", -7.093, 2.853, 0, 0.167, 2.16, 1.73)
    for s in SIDES:
        b("mint", -7.19, 2.81, s * 0.411, 0.045, 1.93, 0.788)
        for i in range(7):
            b("pine", -7.217, 2.07 + i * 0.053, s * 0.411, 0.017, 0.026, 0.53)
        b("steel", -7.237, 2.8, s * 0.107, 0.056, 0.21, 0.042)
        b("sage", -7.918, 3.748, s * 1.272, 1.776, 0.106, 0.167)
        b("pine", -7.967, 3.939, s * 0.522, 1.29, 0.061, 0.242)
        b("white", -7.967, 3.901, s * 0.522, 1.17, 0.036, 0.15)
        b("trim", -7.936, 2.783, s * 1.384, 1.694, 0.056, 0.128)
        b("sage", -8.756, 2.203, s * 1.17, 0.086, 0.766, 0.42)
        b("pine", -8.708, 2.419, s * 1.17, 0.027, 0.032, 0.343)
        b("slate", -8.689, 2.348, s * 1.164, 0.026, 0.031, 0.154)
        b("oil", -8.709, 3.664, s * 1.147, 0.134, 0.07, 0.454)
        b("sage", -7.39, 2.148, s * 1.25, 0.45, 0.13, 0.055)
    b("pine", -8.816, 2.262, 0.244, 0.119, 0.94, 1.29)
    b("trim", -8.711, 2.741, 0.244, 0.291, 0.054, 1.43)
    b("sage", -8.72, 2.877, 0.52, 0.17, 0.213, 0.625)
    for i in range(6):
        b("oil", -8.631, 2.89, 0.307 + i * 0.081, 0.064, 0.104, 0.051)


def control_stand(m):
    b = m.box
    # Sloped lip, protective rim and a row of recessed indicator lamps.
    pipe(
        m,
        "rubber",
        0.018,
        (-8.816, 3.166, -0.718),
        (-8.101, 3.166, -0.718),
        (-8.055, 3.128, -0.718),
        (-8.055, 2.889, -0.718),
    )
    b("oil", -8.466, 3.155, -0.637, 0.828, 0.073, 0.181, 0.012)
    for z in (-0.549, -0.415, -0.281):
        b("steel", -8.69, 3.191, z, 0.219, 0.044, 0.107)
        for j in range(3):
            m.cylinder("black", -8.757 + j * 0.063, 3.222, z, 0.021, 0.029, True, 8)
    for i in range(4):
        for j in range(2):
            b(
                ("green", "amber", "amber", "red")[i],
                -8.024,
                3.072 - 0.071 * j,
                -0.538 + 0.069 * i,
                0.052,
                0.043,
                0.046,
            )
    pipe(
        m,
        "hose",
        0.014,
        (-8.195, 2.154, -0.65),
        (-8.163, 2.025, -0.69),
        (-8.076, 1.982, -0.685),
        (-7.955, 2.006, -0.674),
        (-7.923, 2.219, -0.568),
    )
    # Narrow pedestal leaves the forward window clear.
    b("pine", -8.422, 2.311, -0.32, 0.873, 1.113, 0.541)
    b("graphite", -8.408, 2.457, -0.602, 0.836, 0.772, 0.118)
    b("oil", -8.456, 2.993, -0.398, 0.799, 0.347, 0.661)
    b("steel", -8.467, 3.162, -0.398, 0.817, 0.023, 0.668)
    b("slate", -8.242, 2.981, -0.742, 0.333, 0.295, 0.048)
    for i, x in enumerate((-8.35, -8.171)):
        m.cylinder("soot", x, 3.005, -0.78, 0.086, 0.05, steps=16)
        m.cylinder("nickel", x, 3.005, -0.811, 0.07, 0.022, steps=16)
        m.cylinder("white", x, 3.005, -0.825, 0.063, 0.009, steps=16)
        for j in range(9):
            a = math.radians(30 + j * 15)
            b(
                "black",
                x + 0.051 * math.cos(a),
                3.005 + 0.051 * math.sin(a),
                -0.832,
                0.006,
                0.01,
                0.006,
            )
        b("red", x, 3.02, -0.836, 0.007, 0.051, 0.007, 0.028 * (-1) ** i)
        m.cylinder("oil", x, 3.005, -0.839, 0.009, 0.011, steps=8)
    # Speedometer surround and recessed indicator panel.
    b("iron", -8.814, 3.337, -0.858, 0.154, 0.084, 0.13)
    for x, radius, depth, c in (
        (-8.718, 0.126, 0.114, "rubber"),
        (-8.659, 0.119, 0.022, "iron"),
        (-8.645, 0.106, 0.012, "black"),
    ):
        m.cylinder(c, x, 3.337, -0.858, radius, depth, steps=24, longitudinal=True)
    b("oil", -8.687, 3.266, -0.583, 0.123, 0.18, 0.343)
    for y in (3.205, 3.33):
        b("iron", -8.618, y, -0.576, 0.023, 0.019, 0.262)
    b("graphite", -8.756, 3.207, -0.756, 0.123, 0.205, 0.147)
    b("black", -8.44, 3.272, -0.508, 0.382, 0.198, 0.325)
    b("graphite", -8.446, 3.265, -0.338, 0.35, 0.163, 0.035)
    b("steel", -8.24, 3.278, -0.514, 0.032, 0.176, 0.295)
    end(m, "monitor", -8.22, 3.294, -0.514, 0.26, 0.112, 1)
    for i in range(4):
        b("iron", -8.21, 3.214, -0.601 + i * 0.054, 0.03, 0.026, 0.044)
    # Shelf and mounting slots on the brake side.
    b("slate", -8.038, 3.009, -0.392, 0.04, 0.292, 0.588)
    for i in range(3):
        b("oil", -8.013, 2.952 - i * 0.034, -0.31, 0.022, 0.018, 0.29)
    for z in (-0.656, -0.132):
        for y in (2.901, 3.114):
            b("nickel", -8.011, y, z, 0.017, 0.027, 0.027)
    b("dull", -8.431, 3.275, -0.681, 0.309, 0.173, 0.028)
    side(m, "volts", -8.431, 3.319, -0.699, 0.238, 0.061, -1)
    for i, c in enumerate(("green", "red", "amber", "green")):
        m.cylinder("rubber", -8.532 + 0.066 * i, 3.233, -0.714, 0.031, 0.048, steps=8)
        m.cylinder(c, -8.532 + 0.066 * i, 3.233, -0.742, 0.019, 0.017, steps=8)
    b("oil", -8.7, 2.042, -0.671, 0.26, 0.35, 0.177)
    for i in range(6):
        b("steel", -8.704, 2.165 - 0.045 * i, -0.764, 0.197, 0.018, 0.014)
    # Enamel equipment plates and recessed rows on the black control stand.
    b("black", -8.395, 2.491, -0.671, 0.81, 0.694, 0.04)
    for x in (-8.76, -8.445, -8.071):
        for y in (2.189, 2.794):
            m.cylinder("steel", x, y, -0.704, 0.014, 0.027, steps=6)
    for x, y, label in ((-8.273, 2.747, "caution"), (-8.274, 2.568, "power")):
        b("steel", x, y, -0.702, 0.284, 0.122, 0.019)
        side(m, label, x, y, -0.713, 0.268, 0.11, -1)
    for y in (2.223, 2.439):
        b("steel", -8.231, y, -0.704, 0.331, 0.017, 0.035)
    for i in range(4):
        for j in range(2):
            x = -8.357 + 0.075 * i
            y = 2.276 + 0.111 * j
            m.cylinder("iron", x, y, -0.71, 0.028, 0.042, steps=8)
            b("white", x, y, -0.746, 0.017, 0.019, 0.042, 0.007 * (-1) ** i)
    brake_rack(m)


def brake_rack(m):
    # Cast automatic valve above the smaller independent brake.
    b = m.box
    b("pine", -7.956, 2.435, -0.449, 0.197, 0.086, 0.429)
    b("graphite", -7.954, 1.852, -0.449, 0.208, 0.132, 0.409)
    b("sage", -8.035, 2.611, -0.44, 0.157, 0.412, 0.486)
    b("mint", -7.946, 2.646, -0.431, 0.039, 0.481, 0.47)
    for z in (-0.627, -0.227):
        for y in (2.449, 2.838):
            m.cylinder("iron", -7.917, y, z, 0.016, 0.024, steps=6, longitudinal=True)
    for z in (-0.562, -0.441, -0.32):
        m.cylinder("iron", -7.924, 2.12, z, 0.026, 0.61, True, 8)
        for y in (1.86, 2.261, 2.409):
            m.cylinder("brass", -7.924, y, z, 0.04, 0.061, True, 8)
    for x, y, z, size in ((-7.991, 2.818, -0.548, 1), (-8.046, 2.574, -0.598, 0.81)):
        valve = m.translated((x + 0.096, y - 0.117, z))
        for h, r, w, c in (
            (0, 0.127, 0.158, "sage"),
            (-0.058, 0.144, 0.028, "pine"),
            (0.041, 0.146, 0.029, "mint"),
            (0.079, 0.099, 0.059, "sage"),
        ):
            valve.cylinder(c, 0, h * size, 0, r * size, w * size, True, 10)
        for i in range(6):
            a = i * math.pi / 3
            valve.cylinder(
                "iron",
                0.122 * size * math.cos(a),
                0.063 * size,
                0.122 * size * math.sin(a),
                0.012,
                0.022,
                True,
                6,
            )
        for u, r, w, c in (
            (0.115, 0.062, 0.086, "mint"),
            (0.167, 0.038, 0.042, "pine"),
            (0.191, 0.026, 0.019, "black"),
        ):
            valve.cylinder(
                c, u * size, -0.014, 0, r * size, w * size, steps=8, longitudinal=True
            )
        m.cylinder("steel", x, y - 0.023, z, 0.094, 0.031, True, 12)
        m.cylinder("nickel", x, y + 0.029, z, 0.057, 0.061, True, 8)


DESK_ORIGIN = (0, 0, 0.145)


def widget(cfg, name, pivot, axis, angle):
    pivot = tuple(v + offset for v, offset in zip(pivot, DESK_ORIGIN))
    if name == "INDEPENDENT_BRAKE_1":
        name = "(INDEPENDENT|IND)_BRAKE_1"
    cfg[name] = {
        "ROT": {
            "POINT": dict(zip("XYZ", pivot)),
            "AXIS": dict(zip("XYZ", axis)),
            "DEGREES": angle,
        }
    }


def chair(m):
    m.cylinder("iron", 0, 1.94, 0, 0.082, 0.436, True)
    m.cylinder("pine", 0, 1.772, 0, 0.181, 0.042, True)
    m.box("iron", 0, 2.144, 0, 0.367, 0.072, 0.434)
    for s in SIDES:
        pipe(
            m,
            "steel",
            0.023,
            (0.055, 2.135, s * 0.18),
            (0.21, 2.136, s * 0.18),
            (0.258, 2.21, s * 0.18),
            (0.29, 2.572, s * 0.18),
        )
    for seat in (True, False):
        last = None
        for depth, inset in (
            (-0.056, 0.044),
            (-0.041, 0.01),
            (0.02, 0),
            (0.056, 0.042),
            (0.071, 0.086),
        ):
            ring = []
            for a, b in rounded_rect(
                0, 0, 0.492 - inset, (0.472 if seat else 0.618) - inset, 0.082, 3
            ):
                ring.append(
                    (b, 2.212 + depth, a)
                    if seat
                    else (0.228 + 0.147 * b - depth, 2.526 + b, a)
                )
            if last:
                m.join("seat" if depth > 0.01 else "dark", last, ring)
            if depth in (-0.056, 0.071):
                for j in range(1, len(ring) - 1):
                    m.face("seat", ring[0], ring[j], ring[j + 1], reverse=depth < 0)
            last = ring


def cab(m):
    cfg = {}
    m.group = "CAB_INTERIOR_1"
    for s in SIDES:
        chair(m.translated((-7.615, 0, s * 1.074)))
    # Keep the whole console, its hit targets and rotation centres aligned.
    m = m.translated(DESK_ORIGIN)
    control_stand(m)
    # Speed dial and moving needle face the engineer along +X.
    x, y, z = -8.636, 3.337, -0.858

    def ring(a, r):
        return x, y + r * math.cos(a), z - r * math.sin(a)

    for i in range(48):
        arc = [math.tau * k / 48 for k in (i, i + 1)]
        m.face(
            "dial",
            (x, y, z),
            *(ring(a, 0.093) for a in arc),
            pixels=[(879, 96)]
            + [(879 + 58 * math.sin(a), 96 - 58 * math.cos(a)) for a in arc],
        )
    m.group = "GAUGE_SPEED_1"

    def pointer(a, r):
        return x + 0.005, *ring(math.radians(a), r)[1:]

    m.face("red", pointer(-220, 0.006), pointer(-40, 0.006), pointer(-130, 0.083))
    m.box("black", x + 0.007, y, z, 0.008, 0.012, 0.012)
    widget(cfg, m.group, (x, y, z), (-1, 0, 0), 260)
    # Horizontal levers on the control stand to the left of the engineer.
    for tag, title, x, y, z, angle, reach, col in [
        ("THROTTLE_1", "가감간", -8.61, 2.54, -0.791, -52, 0.258, "black"),
        ("REVERSER_1", "역전기", -8.61, 2.31, -0.771, -47, 0.236, "gold"),
        ("TRAIN_BRAKE_1", "자동제동", -7.991, 2.818, -0.548, 76, 0.291, "red"),
        ("INDEPENDENT_BRAKE_1", "단독제동", -8.046, 2.574, -0.598, 59, 0.25, "black"),
    ]:
        m.group = "CAB_INTERIOR_1"
        if tag in ("THROTTLE_1", "REVERSER_1"):
            m.box("dark", x, y, z + 0.086, 0.292, 0.208, 0.191)
            m.box("black", x, y, z - 0.013, 0.268, 0.064, 0.021)
            for i in range(9 if tag == "THROTTLE_1" else 3):
                dx = (i - 4) * 0.029 if tag == "THROTTLE_1" else (i - 1) * 0.116
                m.box("nickel", x + dx, y - 0.054, z - 0.016, 0.009, 0.031, 0.018)
        m.cylinder("black", x, y - 0.068, z, 0.102, 0.081, True)
        # Clear the lever throw.
        u = x + {"역전기": 0.22, "단독제동": 0.197, "자동제동": 0.042}.get(title, 0)
        v = y + 0.101
        w = z - (0.183 if tag == "TRAIN_BRAKE_1" else 0.098)
        if tag == "INDEPENDENT_BRAKE_1":
            w = -0.773
            v = 2.642
        m.box("iron", u, v, w + 0.08, 0.203, 0.066, 0.159)
        m.box("graphite", u, v - 0.067, w + 0.113, 0.059, 0.102, 0.092)
        m.face(
            title,
            (u - 0.096, v - 0.027, w),
            (u + 0.096, v - 0.027, w),
            (u + 0.096, v + 0.027, w),
            (u - 0.096, v + 0.027, w),
            flip=True,
        )
        m.group = tag
        m.cylinder("iron", x, y, z, 0.057, 0.066, True, 10)
        m.cylinder("steel", x, y + 0.038, z, 0.031, 0.025, True, 8)
        pipe(
            m,
            "steel",
            0.024,
            (x, y, z),
            (x, y, z - reach * 0.65),
            (x, y + 0.012, z - reach),
        )
        m.cylinder("iron", x, y - 0.014, z - reach, 0.05, 0.04, True, 12)
        m.cylinder(col, x, y + 0.03, z - reach, 0.045, 0.115, True, 12)
        m.cylinder("slate", x, y - 0.026, z - reach, 0.046, 0.017, True, 12)
        m.cylinder(col, x, y + 0.085, z - reach, 0.038, 0.014, True, 12)
        widget(cfg, tag, (x, y, z), (0, 1, 0), angle)
    for i, (tag, title, color) in enumerate(
        [
            ("ENGINE_START_1_TOGGLE", "기관시동", "green"),
            ("HORN_CONTROL_1_PRESS", "기적", "gold"),
            ("BELL_CONTROL_1_TOGGLE", "종", "red"),
        ]
    ):
        x = -8.80 + 0.14 * i
        m.group = "CAB_INTERIOR_1"
        m.box("dark", x, 2.97, -0.799, 0.14, 0.166, 0.216)
        m.box("steel", x, 3.007, -0.914, 0.088, 0.081, 0.021)
        m.face(
            title,
            (x - 0.065, 2.90, -0.912),
            (x + 0.065, 2.90, -0.912),
            (x + 0.065, 2.95, -0.912),
            (x - 0.065, 2.95, -0.912),
            flip=True,
        )
        m.group = tag + "_TL_0.022_Z"
        m.cylinder(color, x, 3.007, -0.941, 0.031, 0.053)
    return cfg
