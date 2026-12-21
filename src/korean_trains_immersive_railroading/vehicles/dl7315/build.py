"""Build the voxel DL7315 with functioning IR controls, in metres."""

import io
import math
from pathlib import Path

from korean_trains_immersive_railroading.geometry.mesh import SIDES, Mesh
from korean_trains_immersive_railroading.ir.archive import BuiltVehicle

from .body import (
    body,
    bogie,
    cab_fittings,
    control_stand,
)
from .finish import SIZE, atlas

STOCK = "kr_dl7315"
# Table 4.3, dimensions in metres.
PIVOTS = {"FRONT": 6.2485, "REAR": -6.2485}
AXLE_SPACING = 3.708 / 2


def gear(m):
    for end, mid in PIVOTS.items():
        bogie(m, end, -mid, AXLE_SPACING)
        for i in range(3):
            m.group = f"BOGEY_{end}_WHEEL_{i + 1}"
            x = -mid + (i - 1) * AXLE_SPACING
            m.cylinder("iron", x, 0.508, 0, 0.107, 2.04)
            for s in SIDES:
                m.cylinder("rim", x, 0.508, s * 0.757, 0.508, 0.146, steps=32)
                m.cylinder("dark", x, 0.508, s * 0.837, 0.442, 0.026, steps=32)
                m.cylinder("steel", x, 0.508, s * 0.865, 0.191, 0.072)


DESK_ORIGIN = (0, 0, 0.145)


def widget(cfg, name, pivot, axis, angle):
    pivot = tuple(v + offset for v, offset in zip(pivot, DESK_ORIGIN))
    if name == "INDEPENDENT_BRAKE_1":
        name = "(INDEPENDENT|IND)_BRAKE_1"
    cfg[name] = {
        "ROT": {
            "POINT": dict(zip("XYZ", pivot)),
            "AXIS": dict(zip("XYZ", axis)),
            "DEGREES": angle,
        }
    }


