from korean_trains_immersive_railroading.geometry.mesh import SIDES
from korean_trains_immersive_railroading.geometry.voxel import Grid
from korean_trains_immersive_railroading.parts.high_speed import truck
from korean_trains_immersive_railroading.parts.pantograph import pantograph


def skirt(m, x, cab):
    # Keep the body-fixed lip outside the pivoting frame. The front fairing
    # has a longer lead-in than the one at the rear of the same car.
    g = Grid(32)
    for i in range(-69, 69):
        t = (i + 0.5) / 32
        lead = cab and t < 0
        depth = max(0, abs(t) - (1.19 if lead else 1.54))
        end = round(32 * (0.898 - min(0.51, depth * (0.57 if lead else 0.96))))
        g.pair("sill", i, i + 1, end, 30, 49, 50)
        g.pair("alloy", i, i + 1, 30, 35, 49, 50)
        g.pair("seam", i, i + 1, 35, 36, 49, 50)
        if i % 12 == 2:
            g.pair("steel", i, i + 1, 31, 34, 49, 50)
    g.export(m, "SHELL_1", (x, 0, 0), stretch=(1, 1, 1.008))
    for s in SIDES:
        if cab:
            for y in (0.76, 0.54):
                m.box("steel", x + 2.303, y, 1.582 * s, 0.345, 0.208, 0.019)
                m.box("ink", x + 2.303, y, 1.594 * s, 0.285, 0.151, 0.018)
                m.box("chrome", x + 2.303, y - 0.081, 1.609 * s, 0.305, 0.028, 0.03)
        for d in SIDES:
            m.box("steel", x + 1.16 * d, 0.83, 1.39 * s, 0.125, 0.23, 0.127)
            m.box("dark", x + 1.16 * d, 0.72, 1.395 * s, 0.105, 0.066, 0.172)


def running_gear(m, c):
    for x, side in zip(c.pivots, ("FRONT", "REAR")):
        truck(m, x, side, not c.cab, independent=True)
    m.group = "FRAME_1"
    a = 2.4 if c.cab else 0.42
    b = c.length - 0.42
    m.box("iron", (a + b) / 2, 1.054, 0, b - a, 0.195, 2.58)
    for i in range(2):
        m.group = ("ENGINE_BLOCK", "FUEL_TANK")[i] if c.cab else "FRAME_1"
        m.box(
            "dark", c.length / 2 + (-1 if i == 0 else 1) * 1.9, 0.68, 0, 3.6, 0.55, 2.5
        )
    equipment(m, c)


def equipment(m, c):

    m.group = "SHELL_1"
    u, v = c.pivots
    for a, b in (
        (0.45 if not c.cab else 3.595, u - 2.12),
        (u + 2.12, v - 2.12),
        (v + 2.12, c.length - 0.45),
    ):
        for s in SIDES:
            m.box("alloy", (a + b) / 2, 0.844, s * 1.505, b - a, 0.576, 0.14)
            m.box("sill", (a + b) / 2, 0.483, s * 1.443, b - a, 0.167, 0.146)
            m.box("seam", (a + b) / 2, 0.37, s * 1.397, b - a, 0.066, 0.167)
            for i in range(1, int((b - a) / 1.62) + 1):
                at = a + 1.62 * i
                m.box("sill", at, 0.849, s * 1.578, 0.021, 0.532, 0.017)
                m.box("seam", at - 0.1, 1.017, s * 1.584, 0.038, 0.083, 0.024)
            m.box("seam", (a + b) / 2, 1.118, s * 1.578, b - a, 0.027, 0.025)
    for s in SIDES:
        for x in (u, v):
            m.box("dark", x, 0.983, s * 1.341, 4.163, 0.15, 0.087)
        for x in [u + 3, v - 3] if c.pan else [v - 3]:
            for i in range(8):
                m.box("seam", x + i * 0.073, 0.819, s * 1.582, 0.044, 0.377, 0.023)
        # Louver on the sloped shoulder near the passenger vestibule.
        at = c.doors[0] + (-1 if c.cab else 1) * 1.64
        m.box("ink", at, 3.708, s * 1.444, 0.958, 0.205, 0.121)
        for i in range(6):
            m.box("steel", at + 0.105, 3.63 + 0.028 * i, s * 1.508, 0.639, 0.014, 0.025)
        m.box("frame", at - 0.323, 3.707, s * 1.508, 0.153, 0.153, 0.023)
    skirt(m, u, c.cab)
    skirt(m, v, False)
    for x in (9.1, 21.8) if c.cab else (9.5, 20.9) if c.pan else (3.74, 20.9):
        m.box("sill", x, 3.95, 0, 3.2, 0.152, 1.782)
        m.box("steel", x, 4.039, 0, 2.52, 0.041, 1.477)
        for i in range(19):
            m.box("chrome", x - 1.183 + i * 0.13, 4.075, 0, 0.057, 0.063, 1.479)
    if c.pan:
        pantograph(m.translated((-13.82, 0.348, 0)))
    if c.cab:
        m.box("steel", 6.77, 3.973, 0, 1.66, 0.083, 0.366)
        for x in (6.31, 7.12):
            m.box("skirt", x, 4.088, 0, 0.159, 0.192, 0.088, 0.081)
