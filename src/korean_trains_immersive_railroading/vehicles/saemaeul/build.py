"""Build an independent, standard gauge IR passenger car in metres."""

from pathlib import Path

from korean_trains_immersive_railroading.geometry.mesh import Mesh
from korean_trains_immersive_railroading.ir.archive import BuiltVehicle

from .body import cabin, ends_and_roof, running_gear, sides
from .finish import atlas
from .layout import FLOOR, PIVOT

CAR = "saemaeul_1991"


def build(font: Path) -> BuiltVehicle:
    tiles, png = atlas(font)
    mesh = Mesh(tiles, CAR)
    sides(mesh)
    ends_and_roof(mesh)
    running_gear(mesh)
    cabin(mesh)
    definition = {
        "name": "새마을호 일반실 · Saemaeul-ho (1991)",
        "properties": {"weight_kg": 38000},
        "passenger": {
            "slots": 64,
            "center_x": 0,
            "center_y": FLOOR,
            "length": 20.21,
            "width": 0.63,
        },
        "pivot": {"front": PIVOT, "rear": -PIVOT},
    }
    return mesh, png, definition
