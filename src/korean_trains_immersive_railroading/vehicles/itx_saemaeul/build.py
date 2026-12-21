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
    start = 4.25 if c.cab else 2
    end = c.length - 2

    props = {"weight_kg": c.mass_kg, "interior_light_level": 0.6}
    definition = {
        "name": f"ITX-새마을 07 · {c.number}호차" + (" (IR 디젤)" if c.cab else ""),
        "properties": props,
        "pivot": {"front": h - c.pivots[0], "rear": h - c.pivots[1]},
        "couplers": {
            # Keep the hatch hardware outside the nominal coupling plane.
            "front_offset": round(h + min(m.vertices)[0], 6),
            "rear_offset": 0,
            "front_slack": 0,
            "rear_slack": 0,
        },
        "passenger": passenger_area(h, start, end, slots=c.slots, floor=1.20),
    }
    if c.cab:
        definition.update(
            era="diesel",
            works="ITX-Saemaeul",
            widgets=cab(
                v.translated((-0.74, -0.53, 0)), walkthrough=True, compact=True
            ),
        )
        props.update(
            traction(
                power_hp=2000,
                tractive_effort_kn=100,
                max_speed_kmh=150,
            )
        )

    return m, png, definition