def cab(m):
    cfg = {}
    m.group = "CAB_INTERIOR_1"
    for s in SIDES:
        m.cylinder("iron", -7.615, 1.94, s * 1.074, 0.082, 0.436, True)
        m.box("seat", -7.614, 2.204, s * 1.074, 0.46, 0.122, 0.491)
        m.box("seat", -7.397, 2.508, s * 1.074, 0.112, 0.65, 0.47, 0.085)
    # Keep the whole console, its hit targets and rotation centres aligned.
    m = m.translated(DESK_ORIGIN)
    control_stand(m)
    # Speed dial and moving needle face the engineer along +X.
    x, y, z = -8.636, 3.337, -0.858

    def ring(a, r):
        return x, y + r * math.cos(a), z - r * math.sin(a)

    for i in range(48):
        arc = [math.tau * k / 48 for k in (i, i + 1)]
        m.face(
            "dial",
            (x, y, z),
            *(ring(a, 0.093) for a in arc),
            pixels=[(879, 96)]
            + [(879 + 58 * math.sin(a), 96 - 58 * math.cos(a)) for a in arc],
        )
    m.group = "GAUGE_SPEED_1"

    def pointer(a, r):
        return x + 0.005, *ring(math.radians(a), r)[1:]

    m.face("red", pointer(-220, 0.006), pointer(-40, 0.006), pointer(-130, 0.083))
    m.box("black", x + 0.007, y, z, 0.008, 0.012, 0.012)
    widget(cfg, m.group, (x, y, z), (-1, 0, 0), 260)
    # Horizontal levers on the control stand to the left of the engineer.
    for tag, title, x, y, z, angle, reach, col in [
        ("THROTTLE_1", "가감간", -8.61, 2.54, -0.791, -52, 0.258, "black"),
        ("REVERSER_1", "역전기", -8.61, 2.31, -0.771, -47, 0.236, "gold"),
        ("TRAIN_BRAKE_1", "자동제동", -7.991, 2.818, -0.548, 76, 0.291, "red"),
        ("INDEPENDENT_BRAKE_1", "단독제동", -8.046, 2.574, -0.598, 59, 0.25, "black"),
    ]:
        m.group = "CAB_INTERIOR_1"
        if tag in ("THROTTLE_1", "REVERSER_1"):
            m.box("dark", x, y, z + 0.086, 0.292, 0.208, 0.191)
            m.box("black", x, y, z - 0.013, 0.268, 0.064, 0.021)
            for i in range(9 if tag == "THROTTLE_1" else 3):
                dx = (i - 4) * 0.029 if tag == "THROTTLE_1" else (i - 1) * 0.116
                m.box("nickel", x + dx, y - 0.054, z - 0.016, 0.009, 0.031, 0.018)
        m.cylinder("black", x, y - 0.068, z, 0.102, 0.081, True)
        # Clear the lever throw.
        u = x + {"역전기": 0.22, "단독제동": 0.197, "자동제동": 0.042}.get(title, 0)
        v = y + 0.101
        w = z - (0.183 if tag == "TRAIN_BRAKE_1" else 0.098)
        if tag == "INDEPENDENT_BRAKE_1":
            w = -0.773
            v = 2.642
        m.box("iron", u, v, w + 0.08, 0.203, 0.066, 0.159)
        m.box("graphite", u, v - 0.067, w + 0.113, 0.059, 0.102, 0.092)
        m.face(
            title,
            (u - 0.096, v - 0.027, w),
            (u + 0.096, v - 0.027, w),
            (u + 0.096, v + 0.027, w),
            (u - 0.096, v + 0.027, w),
            flip=True,
        )
        m.group = tag
        m.cylinder("iron", x, y, z, 0.057, 0.066, True, 10)
        m.cylinder("steel", x, y + 0.038, z, 0.031, 0.025, True, 8)
        m.box("steel", x, y, z - reach / 2, 0.039, 0.044, reach)
        m.cylinder(col, x, y + 0.03, z - reach, 0.045, 0.115, True, 12)
        m.cylinder("slate", x, y - 0.026, z - reach, 0.046, 0.017, True, 12)
        m.cylinder(col, x, y + 0.085, z - reach, 0.038, 0.014, True, 12)
        widget(cfg, tag, (x, y, z), (0, 1, 0), angle)
    for i, (tag, title, color) in enumerate(
        [
            ("ENGINE_START_1_TOGGLE", "기관시동", "green"),
            ("HORN_CONTROL_1_PRESS", "기적", "gold"),
            ("BELL_CONTROL_1_TOGGLE", "종", "red"),
        ]
    ):
        x = -8.80 + 0.14 * i
        m.group = "CAB_INTERIOR_1"
        m.box("dark", x, 2.97, -0.799, 0.14, 0.166, 0.216)
        m.box("steel", x, 3.007, -0.914, 0.088, 0.081, 0.021)
        m.face(
            title,
            (x - 0.065, 2.90, -0.912),
            (x + 0.065, 2.90, -0.912),
            (x + 0.065, 2.95, -0.912),
            (x - 0.065, 2.95, -0.912),
            flip=True,
        )
        m.group = tag + "_TL_0.022_Z"
        m.cylinder(color, x, 3.007, -0.941, 0.031, 0.053)
    return cfg


def build(font: Path) -> BuiltVehicle:
    img, tiles = atlas(font)
    m = Mesh(tiles, STOCK, SIZE)
    body(m)
    gear(m)
    cab_fittings(m)
    cfg = cab(m)
    definition = {
        "era": "diesel",
        "name": "디젤전기기관차 7315호 · GT26CW-2",
        "works": "Hyundai",
        "passenger": {
            "slots": 2,
            "center_x": 7.60,
            "center_y": 1.81,
            "length": 0.52,
            "width": 2.46,
        },
        "pivot": {"front": PIVOTS["FRONT"], "rear": PIVOTS["REAR"]},
        "properties": {
            "weight_kg": 124000,
            "power_hp": 3000,
            "tractive_effort_kn": 330,
            "max_speed_kmh": 150,
            "fuel_capacity_l": 9800,
            "fuel_efficiency_%": 90,
            "throttle_notches": 8,
            "multi_unit_capable": True,
            "linear_brake_control": True,
            "independent_brake": True,
        },
        "widgets": cfg,
    }
    png = io.BytesIO()
    img.save(png, format="PNG")
    return m, png.getvalue(), definition
