"""Early Design Limit Mugunghwa coach in modern red/blue livery, metres."""

from pathlib import Path

from korean_trains_immersive_railroading.geometry.mesh import Mesh
from korean_trains_immersive_railroading.ir.archive import BuiltVehicle

from .body import shell, sides
from .bogie import bogies
from .finish import atlas
from .interior import cabin
from .layout import FLOOR, PIVOT

CAR = "kr_mugunghwa_limit"


def build(font: Path) -> BuiltVehicle:
    tiles, png = atlas(font)
    m = Mesh(tiles, CAR)
    sides(m)
    shell(m)
    bogies(m)
    cabin(m)
    definition = {
        "name": "무궁화호 리미트 일반실 · Mugunghwa (2000)",
        "properties": {"weight_kg": 40000},
        "passenger": {
            "slots": 72,
            "center_x": 0,
            "center_y": FLOOR,
            "length": 20.21,
            "width": 0.4,
        },
        "pivot": {"front": PIVOT, "rear": -PIVOT},
    }
    return m, png, definition
