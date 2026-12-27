"""KTX-I wraparound driving desk. Keep both IR speed pointers on the flat fascia."""

from korean_trains_immersive_railroading.geometry.mesh import SIDES
from korean_trains_immersive_railroading.parts.cab import speedometer


def console(m, panel, rotate):
    m.box("rubber", 4.143, 2.625, 0, 0.184, 0.355, 1.128)
    m.box("mask", 4.101, 2.816, 0, 0.269, 0.04, 1.131)
    m.box("screen", 4.242, 2.678, 0, 0.022, 0.182, 0.414)
    for j in range(2):
        for i in range(10):
            m.box(
                "slate", 4.259, 2.641 + 0.081 * j, (i - 4.5) * 0.039, 0.012, 0.064, 0.03
            )
    panel("pc", 4.257, 2.535, 0, 0.277, 0.062)
    m.box("mask", 4.391, 2.468, 0, 0.303, 0.036, 0.911)
    for i in range(6):
        m.box(
            "yellow" if i == 5 else "green",
            4.272,
            2.589,
            (i - 2.5) * 0.033,
            0.012,
            0.018,
            0.019,
        )
    for s in SIDES:
        z = s * 0.382
        for x, r, c in [(4.236, 0.15, "steel"), (4.249, 0.141, "screen")]:
            m.cylinder(c, x, 2.629, z, r, 0.019, steps=24, longitudinal=True)
        speedometer(m, panel, rotate, z)

        wing_panel(m, s)


def wing_panel(m, s):
    # Both angled wings share an extrusion. The dials and keypad face the driver.
    def wing(paint, depth, y, u, h, w):
        def point(d, v):
            return (4.232 + 0.58 * v + d, y, s * (0.552 + v))

        a, b = point(depth, u - w / 2), point(depth, u + w / 2)
        m.face(
            paint,
            (a[0], y - h / 2, a[2]),
            (b[0], y - h / 2, b[2]),
            (b[0], y + h / 2, b[2]),
            (a[0], y + h / 2, a[2]),
            reverse=s > 0,
        )

    m.box("slate", 4.153, 2.62, s * 0.818, 0.166, 0.321, 0.53)
    wing("slate", 0, 2.635, 0.285, 0.367, 0.57)
    for y in (2.8185, 2.4515):
        m.face(
            "mask",
            (4.232, y, s * 0.552),
            (4.563, y, s * 1.122),
            (4.232, y, s * 1.122),
            reverse=(s > 0) == (y > 2.5),
        )
    m.box("slate", 4.395, 2.633, s * 1.121, 0.338, 0.37, 0.016)
    wing("rubber", 0.011, 2.784, 0.284, 0.063, 0.565)
    wing("screen", 0.01, 2.627, 0.188, 0.245, 0.321)
    for j in range(3):
        for i in range(4):
            wing(
                "yellow" if j == 2 and i == 3 else "chrome",
                0.024,
                2.524 + j * 0.038,
                0.401 + i * 0.04,
                0.024,
                0.026,
            )
    if s < 0:
        for i in range(3):
            for j in range(4):
                wing(
                    "chrome" if j < 3 else "yellow",
                    0.02,
                    2.55 + i * 0.054,
                    0.075 + j * 0.07,
                    0.034,
                    0.048,
                )
    else:
        for a in (0.083, 0.241, 0.408):
            for r, c in ((0.052, "chrome"), (0.044, "ink")):
                m.cylinder(
                    c,
                    4.262 + 0.58 * a + (c == "ink") * 0.01,
                    2.695,
                    s * (0.552 + a),
                    r,
                    0.042,
                    steps=12,
                    longitudinal=True,
                )
            m.box(
                "white",
                4.302 + 0.58 * a,
                2.707,
                s * (0.552 + a),
                0.011,
                0.032,
                0.009,
                0.016,
            )
        for j in range(6):
            wing(
                ("ice", "green", "yellow")[j % 3],
                0.028,
                2.566,
                0.07 + j * 0.046,
                0.034,
                0.032,
            )
    m.box("pearl", 4.296, 2.443, s * 1.078, 0.544, 0.132, 0.176)
    m.cylinder("yellow", 4.502, 2.523, s * 0.957, 0.046, 0.061, True)
    m.cylinder("red" if s < 0 else "iron", 4.502, 2.566, s * 0.957, 0.05, 0.04, True)
