"""Photographic and layout checks for the four-car Class 220000."""

from collections import defaultdict

from korean_trains_immersive_railroading.geometry.mesh import Mesh
from korean_trains_immersive_railroading.parts.itx_shell import (
    EAVES,
    WIDTH,
    panel,
    roof,
)
from korean_trains_immersive_railroading.vehicles.itx_maum.layout import CARS
from korean_trains_immersive_railroading.vehicles.itx_maum.nose import JOIN, shell
from tests.mesh import spans, triangles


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


def test_coupling_planes_and_bogie_centres():
    for car in CARS:
        assert round(car.length * 1000) == (24850 if car.cab else 23500)
        assert [round(x * 1000) for x in car.pivots] == (
            [5150, 21050] if car.cab else [3800, 19700]
        )


def test_cab_glazing_and_six_lenses_on_each_cheek():
    m = Mesh(defaultdict(lambda: (1, 1, 3, 3)), "cab")
    shell(m)

    def points(group):
        return {point for tri in triangles(m, group) for point in tri}

    panes = points("SHELL_2_ALPHA")
    for side, group in ((-1, 1), (1, 2)):
        assert any(z * side > 1.56 and 2.4 < x < 3.39 for x, y, z in panes)
        assert any(z * side > 1.50 and 3.6 < x < 4.1 for x, y, z in panes)
        lights = triangles(m, f"HEADLIGHT_{group}_0xFFF4DE")
        lenses = spans((min(z), max(z)) for _, _, z in (zip(*tri) for tri in lights))
        assert len(lenses) == 6 and all(side * a > 0 for a, _ in lenses)
    assert points("HEADLIGHT_3_0xFFF4DE")
    assert min(y for _, y, z in panes if abs(z) < 1.2) == 2.085
    assert max(y for _, y, z in panes if abs(z) < 1.2) == 3.18


def test_cab_and_roof_share_the_same_curved_section():
    cab = Mesh(defaultdict(lambda: (1, 1, 3, 3)), "cab")
    body = Mesh(cab.tiles, "body")
    shell(cab)
    roof(body, JOIN, 24.6, cab=True)

    def section(m):
        return {
            (y, z)
            for x, y, z in m.vertices
            if x == JOIN and y >= EAVES and abs(z) >= 1.2
        }

    assert section(body) == section(cab)
    assert any(EAVES < y < 3.75 and 1.2 < z < WIDTH for y, z in section(body))


def test_exterior_and_lining_do_not_share_a_plane():
    m = Mesh(defaultdict(lambda: (1, 1, 3, 3)), "wall")
    for s in (-1, 1):
        panel(m, "scarlet", s, (5, 6, 2, WIDTH), (5, 6, 3, WIDTH))
        depths = {s * z for x, y, z in m.vertices if s * z > 0}
        assert len(depths) == 2
        assert max(depths) == WIDTH
