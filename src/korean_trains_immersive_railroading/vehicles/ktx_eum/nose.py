"""Stepped aluminium fairing, from the cover split to the cab access door."""

from itertools import pairwise
from math import sqrt

from korean_trains_immersive_railroading.geometry.mesh import SIDES
from korean_trains_immersive_railroading.geometry.voxel import Grid

# x, crown, half breadth at sill, drop from crown to shoulder, underside
STATIONS = (
    (0, 1.21, 0.28, 0.07, 0.53),
    (0.12, 1.34, 0.72, 0.16, 0.44),
    (0.34, 1.49, 0.99, 0.26, 0.38),
    (0.72, 1.66, 1.176, 0.34, 0.32),
    (1.25, 1.86, 1.285, 0.405, 0.30),
    (1.86, 2.23, 1.376, 0.435, 0.30),
    (2.32, 2.53, 1.427, 0.45, 0.30),
    (3.62, 3.46, 1.517, 0.48, 0.33),
    (4.22, 3.765, 1.552, 0.50, 0.34),
    (4.92, 3.89, 1.575, 0.487, 0.33),
    (5.8, 3.94, 1.575, 0.47, 0.31),
    (8, 3.94, 1.575, 0.47, 0.31),
)
N = 32
DZ = 1.575 / 50


def section(x):
    for a, b in pairwise(STATIONS):
        if x <= b[0]:
            t = (x - a[0]) / (b[0] - a[0])
            return tuple(left + t * (right - left) for left, right in zip(a[1:], b[1:]))
    raise ValueError(x)


def height(x, z):
    top, w, drop, _ = section(x)
    return round(N * (top - drop * (1 - sqrt(max(0, 1 - (z / w) ** 4)))))


# Shared horizontal datums. Keep these on the nose grid, including the
# stretch behind the cab door where the two differently built shells meet.
BELT = 60 / N
STRIPE = 97 / N
TRIM = 2 / N
JOIN = 8


def ease(t):
    u = min(1, max(0, t))
    return u * u * (3 - 2 * u)


def belt(x):
    # Only the lower boundary sweeps over the door. At the front, both
    # boundaries converge on the corner of the lamp surround.
    top = STRIPE - (STRIPE - 2) * (max(0, (5.28 - x) / 3.06) ** 1.68)
    bottom = (
        2 + 0.535 * ease((x - 2.22) / 3.38) - (2.535 - BELT) * ease((x - 6.31) / 1.48)
    )
    return bottom, top


def quarter_light(x, y):
    # The small forward end follows the taper of the mask. A second,
    # inset window on the driver's side of the divider is visibly larger.
    u = x - 0.16 * (y - 2.63)
    low = 2.39 + 0.224 * ease((x - 3.96) / 1.37)
    high = 2.607 + 0.342 * ease((x - 3.89) / 1.36)
    margin = min(u - 3.96, 5.26 - u, y - low, high - y)
    if margin > 0:
        return "rubber" if abs(u - 4.71) < 0.023 else None
    if margin > -0.046:
        return "rubber"
    if margin > -0.068:
        return "frame"
    return "body"


def paint(x, y, z, w, h):
    # Two sliding halves of the coupler cover. A dark reveal follows the
    # compound edge over the top, along the sides and below the blue skirt.
    joint = 0.78 - 0.32 * (z / 1.05) ** 4
    if (
        (x < joint and z < 0.025)
        or (abs(x - joint) < 0.034 and z < 1.056)
        or (abs(z - 1.04) < 0.019 and x < 0.55)
    ):
        return "seam"
    if x < 0.15 and y < 0.71 and z < 0.10:
        return "ink"
    if 1.5 < x < 3.18 and z > w - 0.05:
        for cx, cy in ((2.63, 0.771), (2.018, 1.463)):
            dx = abs(x - cx - 0.12 * (y - cy))
            dy = abs(y - cy)
            if dx < 0.374 and dy < 0.226 and dx + dy < 0.55:
                if dx > 0.339 or dy > 0.19 or dx + dy > 0.50:
                    return "seam"
                return "alloy" if y < 1.3 else "steelblue"
    if y < 0.46:
        return "keel"
    if 1.26 < x < 4.94 and z < 1.035 and y > h - 0.13:
        return "rubber" if z > 0.98 or x < 1.32 else "visor"
    if x > 2.22 and z > w - 0.09:
        lower, upper = belt(x)
        # The diagonal falls towards the coupler, then turns into the sill.
        joint = (
            3.795 + 1.215 * (max(1.245, min(y, 3.08)) - 1.245) + 0.19 * max(y - 3.08, 0)
        )
        if abs(x - joint) < 0.03 and y > 1.11:
            return "rubber" if lower <= y <= upper else "seam"
        if abs(x - 2.22 - 1.32 * (2 - y)) < 0.025 and 1.125 < y < 2:
            return "seam"
        if upper <= y < upper + TRIM:
            return "champagne"
        if lower <= y < upper:
            return "visor"
        if (
            3.35 < x < 3.51
            and 1.43 < y < 1.69
            and (abs(x - 3.43) > 0.05 or y < 1.47 or y > 1.65)
        ):
            return "seam"
        if 3.22 < x < 3.27 and 1.49 < y < 1.78:
            return "steel"
    if x > 2.44 and y < 1.14:
        return "sill"
    if y < 1.34:
        return "steelblue" if x < 0.688 else "alloy"
    # Follow the lower fairing instead of ending both reflections at x=3.
    if y < 1.47 and x > 3.54 - 1.34 * (y - 1.13):
        return "glint"
    if y < BELT and x > 3.54 - 1.34 * (y - 1.13):
        return "steelblue"
    if y > 121 / N:
        return "sky"
    if y > 113 / N:
        return "glint"
    return "azure"


