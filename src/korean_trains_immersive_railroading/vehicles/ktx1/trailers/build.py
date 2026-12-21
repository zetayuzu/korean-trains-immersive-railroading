"""Stepped KTX-I passenger bodies. Local -X always faces the powered end."""

from pathlib import Path

from korean_trains_immersive_railroading.geometry.mesh import Mesh
from korean_trains_immersive_railroading.ir.archive import BuiltVehicle

from .body import body, cabin, frame
from .finish import atlas
from .layout import Coach


def build(font: Path, key: str, c: Coach) -> BuiltVehicle:
    colors, png = atlas(font, c)
    m = Mesh(colors, key)
    frame(m, c)
    door, end = body(m, c)
    cabin(m, c, door, end)
    # IR measures from the entire mesh, including wheels overhanging the body.
    # Centre the coupler on the articulation regardless of that overhang.
    lo, hi = min(m.vertices)[0], max(m.vertices)[0]
    a = door + 1.26
    b = end - (1.12 if c.end_window else 1.9)
    return (
        m,
        png,
        {
            "name": "KTX-Ⅰ 042 · " + c.name,
            "properties": {
                "weight_kg": 47000 if c.motor else 29000,
                "interior_light_level": 0.6,
            },
            "pivot": {"front": c.front, "rear": -c.half},
            "couplers": {
                "front_offset": round(c.half + lo, 6),
                "rear_offset": round(c.half - hi, 6),
                "front_slack": 0,
                "rear_slack": 0,
            },
            "passenger": {
                "slots": c.seats,
                "center_x": -(a + b) / 2,
                "center_y": 1.17,
                "length": (b - a) / 2,
                "width": 0.13 if c.first else 0.24,
            },
        },
    )
