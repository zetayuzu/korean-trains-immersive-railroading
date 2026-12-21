"""Assemble Korean IR tank and freight cars."""

from pathlib import Path

from korean_trains_immersive_railroading.geometry.mesh import Mesh
from korean_trains_immersive_railroading.ir.archive import BuiltVehicle

from .container import containers
from .finish import atlas
from .frame import frame
from .layout import Wagon
from .mineral import mineral_wagon
from .tank import tank


def build(font: Path, car: Wagon) -> BuiltVehicle:
    tiles, png = atlas(font, car)
    m = Mesh(tiles, car.key)
    frame(m, car)
    m.group = "SHELL_1"
    if car.boxes:
        m.box("rust", 0, 1.137, 0, 1.26, 0.078, 1.886)
        containers(m, car)
    elif car.mineral:
        mineral_wagon(m, car.mineral)
    else:
        tank(m, car.kind == "freight")
    d = {
        "name": car.name,
        "properties": {"weight_kg": car.mass_kg},
        "pivot": {"front": car.pivot, "rear": -car.pivot},
        "couplers": {"front_offset": 0, "rear_offset": 0},
        "passenger": {
            "slots": 0,
            "center_x": 0,
            "center_y": 1.18,
            "length": 0,
            "width": 0,
        },
    }
    if car.slots:
        d["freight"] = {
            "slots": car.slots,
            "width": 12 if car.mineral else 9,
            "cargo": ["all"],
        }
        d["show_current_load_only"] = bool(car.mineral)
    else:
        d["tank"] = {"capacity_l": 54000}
    return m, png, d
