"""Folded steel sides, low-floor wells and the green double-deck ribbons."""

from itertools import pairwise

from korean_trains_immersive_railroading.geometry.mesh import SIDES
from korean_trains_immersive_railroading.parts.coach import sign
from korean_trains_immersive_railroading.parts.itx import end
from korean_trains_immersive_railroading.parts.itx_bogie import running_bogies
from korean_trains_immersive_railroading.parts.itx_gear import (
    climate_unit,
    collector,
    underframe,
)
from korean_trains_immersive_railroading.parts.itx_shell import WIDTH as STANDARD_WIDTH
from korean_trains_immersive_railroading.parts.itx_shell import panel, window

from .interior import inside
from .layout import PITCH, WIDTH, deck_windows, roof_section
from .mark import badge
from .nose import JOIN, nose


def sheet(m, s, a, b, y, h, paint):
    if b > a:
        panel(m, paint, s, (a, b, y, WIDTH), (a, b, h, WIDTH), "mist")


def glazing(m, s, a, b, bottom, top, openings, paint, *, blue_stripe=False):
    """Cut one run of windows. Keep the steel behind each reveal open."""

    def gap(start, stop):
        if blue_stripe:
            sheet(m, s, start, stop, bottom, 1.19, "navy")
            sheet(m, s, start, stop, 1.19, top, paint)
        else:
            sheet(m, s, start, stop, bottom, top, paint)

    for x, width in sorted(openings):
        left = x - width / 2
        assert a <= left and x + width / 2 <= b
        gap(a, left)
        window(
            m.translated((0, 0, s * (WIDTH - STANDARD_WIDTH))),
            s,
            x,
            (bottom + top) / 2,
            width / 2,
            (top - bottom) / 2,
            0.151,
            paint,
            lining="mist",
        )
        a = x + width / 2
    gap(a, b)


def ribbon(m, s, a, b, car):
    # Distances from the outer end. The yellow and red bands meet at the
    # gangway between 4 and 5, independently of the seat and window order.
    def profile(x):
        u = x if car == 4 else 20 - x
        return [
            1.94,
            2.29 - max(0, u - 14) * 0.037,
            2.29,
            max(2.32, 2.64 - 0.022 * u),
            2.64,
            2.69,
            2.87,
            2.91,
            3.085,
        ]

    cuts = (
        [a]
        + [
            x
            for x in ((14, 0.32 / 0.022) if car == 4 else (20 - 0.32 / 0.022, 6))
            if a < x < b
        ]
        + [b]
    )
    for l, r in pairwise(cuts):
        lo, hi = profile(l), profile(r)
        for i, color in enumerate(
            ("nickel", "scarlet", "pearl", "yellow", "pearl", "pine", "pearl", "green")
        ):
            if lo[i] == lo[i + 1] and hi[i] == hi[i + 1]:
                continue
            # Triangles where the accent starts, quads along the rest.
            pts = [(l, lo[i]), (r, hi[i]), (r, hi[i + 1]), (l, lo[i + 1])]
            for paint, z, reverse in (
                (color, WIDTH, s < 0),
                ("mist", WIDTH - 0.042, s > 0),
            ):
                m.face(
                    paint,
                    *[(x, y, s * z) for x, y in dict.fromkeys(pts)],
                    reverse=reverse,
                )


