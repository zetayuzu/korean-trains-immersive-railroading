"""Flat-shaded sections for 3.15 m single-deck bodies. Coordinates are metres from the leading coupling plane."""

from itertools import pairwise
from math import cos, pi, sin

from korean_trains_immersive_railroading.geometry.mesh import SIDES
from korean_trains_immersive_railroading.parts.itx import glass

DEPTH = 0.042
WIDTH = 1.575
EAVES = 3.375
# The section at the cab/body joint must match on both sides of the seam.
ROOF = [
    (EAVES + 0.375 * sin(i * pi / 16), 1.2 + 0.375 * cos(i * pi / 16)) for i in range(9)
]


def panel(m, paint, s, bottom, top, lining="sand"):
    """A strip between two (left, right, height, half-width) stations."""
    a, b, y, z = bottom
    c, d, h, w = top
    pts = [(a, y, s * z), (b, y, s * z), (d, h, s * w), (c, h, s * w)]
    if a == b:
        pts.pop(0)
    elif c == d:
        pts.pop()
    m.face(paint, *pts, reverse=s < 0)
    if lining:
        # IR draws both sides. A coincident lining flickers through the paint.
        m.face(lining, *[(x, y, z - s * DEPTH) for x, y, z in pts], reverse=s > 0)


def roof(m, a, b, *, cab):
    for s in SIDES:
        for i, ((y, z), (h, w)) in enumerate(pairwise(ROOF)):
            paint = "scarlet" if i < 3 else "crown" if i < 6 else "steel"
            panel(m, paint, s, (a, b, y, z), (a, b, h, w), "slate")
        # Return the roof into the end wall without a rectangular overhang.
        for x in (b,) if cab else (a, b):
            for (y, z), (h, w) in pairwise(ROOF):
                m.face(
                    "iron",
                    (x, EAVES, 0),
                    (x, y, z * s),
                    (x, h, w * s),
                    reverse=(x == b) == (s > 0),
                )
            m.face(
                "iron",
                (x, EAVES, 0),
                (x, 3.75, 1.2 * s),
                (x, 3.75, 0),
                reverse=(x == b) == (s > 0),
            )
    m.face("steel", (a, 3.75, -1.2), (a, 3.75, 1.2), (b, 3.75, 1.2), (b, 3.75, -1.2))


def rounded_rect(s, x, y, w, h, r, radius, depth):
    for i, (dx, dy) in enumerate(((1, 1), (-1, 1), (-1, -1), (1, -1))):
        for n in range(5):
            t = (i + n / 4) * pi / 2
            yield (
                x + dx * (w - r) + radius * cos(t),
                y + dy * (h - r) + radius * sin(t),
                s * depth,
            )


def window(m, s, x, y, w, h, r, paint="scarlet", tint="pane", *, lining="sand"):
    """Fill a rectangular opening with a radiused gasket and recessed glass."""

    def loop(radius, depth):
        return rounded_rect(s, x, y, w, h, r, radius, depth)

    outer = list(loop(r, WIDTH))
    lip = list(loop(r - 0.032, WIDTH))
    pane = list(loop(r - 0.032, WIDTH - DEPTH))
    for i, (dx, dy) in enumerate(((1, 1), (-1, 1), (-1, -1), (1, -1))):
        corner = (x + w * dx, y + h * dy, s * WIDTH)
        for a, b in pairwise(outer[5 * i : 5 * i + 5]):
            m.face(paint, corner, b, a, reverse=s < 0)
            m.face(
                lining,
                *[(i, j, k - s * DEPTH) for i, j, k in (corner, b, a)],
                reverse=s > 0,
            )
    m.join("gasket", outer, lip, reverse=s < 0)
    m.join("gasket", list(loop(r, WIDTH - DEPTH)), pane, reverse=s > 0)
    m.join("rimlight", lip, pane, reverse=s < 0)
    for i, p in enumerate(pane):
        glass(m, tint, [(x, y, p[2]), pane[i - 1], p])
