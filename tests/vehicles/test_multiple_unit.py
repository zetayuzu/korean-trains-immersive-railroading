"""Catch tonne/kg mix-ups even if the builder and reader agree."""

import pytest

from korean_trains_immersive_railroading.vehicles.itx_cheongchun.layout import (
    CARS as YOUTH,
)
from korean_trains_immersive_railroading.vehicles.itx_maum.layout import CARS as MAUM
from korean_trains_immersive_railroading.vehicles.itx_saemaeul.layout import CARS as ITX
from korean_trains_immersive_railroading.vehicles.ktx_eum.layout import CARS as EUM


@pytest.mark.parametrize(
    ("cars", "total_kg"),
    [(EUM, 318_000), (ITX, 270_500), (YOUTH, 360_000), (MAUM, 205_000)],
)
def test_consist_mass(cars, total_kg):
    assert sum(car.mass_kg for car in cars) == total_kg
