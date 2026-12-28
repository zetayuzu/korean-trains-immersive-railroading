"""Build the DL7315 with functioning IR controls, in metres."""

import io
from pathlib import Path

from korean_trains_immersive_railroading.geometry.mesh import Mesh
from korean_trains_immersive_railroading.ir.archive import BuiltVehicle

from .body import body
from .bogie import bogie, wheelset
from .cab import cab, cab_fittings
from .finish import SIZE, atlas
from .frame import frame_and_tank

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
            wheelset(m.translated((x, 0.508, 0)))


def build(font: Path) -> BuiltVehicle:
    img, tiles = atlas(font)
    m = Mesh(tiles, STOCK, SIZE)
    body(m)
    frame_and_tank(m)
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
