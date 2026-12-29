"""Open mineral stock. The coal hopper discharges on both sides of a ridge."""

from random import Random

from korean_trains_immersive_railroading.geometry.mesh import SIDES
from korean_trains_immersive_railroading.geometry.voxel import Grid
from korean_trains_immersive_railroading.parts.coach import sign
from korean_trains_immersive_railroading.parts.markings import relief

# Opposite sides of each transverse partition are separate holds.
BAYS = (-3.9, -1.3, 1.3, 3.9)


def brake_end(m, x, y):
    """End platform, ladder and octagonal hand brake."""
    m.box("iron", x, y - 0.54, 0.56, 0.39, 0.095, 1.22)
    m.box("rim", x, y - 0.48, 0.56, 0.33, 0.04, 1.24)
    for z in (0.78, 1.17):
        m.box("white", x - 0.07, y + 0.02, z, 0.044, 1.25, 0.04)
        m.box("steel", x + 0.115, y + 0.55, z, 0.39, 0.046, 0.05)
        m.box("iron", x + 0.118, y - 0.651, z, 0.076, 0.288, 0.068)
    for i in range(4):
        m.box("rail", x - 0.068, y - 0.32 + i * 0.291, 0.98, 0.051, 0.04, 0.414)
    m.box("iron", x + 0.06, y - 0.31, 0.26, 0.1, 1.13, 0.075)
    m.cylinder("steel", x, y, 0.26, 0.103, 0.19, steps=8, longitudinal=True)
    for s in SIDES:
        m.box("rail", x - 0.117, y + s * 0.188, 0.26, 0.042, 0.044, 0.234)
        m.box("rail", x - 0.117, y, 0.26 + s * 0.188, 0.042, 0.23, 0.044)
        for k in SIDES:
            m.box("rail", x - 0.117, y + s * 0.14, 0.26 + k * 0.14, 0.038, 0.092, 0.092)
    m.box("steel", x - 0.117, y, 0.26, 0.045, 0.029, 0.385)
    m.box("steel", x - 0.117, y, 0.26, 0.045, 0.385, 0.029)
    m.cylinder("rust", x - 0.148, y, 0.26, 0.048, 0.04, steps=8, longitudinal=True)


def stencils(m, s, x, pitch, z, y):
    # Read from the platform. Leave the rib between the two number fields bare.
    relief(m, (-s * (x + pitch / 2), y, s * z), 0.89 * pitch, "light", side=s)
    sign(m, "series", s * (x - 0.49), y, s * z, 0.79, 0.431)
    sign(m, "unit", s * (x + 0.38), y, s * z, 0.55, 0.431)
    sign(m, "cargo", s * (x + 1.5 * pitch), y + 0.07, s * z, 0.69, 0.167)
    sign(m, "weight", s * (x + 1.5 * pitch), y - 0.095, s * z, 0.756, 0.143)


