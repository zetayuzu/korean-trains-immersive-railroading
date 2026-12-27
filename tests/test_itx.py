import unittest
from collections import defaultdict
from unittest.mock import patch

from korean_trains_immersive_railroading.geometry.mesh import Mesh
from korean_trains_immersive_railroading.parts.itx_shell import DEPTH, ROOF, WIDTH
from korean_trains_immersive_railroading.vehicles.itx_saemaeul.body import side
from korean_trains_immersive_railroading.vehicles.itx_saemaeul.layout import CARS
from korean_trains_immersive_railroading.vehicles.itx_saemaeul.nose import JOIN, nose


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

    def test_glazing_and_livery_on_both_sides(self):
        for c in CARS:
            for s in (-1, 1):
                mesh = Mesh({}, c.key)
                start = JOIN if c.cab else 0.25
                end = c.length - 0.25
                faces = defaultdict(list)

                def capture(paint, *points, faces=faces, **kwargs):
                    faces[paint].extend(points)

                with patch.object(mesh, "face", side_effect=capture):
                    side(mesh, c, s, start, end)
                self.assertEqual({abs(z) for x, y, z in faces["rose"]}, {WIDTH - DEPTH})
                self.assertEqual({abs(z) for x, y, z in faces["sand"]}, {WIDTH - DEPTH})
                self.assertEqual(
                    {abs(z) for x, y, z in faces["smoke"]}, {WIDTH - DEPTH}
                )
                self.assertTrue(
                    all(abs(x - c.door) < 0.235 for x, y, z in faces["smoke"])
                )
                self.assertTrue(
                    all(abs(x - c.door) < 0.5161 for x, y, z in faces["rose"])
                )
                self.assertEqual(
                    len({x for x, y, z in faces["pane"] if y == 2.43}),
                    len(list(c.windows(s))),
                )
                self.assertEqual(min(x for x, y, z in faces["band"]), start)
                if c.cab:
                    self.assertGreater(min(x for x, y, z in faces["chalk"]), 6.6)
                    self.assertEqual(sum(w > 1 for _, w in c.windows(s)), 7)
                else:
                    self.assertLess(max(x for x, y, z in faces["pane"]), end - 1.76)
                high = c.number in (1, 3, 6)
                self.assertTrue(faces["led"])
                self.assertTrue(all((y > 2) == high for x, y, z in faces["led"]))
                if high:
                    for x, y, z in faces["led"]:
                        self.assertTrue(
                            all(abs(x - cx) > width / 2 for cx, width in c.windows(s))
                        )

    def test_continuous_roof_and_two_headlights(self):
        mesh = Mesh(defaultdict(lambda: (1, 1, 3, 3)), "cab")
        nose(mesh)
        for s, i in ((-1, 1), (1, 2)):
            for y, w in ROOF:
                self.assertIn((JOIN, round(y, 5), s * round(w, 5)), mesh.vertices)
            self.assertTrue(mesh.faces[f"HEADLIGHT_{i}_0xFFF4DE"])
        self.assertTrue(mesh.faces["SHELL_2_ALPHA"])
