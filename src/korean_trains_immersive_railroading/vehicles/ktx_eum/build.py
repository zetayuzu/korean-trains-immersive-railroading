"""Build a six-car EMU with IR diesel controls at both ends."""

from pathlib import Path

from korean_trains_immersive_railroading.geometry.mesh import Mesh
from korean_trains_immersive_railroading.ir.archive import BuiltVehicle
from korean_trains_immersive_railroading.ir.multiple_unit import (
    passenger_area,
    traction,
)
from korean_trains_immersive_railroading.parts.cab import cab

from .body import body
from .cab import displays
from .equipment import running_gear
from .finish import atlas
from .layout import Car


def build(font: Path, c: Car) -> BuiltVehicle:
    tiles, png = atlas(font, c)
    m = Mesh(tiles, c.key)
    h = c.length / 2
    v = m.translated((-h, 0, 0))
    running_gear(v, c)
    body(v, c)
    start = 5.35 if c.cab else 2
    end = c.length - 2

    role = "우등실" if c.number == 1 else "일반실"
    props = {"weight_kg": c.mass_kg, "interior_light_level": 0.6}
    definition = {
        "name": f"KTX-이음 517 · {c.number}호차 {role}"
        + (" (IR 디젤)" if c.cab else ""),
        "properties": props,
        "pivot": {"front": h - c.pivots[0], "rear": h - c.pivots[1]},
        "couplers": {
            "front_offset": 0,
            "rear_offset": 0,
            "front_slack": 0,
            "rear_slack": 0,
        },
        "passenger": passenger_area(h, start, end, slots=c.slots, floor=1.42),
    }
    if c.cab:
        definition.update(
            era="diesel",
            works="KTX-Eum",
            widgets=cab(
                v.translated((0.36, -0.31, 0)), walkthrough=True, displays=displays
            ),
        )
        props.update(
            traction(
                power_hp=4075,
                tractive_effort_kn=113,
                max_speed_kmh=260,
            )
        )

    return m, png, definition
