"""Verify the exported consist, including bogie ownership and drive controls."""

from zipfile import ZipFile

from korean_trains_immersive_railroading.ir.archive import Fleet
from korean_trains_immersive_railroading.ir.check import check_name
from korean_trains_immersive_railroading.ir.itx import check_car

from .finish import COLORS
from .layout import CARS


def check(archive: ZipFile, fleet: Fleet) -> None:
    assert sum(c.slots for c in CARS) == 376
    assert sum(k == "chair" for c in CARS for _, _, k in c.places()) == 372
    assert abs(sum(c.length for c in CARS) - 143.01) < 1e-6
    for c in CARS:
        if c.key not in fleet:
            continue
        _, d = fleet[c.key]
        check_name(d["name"], "ITX-새마을 07", f"{c.number}호차")
        check_car(archive, d, c, COLORS, collector=c.number in (2, 5))
