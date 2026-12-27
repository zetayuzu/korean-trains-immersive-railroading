"""Flush passenger doors, continuous belt, glazing and saloon furnishings."""

from korean_trains_immersive_railroading.geometry.mesh import SIDES
from korean_trains_immersive_railroading.geometry.voxel import Grid
from korean_trains_immersive_railroading.parts.coach import sign
from korean_trains_immersive_railroading.parts.itx import end, glass
from korean_trains_immersive_railroading.parts.itx_interior import saloon
from korean_trains_immersive_railroading.parts.markings import relief

from .finish import badge
from .nose import JOIN, N, nose


def sides(m, c, a, b):
    # Both sides are pierced on the same lattice. Thin the belt at the vestibules.
    grid = Grid(N)
    length = round((b - a) * N)
    pitch = (b - a) / length
    xs = c.windows()
    openings = [(x, 0.78, 2.43, 0.438, 0.09) for x in xs] + [
        (c.door, 0.198, 2.40, 0.48, 0.093)
    ]
    for i in range(length):
        x = a + (i + 0.5) * pitch
        cx, w, cy, h, r = min(openings, key=lambda q: abs(q[0] - x))
        u = abs(x - cx)
        step = min(x - a if not c.cab else 100, b - x)
        edge = min(1, max(0, (step - 2.06) * 6))
        high = 57 + round(edge * 4)
        door = abs(x - c.door)
        for j in range(32, 108):
            y = (j + 0.5) / N
            dist = max(0, u - w + r) ** 2 + max(0, abs(y - cy) - h + r) ** 2
            if dist < r * r:
                continue
            paint = "band" if j < 54 else "chalk" if j < high else "scarlet"
            lining = "sand"
            if dist < (r + 0.042) ** 2:
                paint = lining = "gasket"
            elif door < 0.572:
                lining = "pearl"
                if door > 0.53 or j in (33, 104):
                    paint = "gasket"
                elif door > 0.49 or j in (34, 103):
                    paint = "alloy"
            grid.pair(paint, i, i + 1, j, j + 1, 46, 50)
            grid.pair(lining, i, i + 1, j, j + 1, 45, 46)
    grid.export(m, "SHELL_1", (a, 0, 0), stretch=(pitch * N, 1, 1.008))
    for s in SIDES:
        for x, w, y, h, _ in openings:
            glass(
                m,
                "pane",
                [
                    (x + dx * (w + 0.016), y + dy * (h + 0.016), 1.531 * s)
                    for dx, dy in ((-1, -1), (1, -1), (1, 1), (-1, 1))
                ],
            )
        x = c.door
        m.box("band", x, 3.297, 1.604 * s, 1.203, 0.044, 0.083)
        m.box("silver", x, 3.324, 1.599 * s, 1.185, 0.016, 0.068)
        m.box("gasket", x, 1.043, 1.594 * s, 1.01, 0.047, 0.051)
        m.box("steel", x, 0.722, 1.479 * s, 0.925, 0.542, 0.151)
        for y in (0.545, 0.773, 1.02):
            m.box("rimlight", x, y, 1.569 * s, 0.788, 0.042, 0.057)
            m.box("silver", x, y + 0.024, 1.599 * s, 0.776, 0.015, 0.046)
        d = -1 if c.cab else 1
        sign(m, "num", x + 0.757 * d, 2.097, s * 1.584, 0.24, 0.165)
        m.box("yellow", x + 0.745 * d, 1.868, s * 1.608, 0.094, 0.124, 0.053)
        if c.cab:
            badge(m, s)
            relief(m, (x + 1.93 * d, 2.111, 1.575 * s), 0.722, "white", side=s)
        else:
            sign(m, "led", b - 1.367, 2.746, 1.593 * s, 0.718, 0.213)
        at = (xs[0] + xs[-1]) / 2
        m.box("chrome", at, 3.213, 1.584 * s, 0.319, 0.174, 0.033)
        for i in range(4):
            m.box("steel", at, 3.152 + i * 0.039, 1.604 * s, 0.251, 0.017, 0.026)
        for i, col in enumerate(("yellow", "red", "tail")):
            m.box(col, at + 0.244 * d, 3.131 + i * 0.066, s * 1.61, 0.059, 0.048, 0.071)


def body(m, c):
    a, b = JOIN if c.cab else 0.25, c.length - 0.25
    if c.cab:
        nose(m)
    else:
        end(m, a, 1)
    end(m, b, -1)
    sides(m, c, a, b)
    for y, h, w, paint in (
        (108, 3, 50, "scarlet"),
        (111, 3, 49, "scarlet"),
        (114, 2, 47, "vermilion"),
        (116, 2, 45, "crown"),
        (118, 1, 42, "crown"),
        (119, 1, 39, "steel"),
    ):
        m.box(paint, (a + b) / 2, (y + h / 2) / N, 0, b - a, h / N, w * 0.063)
    saloon(
        m,
        c,
        b,
        reverse=c.number == 4,
        vending=c.number == 2,
        luggage_bays=c.number == 3,
    )
    # Ceiling monitors and a pair of open luggage bays on car 3.
    for x in (c.start - 0.38, c.start + 7.6, c.start + 0.98 * (c.rows - 1) + 0.38):
        m.box("pearl", x, 3.142, 0, 0.121, 0.204, 0.716)
        m.box("screen", x, 2.993, 0, 0.106, 0.336, 0.644)
        sign_x = x + 0.055
        m.face(
            "route",
            (sign_x, 2.882, 0.295),
            (sign_x, 2.882, -0.295),
            (sign_x, 3.093, -0.295),
            (sign_x, 3.093, 0.295),
        )
    if c.number == 3:
        for x in (c.start - 0.937, c.start + 0.98 * (c.rows - 1) + 0.943):
            for y in (1.285, 1.926, 2.563):
                m.box("steel", x, y, -1.043, 0.664, 0.062, 0.622)
                m.box("chrome", x, y + 0.057, -0.749, 0.663, 0.068, 0.037)
