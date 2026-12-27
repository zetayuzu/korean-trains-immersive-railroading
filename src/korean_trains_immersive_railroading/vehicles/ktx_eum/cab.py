"""Eum console. The twin speed needles and lever pivots follow IR's shared desk."""

from korean_trains_immersive_railroading.geometry.mesh import SIDES


def wing(m, s, tile, a, b, y, h, offset):
    def point(z, dy):
        return (4.223 + (z - 0.58) * 0.54 + offset, y + dy, s * z)

    m.face(
        tile,
        point(a, -h),
        point(b, -h),
        point(b, h),
        point(a, h),
        reverse=s > 0,
        flip=s > 0,
    )


def displays(m, panel, rotate):
    m.box("ink", 4.102, 2.809, 0, 0.22, 0.049, 1.176)
    for s in SIDES:
        # Wings turn back towards the driver. Set buttons into the fascia
        # below each LCD, clear of the swept arc of the two outer levers.
        wing(m, s, "ink", 0.58, 1.087, 2.64, 0.19, 0)
        wing(m, s, "monitor", 0.647, 1.015, 2.671, 0.112, 0.007)
        for i, paint in enumerate(("red", "chrome", "chrome", "yellow", "green")):
            z = 0.743 + i * 0.063
            m.box("rubber", 4.23 + (z - 0.58) * 0.54, 2.502, s * z, 0.06, 0.066, 0.052)
            m.box(paint, 4.263 + (z - 0.58) * 0.54, 2.502, s * z, 0.022, 0.042, 0.038)
        m.box("ink", 4.133, 2.633, s * 0.38, 0.173, 0.348, 0.39)
        z = s * 0.32
        panel("speed", 4.227, 2.659, z, 0.232, 0.232)
        m.group = "GAUGE_SPEED_" + str(1 if s < 0 else 2)
        m.face(
            "red",
            (4.233, 2.665, z - 0.007),
            (4.233, 2.651, z + 0.007),
            (4.233, 2.595, z + 0.078),
        )
        rotate(m.group, 4.233, 2.659, z, (-1, 0, 0), 260)
        m.group = "CAB_INTERIOR_1"
        for i in range(5):
            m.box(
                "aqua" if i < 4 else "gold",
                4.229,
                2.591 + i * 0.036,
                s * 0.503,
                0.02,
                0.013,
                0.078,
            )
        for j in range(7):
            m.box("steel", 4.228, 2.495, s * (0.244 + j * 0.046), 0.017, 0.029, 0.031)
    m.box("rubber", 4.147, 2.64, 0, 0.157, 0.36, 0.347)
    panel("pc", 4.231, 2.732, 0, 0.276, 0.059)
    panel("monitor", 4.231, 2.583, 0, 0.287, 0.164)
