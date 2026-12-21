from korean_trains_immersive_railroading.geometry.mesh import SIDES


def pantograph(m):
    # Stowed single-arm collector, insulators and the adjacent cut-out.
    m.group = "SHELL_1"
    for x in (15.64, 16.45, 17.48, 19.94, 20.73):
        for s in SIDES:
            for i in range(5):
                m.cylinder(
                    "ceramic",
                    x,
                    3.628 + i * 0.051,
                    s * 0.558,
                    0.084 if i % 2 else 0.129,
                    0.051,
                    True,
                    12,
                )
            m.box("iron", x, 3.88, s * 0.558, 0.269, 0.065, 0.149)
    for s in SIDES:
        for a in range(3):
            m.box("seam", 16.601, 3.895, s * (0.28 + a * 0.105), 1.957, 0.041, 0.058)
        m.box("steel", 19.69, 3.895, s * 0.554, 2.34, 0.059, 0.108)
        for i in range(13):
            m.box(
                "iron",
                18.48 + 0.17 * i,
                3.796 + 0.015 * i,
                s * (0.30 + 0.019 * i),
                0.201,
                0.061,
                0.068,
            )
        m.cylinder("rubber", 18.454, 3.803, s * 0.322, 0.073, 0.132)
        m.box("iron", 20.68, 3.978, s * 0.526, 0.102, 0.148, 0.133)
        m.box("steel", 20.71, 4.012, s * 1.038, 0.519, 0.043, 0.318)
    m.box("steel", 19.193, 3.737, 0, 1.479, 0.058, 0.242)
    m.box("iron", 18.46, 3.796, 0, 0.162, 0.133, 0.688)
    for x in (20.52, 20.88):
        m.box("iron", x, 4.051, 0, 0.084, 0.054, 1.959)
        m.box("rubber", x, 4.089, 0, 0.081, 0.022, 1.729)
