"""Catch tonne/kg mix-ups even if the builder and reader agree."""

from zipfile import ZipFile

import pytest

from korean_trains_immersive_railroading.fleet import select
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


@pytest.mark.parametrize(
    "car", [EUM[0], ITX[1], YOUTH[3], MAUM[0]], ids=lambda c: c.key
)
def test_reject_tonnes_in_kg_field(car, tmp_path):
    (vehicle,) = select(car.key)
    wrong = {"properties": {"weight_kg": car.mass_kg / 1000}}
    with (
        ZipFile(tmp_path / "stock.zip", "w") as archive,
        pytest.raises(AssertionError, match=car.key),
    ):
        vehicle.check(archive, {car.key: ("", wrong)})
