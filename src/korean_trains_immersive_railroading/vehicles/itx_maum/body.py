"""Flush passenger doors, continuous belt, glazing and saloon furnishings."""

from korean_trains_immersive_railroading.geometry.mesh import SIDES
from korean_trains_immersive_railroading.parts.coach import sign
from korean_trains_immersive_railroading.parts.itx import end
from korean_trains_immersive_railroading.parts.itx_interior import saloon
from korean_trains_immersive_railroading.parts.markings import relief

from .finish import badge
from .nose import JOIN, nose
from .surfaces import EAVES, WIDTH, panel, roof, window


def sides(m, c, a, b):
    xs = c.windows()
    for s in SIDES:

        def rectangle(col, left, right, low, high, lining="sand", s=s):
            panel(
                m, col, s, (left, right, low, WIDTH), (left, right, high, WIDTH), lining
            )

        x = c.door
        # Draw the door reveals and the notch in the stripe at each carriage end.
        for lo, hi in ((a, x - 0.56), (x + 0.56, b)):
            rectangle("band", lo, hi, 1, 1.6875)
            rectangle("chalk", lo, hi, 1.6875, 1.78)
            start = a if c.cab else a + 2.25
            left, right = max(lo, start), min(hi, b - 2.25)
            if right > left:
                panel(
                    m,
                    "chalk",
                    s,
                    (max(lo, start - 0.17), min(hi, b - 2.08), 1.78, WIDTH),
                    (left, right, 1.90625, WIDTH),
                )
                if left > lo:
                    panel(
                        m,
                        "scarlet",
                        s,
                        (lo, start - 0.17, 1.78, WIDTH),
                        (lo, left, 1.90625, WIDTH),
                    )
                if hi > right:
                    panel(
                        m,
                        "scarlet",
                        s,
                        (right + 0.17, hi, 1.78, WIDTH),
                        (right, hi, 1.90625, WIDTH),
                    )
            else:
                rectangle("scarlet", lo, hi, 1.78, 1.90625)
            rectangle("scarlet", lo, hi, 1.90625, 1.96)
            last = lo
            for cx in xs:
                if lo < cx < hi:
                    rectangle("scarlet", last, cx - 0.81, 1.96, 2.90)
                    window(m, s, cx, 2.43, 0.81, 0.47, 0.142)
                    last = cx + 0.81
            rectangle("scarlet", last, hi, 1.96, 2.90)
            rectangle("scarlet", lo, hi, 2.90, EAVES)
        for side in SIDES:
            k = x + 0.54 * side
            rectangle("gasket", k - 0.02, k + 0.02, 1, EAVES, "iron")
        for low, high, col in (
            (1, 1.6875, "band"),
            (1.6875, 1.78, "chalk"),
            (1.78, 1.89, "scarlet"),
            (2.91, EAVES, "scarlet"),
        ):
            rectangle(col, x - 0.52, x + 0.52, low, high, "pearl")
        rectangle("scarlet", x - 0.52, x - 0.23, 1.89, 2.91, "pearl")
        rectangle("scarlet", x + 0.23, x + 0.52, 1.89, 2.91, "pearl")
        window(m, s, x, 2.4, 0.23, 0.51, 0.105)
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
    roof(m, a, b, cab=c.cab)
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
        m.box("pearl", x, 3.179, 0, 0.121, 0.126, 0.716)
        m.box("screen", x, 2.993, 0, 0.106, 0.336, 0.644)
        for d in SIDES:
            sign_x = x + d * 0.055
            m.face(
                "route",
                (sign_x, 2.882, 0.295 * d),
                (sign_x, 2.882, -0.295 * d),
                (sign_x, 3.093, -0.295 * d),
                (sign_x, 3.093, 0.295 * d),
            )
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
    d = -1 if c.number == 4 else 1
    for row, letter, kind in c.places():
        if kind == "chair":
            x = c.seat_x(row)
            z = d * (-1.132, -0.604, 0.604, 1.132)["ABCD".index(letter)]
            m.box("seat", x + 0.253 * d, 1.742, z, 0.036, 0.169, 0.362, d * 0.022)
            m.box("slate", x + 0.331 * d, 2.191, z, 0.022, 0.056, 0.208, d * 0.009)
    if c.number == 3:
        for x in (c.start - 0.937, c.start + 0.98 * (c.rows - 1) + 0.943):
            for y in (1.285, 1.926, 2.563):
                m.box("steel", x, y, -1.043, 0.664, 0.062, 0.622)
                m.box("chrome", x, y + 0.057, -0.749, 0.663, 0.068, 0.037)