def entrance(m, s, x, crew):
    w = 0.406 if crew else 0.56
    l, r = x - w, x + w
    for dx in (-w + 0.02, w - 0.02):
        sheet(m, s, x + dx - 0.02, x + dx + 0.02, 0.97, 3.375, "gasket")
    l += 0.04
    r -= 0.04
    for y, h, col in (
        (0.97, 1.19, "steel"),
        (1.19, 1.22, "gasket"),
        (1.22, 1.39, "rim" if crew else "orange"),
        (1.39, 1.93, "rim"),
        (2.83, 3.24, "rim"),
        (3.24, 3.28, "gasket"),
        (3.28, 3.375, "rim"),
    ):
        sheet(m, s, l, r, y, h, col)
    glazing(m, s, l, r, 1.93, 2.83, [(x, 0.5 if crew else 0.665)], "rim")
    m.box("steel", x, 3.301, s * WIDTH, 2 * w + 0.11, 0.056, 0.115)
    m.box("iron", x, 1.135, s * 1.56, 0.99, 0.116, 0.16)
    m.box("yellow", x, 1.196, s * 1.427, 0.966, 0.016, 0.072)
    for d in SIDES:
        m.box("chrome", x + d * (w - 0.076), 2.089, 1.389 * s, 0.033, 1.312, 0.032)
        m.box("iron", x + d * 0.409, 0.847, s * 1.413, 0.074, 0.542, 0.088)
    for y in (0.609, 0.864, 1.076):
        m.box("steel", x, y, s * 1.48, 0.81, 0.046, 0.247)
        m.box("nickel", x, y + 0.024, s * 1.59, 0.79, 0.021, 0.054)
    if crew:
        m.box("iron", x + 0.28, 1.884, s * 1.578, 0.052, 0.233, 0.034)
        m.box("chrome", x + 0.28, 1.9, s * 1.601, 0.033, 0.175, 0.038)
    return x + w


