"""2+2 seats, overhead shelves, open aisle and asymmetric service areas."""

from korean_trains_immersive_railroading.geometry.mesh import SIDES
from korean_trains_immersive_railroading.parts.itx import partition
from korean_trains_immersive_railroading.parts.seats import chair


def saloon(m, c, b, *, reverse, vending, luggage_bays=False):
    a = 2.7 if c.cab else 0.25
    m.box("slate", (a + b) / 2, 1.158, 0, b - a, 0.084, 2.86)
    a = 4.052 if c.cab else a
    mid = (a + b) / 2
    m.box("slate", mid, 1.158, 0, b - a, 0.084, 2.86)
    m.box("warm", mid, 3.321, 0, b - a, 0.103, 2.85)
    m.box("pearl", mid, 3.249, 0, b - a, 0.058, 1.341)
    for s in SIDES:
        m.box("light", mid, 3.218, s * 0.778, b - a, 0.051, 0.205)
        m.box("mist", mid, 3.246, s * 0.952, b - a, 0.081, 0.112)
    if c.cab:
        for s in SIDES:
            m.box("ink", 4.728, 1.927, s * 0.627, 0.153, 0.966, 0.427, 0.101)
            m.box("seat", 4.527, 1.524, s * 0.627, 0.449, 0.139, 0.448)
            m.cylinder("steel", 4.527, 1.347, s * 0.627, 0.116, 0.278, True)
        partition(m, 5.25)
    x0, x1 = c.start - 0.544, c.start + (c.rows - 1) * 0.98 + 0.541
    for x in (x0, x1):
        partition(m, x)
    for s in SIDES:
        for y, z, h, w, col in [
            (2.909, 1.21, 0.047, 0.529, "pearl"),
            (2.977, 0.945, 0.09, 0.074, "alloy"),
            (2.859, 1.178, 0.072, 0.435, "mist"),
            (2.817, 1.07, 0.025, 0.164, "lamp"),
            (1.901, 1.383, 0.054, 0.088, "sand"),
        ]:
            m.box(col, (x0 + x1) / 2, y, s * z, x1 - x0, h, w)
        for row in range(c.rows):
            x = c.start + row * 0.98
            m.box("steel", x, 2.855, s * 0.957, 0.214, 0.079, 0.056)
            for d in SIDES:
                m.box("lamp", x + 0.044 * d, 2.815, s * 0.943, 0.044, 0.013, 0.024)
        # The passage at the sliding door remains clear on both sides.
        for u, v in [
            (a, min(c.door - 0.59, x0)),
            (max(a, c.door + 0.59), x0),
            (x1, min(c.door - 0.59, b)),
            (max(x1, c.door + 0.59), b),
        ]:
            if v - u < 0.68 or u < x1 and v > x0:
                continue
            m.box("sand", (u + v) / 2, 2.205, s * 1.383, v - u, 2.01, 0.089)
    places = list(c.places())
    for row, l, k in places:
        x = c.seat_x(row)
        z = (-1 if reverse else 1) * {
            "A": -1.132,
            "B": -0.604,
            "C": 0.604,
            "D": 1.132,
        }[l]
        if k == "chair":
            chair(m.translated((x, 0.049, z)), -1 if reverse else 1, False)
            m.box("iron", x, 1.34, z, 0.207, 0.283, 0.2)
        elif k == "rack":
            for y in (1.267, 1.905, 2.543):
                m.box("steel", x, y, z, 0.724, 0.062, 0.511)
                m.box("chrome", x, y + 0.061, z * 0.822, 0.706, 0.061, 0.052)
        else:
            # Keep paired spaces distinct without drawing overlapping floor decals.
            paired = l in "CD" and (row, "C", "wheel") in places
            center, width = (z, 0.51) if paired else (z * 0.838, 0.763)
            m.box("navy", x, 1.207, center, 0.86, 0.012, width)
            m.box(
                "yellow",
                x,
                1.218,
                z - 0.22 if paired else z * 0.537,
                0.86,
                0.012,
                0.045,
            )
            if paired and l == "C":
                continue
            m.box("steel", x, 1.96, 1.31 * (1 if z > 0 else -1), 0.69, 0.047, 0.045)
    # Closed facilities. Keep them entirely behind the blank side panels.
    for start, end in (
        ((5.38, x0), (x1, c.door - 0.67))
        if c.cab
        else ((c.door + 0.67, x0), (x1, b - 0.16))
    ):
        if end - start < 1.08:
            continue
        for s in SIDES:
            if luggage_bays and s < 0:
                continue
            x = (start + end) / 2
            m.box("sand", x, 2.204, s * 1.065, end - start, 1.999, 0.789)
            m.box("pearl", x, 2.187, s * 0.666, 0.87, 1.916, 0.031)
            m.box("steel", x + 0.347, 2.187, s * 0.628, 0.043, 0.419, 0.059)
            m.box("navy", x, 2.634, s * 0.641, 0.221, 0.186, 0.029)
            if vending and s < 0 and start > x1:
                m.box("mask", x, 2.179, s * 0.613, 0.777, 1.633, 0.075)
                for i in range(4):
                    for j in range(5):
                        m.box(
                            ("red", "jade", "blue", "yellow")[(i + j) % 4],
                            x + (j - 2) * 0.12,
                            2.044 + 0.158 * i,
                            s * 0.562,
                            0.082,
                            0.105,
                            0.036,
                        )


def fittings(m, c, a, b, *, reverse):
    for s in SIDES:
        m.box("slate", (a + b) / 2, 1.137, s * 1.48, b - a, 0.122, 0.186)
        m.box("sand", (a + b) / 2, 3.266, s * 1.478, b - a, 0.145, 0.161)
        m.box("steel", c.door + 0.446, 2.118, s * 1.452, 0.039, 1.432, 0.047)
        m.box("steel", c.door - 0.395, 2.182, s * 1.494, 0.126, 0.244, 0.064)
        for j, col in enumerate(("green", "red")):
            m.box(
                col, c.door - 0.395, 2.236 - j * 0.106, s * 1.451, 0.067, 0.062, 0.029
            )
    # Pockets and seat placards below the folding tables.
    d = -1 if reverse else 1
    for row, letter, kind in c.places():
        if kind == "chair":
            x = c.seat_x(row)
            z = d * (-1.132, -0.604, 0.604, 1.132)["ABCD".index(letter)]
            m.box("seat", x + 0.253 * d, 1.742, z, 0.036, 0.169, 0.362, d * 0.022)
            m.box("slate", x + 0.331 * d, 2.191, z, 0.022, 0.056, 0.208, d * 0.009)
