"""Photographic and layout checks for the four-car Class 220000."""

from unittest.mock import Mock, patch

from korean_trains_immersive_railroading.geometry.voxel import Grid
from korean_trains_immersive_railroading.vehicles.itx_maum.layout import CARS
from korean_trains_immersive_railroading.vehicles.itx_maum.nose import shell


def test_seat_map():
    assert [c.cab for c in CARS] == [True, False, False, True]
    assert [len(c.windows()) for c in CARS] == [7, 9, 9, 8]
    assert [c.seat_x(1) < c.seat_x(2) for c in CARS] == [True, True, True, False]
    assert [
        {
            f"{row}{letter}": kind
            for row, letter, kind in car.places()
            if kind != "chair"
        }
        for car in CARS
    ] == [
        {"14A": "wheel", "14C": "wheel", "14D": "wheel", "15A": "power"},
        {"1C": "rack", "1D": "rack"},
        {},
        {"16A": "rack", "16B": "rack"},
    ]


def test_quarter_lights_and_six_lenses_on_each_cheek():
    with patch.object(Grid, "export", autospec=True) as export:
        shell(Mock())
    skin, left, right, upper = [call.args[0].cells for call in export.call_args_list]
    for k in (-50, 49):
        assert (100, 82, k) not in skin
        assert skin[100, 77, k] == "gasket"
        assert skin[100, 59, k] == "chalk"
        assert all(skin[104, y, k] == "chalk" for y in range(54, 61))
    for lights in left, right:
        columns = {z for x, y, z in lights}
        assert sum(z - 1 not in columns for z in columns) == 6
    assert upper