def side(m, c, s, a, b):
    openings = []
    if not c.bilevel:
        # Two rows to a bay; car 3 has a single row by the accessible area.
        if c.rows % 2:
            openings.append((c.center - PITCH * (c.rows - 1) / 2, 0.83))
        openings.extend(
            (c.center + PITCH * (2 * i + 1 - c.rows / 2 + c.rows % 2), 1.64)
            for i in range(c.rows // 2)
        )
        if c.cab:
            openings.append((2.91, 0.95))
    for d in (1,) if c.cab else SIDES:
        if (c.number, d) not in ((3, -1), (6, 1)):
            openings.append((1.115 if d < 0 else c.length - 1.115, 0.66))
    doors = [(x, False) for x in c.doors]
    if c.cab:
        doors.insert(0, (3.969, True))
    for x, crew in [*doors, (None, False)]:
        r = b if x is None else x - (0.406 if crew else 0.56)
        windows = [p for p in openings if a < p[0] < r]
        sheet(m, s, a, r, 0.97, 1.06, "steel")
        if c.bilevel and a < 10 < r:
            glazing(m, s, a, r, 1.06, 1.94, deck_windows(s), "nickel", blue_stripe=True)
        else:
            sheet(m, s, a, r, 1.06, 1.19, "navy")
            sheet(m, s, a, r, 1.19, 1.94, "nickel")
        if c.bilevel:
            if a < 10 < r:
                ribbon(m, s, a, r, c.number)
                glazing(m, s, a, r, 3.085, 3.965, deck_windows(s), "pearl")
            else:
                # The green, gold and red stripes reach the gangway on the
                # inside of the pair, including the small vestibule window.
                pane_x, w = windows[0]
                ribbon(m, s, a, pane_x - w / 2, c.number)
                glazing(
                    m, s, pane_x - w / 2, pane_x + w / 2, 1.94, 2.83, windows, "pearl"
                )
                sheet(m, s, pane_x - w / 2, pane_x + w / 2, 2.83, 3.085, "green")
                ribbon(m, s, pane_x + w / 2, r, c.number)
                sheet(m, s, a, r, 3.085, 3.965, "rim")
            sheet(m, s, a, r, 3.965, 4.02, "silver")
        else:
            glazing(m, s, a, r, 1.94, 2.83, windows, "pearl")
            for y, h, col in (
                (2.83, 2.94, "pine"),
                (2.94, 3.04, "yellow"),
                (3.04, 3.25, "green"),
                (3.25, 3.375, "rim"),
            ):
                sheet(m, s, a, r, y, h, col)
            for y in (1.28, 1.75, 1.81):
                m.box("silver", (a + r) / 2, y, s * 1.563, r - a, 0.016, 0.014)
        if x is None:
            break
        a = entrance(m, s, x, crew)
        if c.bilevel:
            sheet(m, s, x - 0.56, a, 3.375, 4.02, "rim")
            m.box("green", x, 3.028, 1.563 * s, 1.037, 0.114, 0.012)
        if not crew:
            dx = 1 if x < 10 else -1
            sign(m, "num", x + 0.717 * dx, 2.338, s * 1.564, 0.224, 0.291)
            sign(m, "led", x + 0.951 * dx, 2.699, s * 1.564, 0.666, 0.205)
    if c.bilevel:
        for d in SIDES:
            for i in range(7):
                m.box(
                    "iron",
                    10 + d * 6.8,
                    3.586 + 0.046 * i,
                    1.565 * s,
                    1.062,
                    0.022,
                    0.024,
                )
        badge(m, 4.96 if c.number == 4 else 15.04, 2.19, s)
    else:
        badge(m, 5.162 if c.cab else 15.84, 2.183 if c.cab else 1.596, s)
    sign(m, "serial", c.length - 4.694, 1.345, s * 1.564, 0.662, 0.128)


def body(m, c):
    a, b = JOIN if c.cab else 0.25, c.length - 0.25
    if c.cab:
        nose(m)
    else:
        end(m, a, 1)
    end(m, b, -1)
    roof = roof_section(c.bilevel)
    for s in SIDES:
        side(m, c, s, a, b)
        for (y, z), (h, w) in pairwise(roof):
            panel(m, "silver", s, (a, b, y, z), (a, b, h, w), "mist")
            for x in (b,) if c.cab else (a, b):
                m.face(
                    "steel",
                    (x, 3.35, 0),
                    (x, y, z * s),
                    (x, h, w * s),
                    reverse=(x == b) == (s > 0),
                )
        for x in (b,) if c.cab else (a, b):
            m.face(
                "steel",
                (x, 3.35, 0),
                (x, roof[0][0], s * WIDTH),
                (x, 3.35, s * WIDTH),
                reverse=(x == b) == (s < 0),
            )
            m.face(
                "steel",
                (x, 3.35, 0),
                (x, roof[-1][0], s * roof[-1][1]),
                (x, roof[-1][0], 0),
                reverse=(x == b) == (s > 0),
            )
    height, width = roof[-1]
    m.box("alloy", (a + b) / 2, height - 0.022, 0, b - a, 0.044, width * 2)
    if c.bilevel:
        for d in SIDES:
            m.box("rim", 10 + d * 9.69, 3.71, 0, 0.13, 0.66, 2.97)
            m.box("alloy", 10 + d * 7.33, 4.408, 0, 3.512, 0.057, 1.802)
            for i in range(14):
                m.box(
                    "steel", 10 + d * (6.38 + i * 0.142), 4.445, 0, 0.062, 0.027, 1.505
                )
    else:
        if c.pan:
            collector(m, 4.7 if c.number == 2 else 15.3, 1 if c.number == 2 else -1)
        for x in (
            (10.5, 15.8) if c.number == 2 else (4.2, 9.5) if c.pan else (6.5, 15.1)
        ):
            climate_unit(m, x, 1.7)
    inside(m, c)


def gear(m, c):
    motor = c.number in (2, 3, 6, 7)
    running_bogies(m, c.pivots, motor)
    m.group = "FRAME_1"
    if not c.bilevel:
        underframe(m, c, motor)
    else:
        m.box("iron", 10, 0.257, 0, 9.18, 0.10, 2.852)
        for d in SIDES:
            m.box("iron", 10 + d * 7.50, 1.058, 0, 4.50, 0.148, 2.731)
            m.box("steel", 10 + d * 4.92, 0.639, 0, 1.055, 0.122, 2.81, -d * 0.69)
        for s in SIDES:
            panel(
                m,
                "skirt",
                s,
                (5.45, 14.55, 0.27, 1.39),
                (5.38, 14.62, 0.41, 1.54),
                "steel",
            )
            panel(
                m,
                "steel",
                s,
                (5.38, 14.62, 0.41, 1.54),
                (4.72, 15.28, 0.97, WIDTH),
                "mist",
            )
    m.group = "SHELL_1"
