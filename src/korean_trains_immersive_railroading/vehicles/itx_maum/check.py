"""Verify the exported consist, including bogie ownership and drive controls."""

from zipfile import ZipFile

from korean_trains_immersive_railroading.ir.archive import Fleet
from korean_trains_immersive_railroading.ir.check import check_name
from korean_trains_immersive_railroading.ir.itx import check_car

from .finish import COLORS
from .layout import CARS


def check(archive: ZipFile, fleet: Fleet) -> None:
    assert sum(c.slots for c in CARS) == 264
    assert sum(k == "chair" for c in CARS for _, _, k in c.places()) == 260
    assert abs(sum(c.length for c in CARS) - 96.7) < 1e-6
    for c in CARS:
        if c.key not in fleet:
            continue
        definition = fleet[c.key][1]
        check_name(definition["name"], "ITX-마음 05", f"{c.number}호차")
        groups = check_car(archive, definition, c, COLORS, collector=not c.cab)
        assert definition["passenger"]["slots"] == (56, 74, 72, 62)[c.number - 1]
        if c.cab:
            assert groups["HEADLIGHT_3_0xFFF4DE"]
            assert definition["properties"]["power_hp"] == 1340
            assert definition["properties"]["max_speed_kmh"] == 150
