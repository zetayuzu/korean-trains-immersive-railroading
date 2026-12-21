import unittest
from unittest.mock import Mock, patch

from korean_trains_immersive_railroading.geometry.mesh import Mesh
from korean_trains_immersive_railroading.geometry.voxel import Grid
from korean_trains_immersive_railroading.vehicles.itx_saemaeul.body import (
    flank,
    opening,
)
from korean_trains_immersive_railroading.vehicles.itx_saemaeul.layout import CARS
from korean_trains_immersive_railroading.vehicles.itx_saemaeul.nose import JOIN, N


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

    def surface(self, door, s):
        # Inspect the merged paint layers, independently of camera and lighting.
        car = CARS[0]
        x, w = (car.door, 0.46) if door else next(car.windows(s))
        with (
            patch.object(Grid, "export", autospec=True) as export,
            patch(
                "korean_trains_immersive_railroading.vehicles.itx_saemaeul.body.glass"
            ),
        ):
            margin = opening(Mock(), x, s, door, w, not door)
            return x - margin, export.call_args.args[0].cells

    def test_sash_meets_nose_without_stripe_across_logo(self):
        for s in (-1, 1):
            start, cells = self.surface(False, s)
            self.assertEqual(start, JOIN)
            z = 49 if s > 0 else -50
            for j in range(40, 55):
                band = [cells[i, j, z] for i in range(-35, 35)]
                self.assertTrue(all(p == "band" for p in band[:28]))
                self.assertIn("chalk", band)
            self.assertNotIn((0, 78, z), cells)
            self.assertEqual(cells[-35, 80, z], "band")
            self.assertEqual(cells[-35, 102, z], "scarlet")

    def test_door_light_and_inner_panel(self):
        for s in (-1, 1):
            _, cells = self.surface(True, s)
            outer, inner = (49, 45) if s > 0 else (-50, -46)
            self.assertEqual(cells[0, 48, inner], "rose")
            self.assertEqual(cells[0, 48, outer], "rib")
            self.assertEqual(cells[6, 65, outer], "gasket")
            self.assertNotIn((0, 65, outer), cells)
            self.assertNotIn((6, 77, outer), cells)
            self.assertIn((7, 77, outer), cells)

    def test_cream_walls_between_panes(self):
        for side in (-1, 1):
            mesh = Mesh({}, "itx")
            with patch.object(mesh, "face") as draw:
                flank(mesh, side, 3.5, 3.75)
            skins = {True: set(), False: set()}
            for call in draw.call_args_list:
                paint, *points = call.args
                if len({p[2] for p in points}) == 1:
                    skins[abs(points[0][2]) < 1.5].add(paint)
            self.assertEqual(skins[True], {"sand"})
            self.assertTrue({"scarlet", "band", "stripe", "rib"} <= skins[False])

    def test_logo_clearance(self):
        for c in CARS:
            for s in (-1, 1):
                panes = list(c.windows(s))
                if c.cab:
                    self.assertAlmostEqual(panes[0][0] - 35 / N, JOIN)
                    self.assertEqual(sum(w > 1 for _, w in panes), 7)
                else:
                    last, width = panes[-1]
                    self.assertLess(last + width / 2, c.length - 0.25 - 0.958 - 0.802)