def nose(m):
    g = Grid(N)
    for i in range(JOIN * N):
        x = (i + 0.5) / N
        _, w, _, base = section(x)
        edge = round(w / DZ)
        for j in range(edge):
            z = (j + 0.5) * DZ
            hi = height(x, z)
            lo = round(base * N) + max(0, 5 - (edge - j)) * 2
            if i >= 115:
                lo = max(lo, 35)
            if i >= 110 and j < edge - 3:
                lo = max(lo, hi - 3)
            if i >= 103 and j < edge - 3 and x < 3.45:
                lo = max(lo, hi - 5)
            # A complete through-opening above the instrument binnacle.
            for k in range(lo, hi):
                y = (k + 0.5) / N
                if (
                    2.405 < y < 3.48
                    and j < 29
                    and x > 2.13
                    and (j < 27 or 2.47 < y < 3.4)
                ):
                    continue
                col = paint(x, y, z, w, hi / N)
                if 3.8 < x < 5.5 and 2.25 < y < 3.03 and j >= edge - 3:
                    frame = quarter_light(x, y)
                    if frame is None:
                        continue
                    if frame != "body":
                        col = frame
                if 2.1 < x < 3.9 and 2.35 < y < 3.56 and 27 <= j < 32:
                    col = "rubber"
                for side in (j, -j - 1):
                    g.cells[i, k, side] = col
    # 517 follows the changing width of the skin, so a planar decal
    # cannot float off the flank or disappear into the next step.
    for side in SIDES:
        for row, bits in enumerate(
            ("###..#..###", "#...##....#", "###..#...#.", "..#..#...#.", "###.###..#.")
        ):
            for col, bit in enumerate(bits):
                if bit == "#":
                    i = 140 + side * (col - 5)
                    outer = round(section((i + 0.5) / N)[1] / DZ)
                    g.cells[i, 70 - row, outer - 1 if side == 1 else -outer] = "ink"
    # Bridge between the inclined transparent pane and roof. Leave room for
    # lateral sight lines from both seats behind the A-pillars.
    for k in range(77, 112):
        i = round(69 + (k - 77) * 1.40)
        g.pair("rubber", i - 1, i + 3, k, k + 1, 29, 32)
        g.pair("visor", i + 1, i + 6, k, k + 1, 32, 36)
    g.fill("rubber", 68, 74, 75, 77, -29, 29)
    g.fill("rubber", 115, 121, 111, 113, -29, 29)
    for k in range(77, 112):
        i = round(69 + (k - 77) * 1.40)
        inset = max(0, 81 - k, k - 107)
        if inset:
            g.pair("rubber", i - 1, i + 4, k, k + 1, 29 - inset, 31)
    for i in range(126, 140):
        k = height((i + 0.5) / N, 0)
        g.fill(
            "mask" if i < 129 or i >= 137 else "ice", i, i + 1, k - 1, k + 1, -10, 10
        )
    g.export(
        m,
        "SHELL_1",
        stretch=(1, 1, N * DZ),
        top_paint={
            "azure": "cobalt",
            "alloy": "sill",
            "glint": "steelblue",
            "visor": "ink",
            "sky": "steelblue",
        },
    )
    m.group = "SHELL_2_ALPHA"
    for rev in (False, True):
        m.face(
            "wind",
            (2.197, 2.38, -0.967),
            (2.197, 2.38, 0.967),
            (3.794, 3.52, 0.967),
            (3.794, 3.52, -0.967),
            reverse=rev,
        )
        for s in SIDES:
            m.face(
                "quarter",
                (3.81, 2.34, 1.46 * s),
                (5.37, 2.34, 1.46 * s),
                (5.37, 3.02, 1.46 * s),
                (3.81, 3.02, 1.46 * s),
                reverse=rev,
            )
    for s in SIDES:
        m.group = "SHELL_1"
        # Park the paired arms on the glass rather than across the driver's sightline.
        for i in range(13):
            y = 2.47 + i * 0.041
            x = 2.197 + 1.401 * (y - 2.38) - 0.065
            m.box("ink", x, y, s * (0.825 - 0.023 * i), 0.046, 0.045, 0.052, 0.062)
        for i in range(22):
            y = 2.452 + 0.106 * (i / 21) ** 2
            x = 2.197 + 1.401 * (y - 2.38) - 0.061
            m.box("rubber", x, y, s * (0.072 + i * 0.037), 0.042, 0.033, 0.043, 0.036)
        m.box("steel", 2.29, 2.487, s * 0.808, 0.107, 0.062, 0.08)
        m.box("steel", 2.197, 2.493, 0.821 * s, 0.094, 0.068, 0.099)
        # Lower paired running lamps, recessed in the angled black band.
        for j in (14, 18, 27):
            h = height(1.64, (j + 0.5) * DZ) / N
            m.box(
                "rubber",
                1.60,
                h + 0.021,
                s * j * DZ,
                0.103,
                0.276,
                0.116 if j != 27 else 0.202,
                0.453,
            )
            if j == 27:
                m.box("lens", 1.553, h + 0.054, s * j * DZ, 0.067, 0.24, 0.165, 0.39)
                for k in range(4):
                    m.box(
                        "ruby",
                        1.377 + k * 0.083,
                        h - 0.033 + k * 0.051,
                        s * j * DZ,
                        0.038,
                        0.027,
                        0.107,
                        0.048,
                    )
            else:
                m.group = f"HEADLIGHT_{1 if s < 0 else 2}_0xFFF4DE"
                m.box("lamp", 1.55, h + 0.051, s * j * DZ, 0.065, 0.202, 0.066, 0.331)
                m.group = "SHELL_1"
