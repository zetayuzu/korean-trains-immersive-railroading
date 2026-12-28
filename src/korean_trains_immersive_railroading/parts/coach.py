"""Coach windows, lettering and 860 mm standard-gauge wheelsets."""

import math

from korean_trains_immersive_railroading.geometry.mesh import SIDES


def sign(m, label, x, y, z, w, h):
    m.face(
        label,
        (x - w / 2, y - h / 2, z),
        (x + w / 2, y - h / 2, z),
        (x + w / 2, y + h / 2, z),
        (x - w / 2, y + h / 2, z),
        reverse=z < 0,
        flip=z < 0,
    )


def wheelset(m, a):
    m.cylinder("iron", a, 0.43, 0, 0.099, 2.324)
    for s in SIDES:
        m.cylinder("rim", a, 0.43, s * 0.754, 0.43, 0.122, steps=32)
        m.cylinder("dark", a, 0.43, s * 0.814, 0.39, 0.025, steps=32)
        m.cylinder("steel", a, 0.43, s * 0.84, 0.201, 0.057)


def _rounded_rect(x, y, width, height, radius, steps):
    """Counterclockwise rounded rectangle. All nested rings use matching corners."""
    for n, (i, j) in enumerate(((1, 1), (-1, 1), (-1, -1), (1, -1))):
        for step in range(steps + 1):
            a = (n + step / steps) * math.pi / 2
            yield (
                x + i * (width / 2 - radius) + radius * math.cos(a),
                y + j * (height / 2 - radius) + radius * math.sin(a),
            )


def window(m, side, x, y, width, height, r, panel, wall, inner, *, skin, liner):
    """Pierce both skins of a coach panel and recess the glazing in a rubber seal."""

    def ring(w, h, radius, z):
        return [(a, b, side * z) for a, b in _rounded_rect(x, y, w, h, radius, steps=6)]

    # The side sheet is pierced all the way through, including the inner liner.
    def sheet(w, h, z):
        return ring(w, h, 0.001, z)

    w, h = panel
    front = ring(width, height, r, skin + 0.007)
    outside = ring(width - 0.066, height - 0.066, r - 0.033, skin + 0.020)
    rubber = ring(width - 0.112, height - 0.112, r - 0.056, skin + 0.001)
    glass = ring(width - 0.122, height - 0.122, r - 0.061, skin - 0.033)
    inside = ring(width - 0.086, height - 0.086, r - 0.043, liner)
    for paint, a, b in [
        (wall, sheet(w, h, skin), front),
        ("seam", front, outside),
        ("rubber", outside, rubber),
        ("steel", rubber, glass),
        ("rubber", glass, inside),
        (inner, inside, sheet(w, h, liner)),
    ]:
        m.join(paint, a, b, reverse=side < 0)
    # IR 1.11 selects the translucent pass via the ALPHA group token.
    group = m.group
    m.group = "SHELL_2_ALPHA"
    for i in range(len(glass)):
        for reverse in (True, False):
            m.face(
                "glass",
                (x, y, side * (skin - 0.033)),
                glass[i - 1],
                glass[i],
                reverse=reverse,
            )
    m.group = group
