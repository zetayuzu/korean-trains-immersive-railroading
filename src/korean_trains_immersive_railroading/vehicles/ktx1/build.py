"""KTX-I 042. Single power car for IR 1.11.0."""

from pathlib import Path

from korean_trains_immersive_railroading.geometry.mesh import Mesh
from korean_trains_immersive_railroading.ir.archive import BuiltVehicle
from korean_trains_immersive_railroading.parts.cab import DRIVER, FLOOR, cab
from korean_trains_immersive_railroading.parts.pantograph import pantograph

from .body import HALF, PIVOTS, roof_seams, shell, trucks
from .desk import console
from .finish import atlas

CAR = "kr_ktx1_pc"


def build(font: Path) -> BuiltVehicle:
    tiles, png = atlas(font)
    m = Mesh(tiles, CAR)
    vehicle = m.translated((-HALF, 0, 0))
    shell(vehicle)
    trucks(vehicle)
    pantograph(vehicle)
    roof_seams(vehicle)
    widgets = cab(vehicle, displays=console)
    definition = {
        "era": "diesel",
        "name": "KTX-Ⅰ 042 · 동력차 (IR 디젤)",
        "works": "KTX-I",
        "passenger": {
            "slots": 2,
            "center_x": HALF - DRIVER,
            "center_y": FLOOR,
            "length": 0.24,
            "width": 0.86,
        },
        "pivot": {"front": HALF - PIVOTS[0], "rear": HALF - PIVOTS[1]},
        "properties": {
            "weight_kg": 66000,
            "power_hp": 6061,
            "tractive_effort_kn": 127,
            "max_speed_kmh": 300,
            "fuel_capacity_l": 2000,
            "fuel_efficiency_%": 90,
            "throttle_notches": 16,
            "multi_unit_capable": True,
            "linear_brake_control": True,
            "independent_brake": False,
        },
        "widgets": widgets,
    }
    return m, png, definition
