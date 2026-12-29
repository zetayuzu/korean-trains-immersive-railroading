import unittest
from collections import defaultdict

import pytest

from korean_trains_immersive_railroading.geometry.mesh import Mesh
from korean_trains_immersive_railroading.parts.itx_shell import DEPTH, ROOF, WIDTH
from korean_trains_immersive_railroading.vehicles.itx_saemaeul.body import side
from korean_trains_immersive_railroading.vehicles.itx_saemaeul.layout import CARS
from korean_trains_immersive_railroading.vehicles.itx_saemaeul.nose import JOIN, nose
from tests.mesh import by_paint, painted_mesh, spans


class TestItx(unittest.TestCase):
    def test_car_order_and_racks(self):
        cars = sorted(CARS, key=lambda c: c.number)
        self.assertEqual(
            [c.serial for c in cars], [210709, 210755, 210704, 210753, 210752, 210701]
        )
        self.assertEqual([c.slots for c in cars], [58, 74, 50, 62, 74, 58])
        self.assertEqual([c.number for c in cars if c.cab], [1, 6])
        self.assertEqual(
            {(r, l): k for r, l, k in cars[2].places() if k != "chair"},
            {
                (1, "A"): "power",
                (2, "D"): "power",
                (2, "A"): "wheel",
                (3, "D"): "wheel",
            },
        )
        self.assertEqual(
            [c.seat_x(1) < c.seat_x(2) for c in cars], [True] * 5 + [False]
        )

    def test_continuous_roof_and_two_headlights(self):
        mesh = Mesh(defaultdict(lambda: (1, 1, 3, 3)), "cab")
        nose(mesh)
        for s, i in ((-1, 1), (1, 2)):
            for y, w in ROOF:
                self.assertIn((JOIN, round(y, 5), s * round(w, 5)), mesh.vertices)
            self.assertTrue(mesh.faces[f"HEADLIGHT_{i}_0xFFF4DE"])
        self.assertTrue(mesh.faces["SHELL_2_ALPHA"])


@pytest.mark.parametrize("car", CARS, ids=lambda c: c.key)
@pytest.mark.parametrize("side_sign", [-1, 1])
def test_glazing_and_livery(car, side_sign):
    mesh = painted_mesh()
    start = JOIN if car.cab else 0.25
    end = car.length - 0.25
    side(mesh, car, side_sign, start, end)
    paint = by_paint(mesh)

    def points(material):
        assert paint[material], material
        return {v for tri in paint[material] for v in tri}

    for material in ("rose", "sand", "smoke"):
        assert {side_sign * z for _, _, z in points(material)} == {WIDTH - DEPTH}
    assert all(abs(x - car.door) < 0.235 for x, _, _ in points("smoke"))
    assert all(abs(x - car.door) < 0.5161 for x, _, _ in points("rose"))
    assert min(x for x, _, _ in points("band")) == start
    windows = spans(
        (min(x), max(x)) for x, _, _ in (zip(*tri) for tri in paint["pane"])
    )
    assert [(a + b) / 2 for a, b in windows] == pytest.approx(
        [x for x, _ in car.windows(side_sign)]
    )
    if car.cab:
        assert min(x for x, _, _ in points("chalk")) > 6.6
        assert sum(b - a > 1 for a, b in windows) == 7
    else:
        assert windows[-1][1] < end - 1.76
    led = points("led")
    high = car.number in (1, 3, 6)
    assert all((y > 2) == high for _, y, _ in led)
    if high:
        xs = [x for x, _, _ in led]
        assert all(max(xs) < a or min(xs) > b for a, b in windows)