def gondola(m):
    # 12 panels per side. The two operating gates have separate bars and hinges.
    m.box("liner", 0, 1.114, 0, 12.67, 0.10, 2.68)
    for i in range(-5, 6):
        m.box("scuff", i * 1.05, 1.165, 0, 0.044, 0.013, 2.60)
    for s in SIDES:
        m.box("navy", 0, 1.025, s * 1.287, 12.87, 0.253, 0.122)
        m.box("panel", 0, 0.919, s * 1.302, 12.84, 0.064, 0.183)
        m.box("panel", 0, 1.78, s * 1.329, 12.6, 1.296, 0.066, lining="scuff")
        m.box("worn", 0, 2.414, s * 1.347, 12.792, 0.095, 0.18)
        m.box("lip", 0, 2.46, s * 1.391, 12.798, 0.016, 0.089)
        for i in range(-6, 7):
            x = i * 1.05
            m.box("navy", x, 1.747, s * 1.37, 0.158, 1.225, 0.056)
            m.box("enamel", x, 1.758, s * 1.407, 0.109, 1.214, 0.074)
            m.box("worn", x, 1.212, s * 1.408, 0.144, 0.139, 0.079)
            m.box("dust", x, 1.219, s * 1.45, 0.038, 0.044, 0.022)
        for k in SIDES:
            x = k * 4.2
            m.box("white", x, 1.032, s * 1.353, 0.319, 0.05, 0.018)
            # Side discharge gate and locking pins.
            x = k * 1.575
            m.box("liner", x, 1.568, s * 1.376, 0.886, 0.866, 0.033)
            m.box("panel", x, 1.565, s * 1.399, 0.794, 0.764, 0.024)
            for j in SIDES:
                m.box("iron", x + j * 0.264, 1.528, s * 1.425, 0.073, 0.799, 0.056)
                m.box("steel", x + j * 0.264, 1.214, s * 1.447, 0.171, 0.124, 0.055)
                m.box("rim", x + j * 0.264, 1.86, s * 1.46, 0.144, 0.052, 0.047)
            m.box("steel", x, 1.49, s * 1.453, 0.831, 0.061, 0.046)
            m.box("steel", x, 1.989, s * 1.426, 0.956, 0.088, 0.077)
        stencils(m, s, 3.15, 1.05, 1.366, 1.931)
        # Fluted end sheets and pressed corners.
        m.box("panel", s * 6.32, 1.781, 0, 0.085, 1.295, 2.634)
        m.box("worn", s * 6.324, 2.419, 0, 0.157, 0.098, 2.535)
        for j in range(4):
            y = 1.341 + 0.288 * j
            # Taper the stamped ribs back into the end sheet.
            sections = [
                [
                    (s * x, y + dy, z)
                    for x, dy in (
                        (6.36, -0.108),
                        (6.43, -0.045),
                        (6.43, 0.045),
                        (6.36, 0.108),
                    )
                ]
                for z in (-1.236, 1.236)
            ]
            m.join("enamel", *sections, reverse=s < 0)
            for side, section in zip(SIDES, sections, strict=True):
                m.face("panel", *section, reverse=side != s)
        for j in range(3):
            m.box("white", s * 5.776, 1.418 + 0.298 * j, s * 1.424, 0.461, 0.038, 0.054)
            for k in SIDES:
                m.box(
                    "steel",
                    s * 5.776 + k * 0.21,
                    1.418 + 0.298 * j,
                    s * 1.386,
                    0.045,
                    0.044,
                    0.09,
                )
    brake_end(m, -6.589, 1.85)


def discharge(m, x, s):
    # One side door and lip under each bay. The diagonal braces sit above
    # the lip, with small gussets protruding past the horizontal shaft.
    m.box("panel", x, 1.393, s * 1.405, 2.505, 0.441, 0.071)
    m.box("enamel", x, 2.34, s * 1.456, 0.084, 1.371, 0.086)
    for dx in (-0.954, -0.318, 0.318, 0.954):
        u = x + dx
        m.box("navy", u, 1.42, s * 1.467, 0.089, 0.455, 0.082, s * 0.186)
        # The triangular tip of the brace extends above the hinge.
        top = u + s * 0.093
        tips = [
            [(a, 1.624, s * 1.424), (a, 1.624, s * 1.52), (a, 1.792, s * 1.424)]
            for a in (top - 0.032, top + 0.032)
        ]
        m.join("navy", *tips, reverse=s > 0)
        for side, tip in zip(SIDES, tips, strict=True):
            m.face("iron", *tip, reverse=side == s)
    for k in SIDES:
        m.cylinder(
            "iron",
            x + k * 1.126,
            1.626,
            s * 1.478,
            0.071,
            0.108,
            steps=8,
            longitudinal=True,
        )
    # Folded deflector with a clear break between adjacent outlets.
    sections = [
        [
            (u, y, s * z)
            for y, z in ((1.198, 1.345), (1.198, 1.417), (0.976, 1.547), (0.956, 1.49))
        ]
        for u in (x - 1.205, x + 1.205)
    ]
    m.join("lip", *sections, reverse=s < 0)
    for side, section in zip(SIDES, sections, strict=True):
        m.face("steel", *section, reverse=side != s)
    m.box("navy", x, 0.964, s * 1.516, 2.418, 0.042, 0.063)


