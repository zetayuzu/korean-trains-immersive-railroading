"""Build a four-car EMU with IR diesel controls at both ends."""

from pathlib import Path

from korean_trains_immersive_railroading.geometry.mesh import Mesh
from korean_trains_immersive_railroading.ir.archive import BuiltVehicle
from korean_trains_immersive_railroading.ir.itx import definition
from korean_trains_immersive_railroading.parts.itx import driving_desk

from .body import body
from .equipment import running_gear
from .finish import atlas
from .layout import Car
from .nose import desk_wings


def build(font: Path, c: Car) -> BuiltVehicle:
    tiles, png = atlas(font, c)
    m = Mesh(tiles, c.key)
    h = c.length / 2
    v = m.translated((-h, 0, 0))
    running_gear(v, c)
    body(v, c)
    if c.cab:
        desk_wings(v)
    widgets = driving_desk(v) if c.cab else None
    return (
        m,
        png,
        definition(m, c, "ITX-마음 05", "ITX-Maum", widgets, hp=1340, effort=80),
    )
