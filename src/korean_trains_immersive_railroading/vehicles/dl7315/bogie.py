"""Three-axle running gear. The castings yaw with the bogie, never the wheels."""

import math

from korean_trains_immersive_railroading.geometry.mesh import SIDES

from .pipe import pipe


def wheelset(m):
    m.cylinder("iron", 0, 0, 0, 0.107, 2.04)
    for s in SIDES:
        # Keep the tread at the nominal 1,016 mm. Recess the wheel plate inside it.
        prev = None
        for r, z, color in (
            (0.097, 0.681, None),
            (0.410, 0.681, "iron"),
            (0.476, 0.66, "cast"),
            (0.508, 0.689, "rim"),
            (0.508, 0.815, "steel"),
            (0.482, 0.832, "rim"),
            (0.446, 0.832, "iron"),
            (0.410, 0.797, "dark"),
            (0.21, 0.797, "cast"),
            (0.168, 0.878, "iron"),
            (0.106, 0.878, "steel"),
        ):
            ring = [
                (
                    r * math.cos(i * math.tau / 32),
                    r * math.sin(i * math.tau / 32),
                    s * z,
                )
                for i in range(32)
            ]
            if prev is not None:
                m.join(color, prev, ring, reverse=s < 0)
            prev = ring


def side_frame(m, s, spacing):
    # Vary the depth of the web between the axle guides. The top flange
    # continues across the saddles while the lower edge dips into each bay.
    stations = [
        (0, 0.81),
        (0.29, 0.81),
        (0.56, 0.584),
        (0.65, 0.56),
        (spacing - 0.65, 0.56),
        (spacing - 0.56, 0.584),
        (spacing - 0.29, 0.81),
        (spacing + 0.29, 0.81),
        (spacing + 0.53, 0.94),
    ]
    last = None
    for x, y in [(-x, y) for x, y in stations[:0:-1]] + stations:
        ring = [
            (x, h, s * z)
            for h, z in [
                (y, 0.954),
                (1.018, 0.954),
                (1.018, 1.21),
                (y + 0.044, 1.21),
                (y, 1.16),
            ]
        ]
        if last:
            m.join("cast", last, ring, reverse=s < 0)
        last = ring
    m.box("brake", 0, 1.028, s * 1.103, 4.86, 0.056, 0.307)
    for direction in SIDES:
        bay = m.translated((direction * spacing / 2, 0, 0))
        # Recessed openings in the casting and a spring seat above each bay.
        for dx in (-0.178, 0.178):
            bay.box("grease", dx, 0.787, s * 1.215, 0.157, 0.185, 0.018, 0.037)
            bay.box("wear", dx, 0.884, s * 1.23, 0.175, 0.027, 0.047)
        bay.box("iron", 0, 1.085, s * 1.009, 0.72, 0.07, 0.32)
        for x in (-0.18, 0.18):
            bay.cylinder("oil", x, 1.209, s * 0.982, 0.13, 0.223, True, 10)
            for y in (1.144, 1.21, 1.276):
                bay.cylinder("brake", x, y, s * 0.982, 0.144, 0.035, True, 10)
        bay.box("cast", 0, 1.327, s * 1.01, 0.75, 0.075, 0.347)


def axle_box(m, s):
    m.box("grease", 0, 0.119, s * 1.066, 0.554, 0.431, 0.298)
    for r, w, z, c in (
        (0.224, 0.282, 1.147, "brake"),
        (0.198, 0.065, 1.31, "cast"),
        (0.152, 0.042, 1.356, "brake"),
        (0.103, 0.045, 1.395, "iron"),
    ):
        m.cylinder(c, 0, 0, s * z, r, w, steps=16)
    for k in range(6):
        a = k * math.pi / 3
        m.cylinder(
            "wear",
            0.169 * math.cos(a),
            0.169 * math.sin(a),
            s * 1.357,
            0.024,
            0.045,
            steps=6,
        )
    for t in SIDES:
        m.box("brake", t * 0.257, 0.062, s * 1.213, 0.066, 0.487, 0.152)
        m.box("wear", t * 0.248, -0.127, s * 1.303, 0.074, 0.056, 0.057)
        m.box("rubber", t * 0.554, 0, s * 0.773, 0.069, 0.274, 0.133)
        m.box("cast", t * 0.559, 0.146, s * 0.951, 0.094, 0.143, 0.34)
        m.box("brake", t * 0.505, 0.044, s * 1.108, 0.078, 0.501, 0.086, t * 0.091)
        m.cylinder("wear", t * 0.461, -0.174, s * 1.167, 0.045, 0.072, steps=8)
    m.box("steel", 0, -0.202, s * 1.222, 0.531, 0.062, 0.19)
    m.box("brake", 0, -0.177, s * 1.12, 1.049, 0.055, 0.092)
    m.box("steel", 0, 0.279, s * 1.25, 0.42, 0.058, 0.1)