def hopper(m):
    # Four bays straddle a central ridge. The floors fall toward the side flaps.
    m.box("navy", 0, 1.113, 0, 11.97, 0.102, 2.753)
    for s in SIDES:
        m.box("panel", 0, 1.015, s * 1.345, 12.014, 0.206, 0.146)
        m.box("panel", 0, 2.345, s * 1.39, 10.48, 1.49, 0.084, lining="scuff")
        m.box("worn", 0, 3.074, s * 1.39, 10.56, 0.107, 0.177)
        m.box("lip", 0, 3.132, s * 1.436, 10.59, 0.016, 0.092)
        m.box("navy", 0, 1.605, s * 1.408, 10.53, 0.097, 0.127)
        m.box("iron", 0, 1.369, s * 1.332, 10.475, 0.403, 0.128)
        # Steel floor and wear strip above the centre sill.
        floor = [
            (-5.19, 1.182, s * 1.336),
            (5.19, 1.182, s * 1.336),
            (5.19, 1.935, 0),
            (-5.19, 1.935, 0),
        ]
        m.face("rim", *floor, reverse=s < 0)
        m.cylinder(
            "steel", 0, 1.626, s * 1.478, 0.045, 10.48, steps=8, longitudinal=True
        )
        for x in BAYS:
            discharge(m, x, s)
        stencils(m, s, 2.6, 1.3, 1.436, 2.526)
        # End walkway above the draft gear.
        m.box("worn", s * 5.591, 1.189, 0, 0.773, 0.086, 2.795)
        for k in SIDES:
            for x in (5.363, 5.948):
                m.box("white", s * x, 1.682, k * 1.351, 0.044, 0.976, 0.039)
            m.box("white", s * 5.65, 2.149, k * 1.351, 0.613, 0.046, 0.049)
            m.box("white", s * 5.948, 1.681, k * 0.43, 0.042, 0.95, 0.046)
            for h in (1.701, 2.149):
                m.box("rail", s * 5.948, h, k * 0.893, 0.038, 0.045, 0.94)
            m.box("navy", s * 5.269, 2.14, k * 0.584, 0.109, 1.81, 0.118)
        m.box("enamel", s * 5.236, 1.969, 0, 0.153, 0.938, 0.194)
        m.box("iron", s * 5.426, 1.39, 0, 0.418, 0.15, 0.144)
    m.box("liner", 0, 1.918, 0, 10.419, 0.077, 0.121)
    for j in range(-2, 3):
        x = j * 2.6
        m.box("panel", x, 2.108, 0, 0.089, 1.89, 2.719)
        m.box("worn", x, 3.061, 0, 0.159, 0.119, 2.666)
        for s in SIDES:
            m.box("navy", x, 2.34, s * 1.439, 0.165, 1.393, 0.053)
            m.box("worn", x, 2.338, s * 1.474, 0.109, 1.365, 0.074)
    brake_end(m, -5.528, 1.807)


def load(m, kind, percent):
    """One visible surface per IR threshold, no renderer or inventory overrides."""
    coal = kind == "coal"
    rng = Random(7315)
    for x in BAYS if coal else (0,):
        pile = Grid(16)
        half = 8 if coal else 40
        for i in range(-half, half):
            # Uneven peaks under successive loading points, tapered at the ends.
            dx = abs((i + 0.5) % 16 - 8)
            end = half - abs(i + 0.5)
            for j in range(-8, 8):
                outer = abs(j + 0.5)
                near = min(end, 8 - outer)
                noise = rng.choice((-1, 0, 0, 0, 1))
                paint = kind + rng.choice(("", "", "", "", "-", "+", "", "*"))
                if coal:
                    # Lower edge of the cell intersects the floor's uphill face.
                    bottom = int(31 - 1.5 * (outer + 0.5))
                    if percent == 1:
                        height = 28 - round(abs(i + 1) * 0.86) + noise
                    else:
                        height = 25 + round(0.22 * percent + near * 1.21) + noise
                else:
                    bottom = 18
                    if percent == 1:
                        height = 23 - round((abs(i + 8) + outer) * 0.7) + noise
                    else:
                        height = (
                            18 + round(0.2 * percent + min(near, 8 - dx) * 1.16) + noise
                        )
                if height > bottom:
                    pile.fill(paint, i, i + 1, bottom, height, j, j + 1)
        pile.export(
            m,
            f"CARGO_FILL_{percent}",
            (x, 0, 0),
            stretch=(2.43 if coal else 2.504, 1, 2.681 if coal else 2.58),
        )


def mineral_wagon(m, kind):
    if kind == "coal":
        hopper(m)
    else:
        gondola(m)
    for percent in (1, 25, 50, 75, 100):
        load(m, kind, percent)
