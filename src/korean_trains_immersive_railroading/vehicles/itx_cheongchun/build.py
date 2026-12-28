"""Build an eight-car set with IR diesel controls at both ends."""

from pathlib import Path

from korean_trains_immersive_railroading.geometry.mesh import Mesh
from korean_trains_immersive_railroading.ir.archive import BuiltVehicle
from korean_trains_immersive_railroading.ir.multiple_unit import (
    passenger_area,
    traction,
)
from korean_trains_immersive_railroading.parts.cab import cab
from korean_trains_immersive_railroading.parts.itx import desk_wings

from .body import body, gear
from .desk import displays
from .finish import atlas
from .layout import FLOOR, HIGH, Car


def build(font: Path, c: Car) -> BuiltVehicle:
    tiles, png = atlas(font, c)
    m = Mesh(tiles, c.key)
    h = c.length / 2
    v = m.translated((-h, 0, 0))
    gear(v, c)
    body(v, c)
    start = 2.62 if c.cab else 6.84 if c.bilevel else 1.2
    end = c.length - (6.84 if c.bilevel else 1.2)

    props = {"weight_kg": c.mass_kg, "interior_light_level": 0.6}
    definition = {
        "name": f"ITX-청춘 06 · {c.number}호차" + (" (IR 디젤)" if c.cab else ""),
        "properties": props,
        "pivot": {"front": h - c.pivots[0], "rear": h - c.pivots[1]},
        "couplers": {
            "front_offset": round(h + min(m.vertices)[0], 6),
            "rear_offset": 0,
        },
        "passenger": passenger_area(
            h,
            start,
            end,
            slots=c.regular + c.tip_up,
            floor=HIGH if c.bilevel else FLOOR,
        ),
    }
    if c.cab:
        desk_wings(v.translated((-1.65, 0, 0)))
        definition.update(
            era="diesel",
            works="ITX-Cheongchun",
            widgets=cab(
                v.translated((-2.39, -0.53, 0)), compact=True, displays=displays
            ),
        )
        props.update(
            traction(
                power_hp=2682,
                tractive_effort_kn=100,
                max_speed_kmh=180,
            )
        )

    return m, png, definition