def cylinder(m, s, d):
    # Barrel, collar, polished rod, clevis and the curved supply line.
    m.box("cast", 0, 0.95, s * 1.213, 0.312, 0.252, 0.193)
    for x, r, l, paint in (
        (-0.051, 0.135, 0.405, "brake"),
        (-0.25, 0.14, 0.038, "cast"),
        (0.128, 0.153, 0.048, "wear"),
        (0.19, 0.103, 0.083, "cast"),
        (0.26, 0.071, 0.077, "iron"),
        (0.401, 0.027, 0.24, "steel"),
    ):
        m.cylinder(paint, d * x, 1.077, s * 1.321, r, l, steps=12, longitudinal=True)
    m.box("wear", d * 0.536, 1.077, s * 1.321, 0.102, 0.085, 0.087)
    m.box("brake", d * 0.554, 0.861, s * 1.317, 0.069, 0.433, 0.071, -d * 0.072)
    pipe(
        m,
        "hose",
        0.022,
        (-d * 0.238, 1.12, s * 1.294),
        (-d * 0.326, 1.134, s * 1.278),
        (-d * 0.371, 1.174, s * 1.235),
        (-d * 0.399, 1.254, s * 1.104),
        (-d * 0.433, 1.254, s * 0.801),
    )


def bogie(m, name, x, spacing):
    truck = m.translated((x, 0, 0))
    truck.group = "BOGEY_" + name
    truck.box("grease", 0, 1.17, 0, 4.34, 0.21, 1.65)
    truck.cylinder("brake", 0, 1.279, 0, 0.534, 0.19, True)
    for s in SIDES:
        side_frame(truck, s, spacing)
        for i in (-1, 0, 1):
            axle = truck.translated((i * spacing, 0, 0))
            axle_box(axle.translated((0, 0.508, 0)), s)
            cylinder(axle, s, 1 if i < 0 else -1)
        for t in SIDES:
            # Both inclined dampers on the photographed side lean the same way.
            mid = t * spacing / 2
            z = s * 1.39
            lower = mid + 0.34
            upper = mid - 0.098
            pipe(truck, "steel", 0.044, (lower, 0.83, z), (upper, 1.29, z))
            pipe(truck, "brake", 0.078, (lower - 0.108, 0.944, z), (upper, 1.29, z))
            pipe(truck, "cast", 0.059, (mid - 0.29, 0.612, z), (lower, 0.83, z))
            for a, y in ((lower, 0.83), (upper, 1.29), (mid - 0.29, 0.612)):
                truck.cylinder("cast", a, y, s * 1.303, 0.089, 0.308, steps=10)
                truck.cylinder("wear", a, y, s * 1.47, 0.046, 0.044, steps=8)
            # Cables are anchored to the axle cover and loop below the side frame.
            pipe(
                truck,
                "rubber",
                0.022,
                (mid - 0.075 * s, 1.27, s * 1.201),
                (mid - 0.088 * s, 0.89, s * 1.292),
                (mid, 0.514, z),
                (mid + 0.202 * s, 0.296, z),
                (mid + 0.4 * s, 0.279, z),
                (mid + 0.566 * s, 0.328, z),
                (mid + 0.927 * s, 0.51, z),
            )
            pipe(
                truck,
                "wear",
                0.029,
                (t * 2.347, 1.013, s * 1.11),
                (t * 2.43, 0.848, s * 0.942),
                (t * 2.45, 0.387, s * 0.78),
                (t * 2.407, 0.21, s * 0.764),
                (t * 2.27, 0.104, s * 0.764),
            )
            truck.box("iron", t * 2.391, 0.983, s * 1.066, 0.162, 0.252, 0.366)
            truck.box("steel", t * 2.275, 0.107, s * 0.764, 0.106, 0.072, 0.086)
