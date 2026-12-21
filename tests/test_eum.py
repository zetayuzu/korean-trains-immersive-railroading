import itertools
import unittest
from collections import Counter
from unittest.mock import Mock, patch

from korean_trains_immersive_railroading.geometry.voxel import Grid
from korean_trains_immersive_railroading.vehicles.ktx_eum.layout import CARS, places
from korean_trains_immersive_railroading.vehicles.ktx_eum.nose import (
    BELT,
    JOIN,
    STRIPE,
    N,
    belt,
)
from korean_trains_immersive_railroading.vehicles.ktx_eum.openings import (
    DOOR_HALF,
    pane,
)


class TestEum(unittest.TestCase):
    def test_consist(self):
        cars = sorted(CARS, key=lambda c: c.number)
        self.assertEqual([c.slots for c in cars], [46, 78, 55, 74, 76, 52])
        self.assertEqual([c.number for c in cars if c.pan], [2, 5])
        self.assertEqual(sum(c.length for c in cars), 150.5)
        for c in cars:
            self.assertEqual(len(c.doors), 1)
            for x in c.windows:
                self.assertGreater(min(abs(door - x) for door in c.doors), 1.35)
            self.assertEqual(len(c.windows), c.rows)

    def test_accessible_spaces(self):
        seats = Counter(kind for car in CARS for _, _, kind in places(car))
        self.assertEqual(seats["chair"], 376)
        spaces = {
            (row, seat): kind
            for c in CARS
            if c.number == 3
            for row, seat, kind in places(c)
            if kind in ("power", "wheel")
        }
        self.assertEqual(
            spaces,
            {
                (1, "D"): "power",
                (2, "A"): "power",
                (2, "D"): "wheel",
                (3, "A"): "wheel",
                (3, "B"): "wheel",
            },
        )

    def test_cab_belt_joins_saloon(self):
        # From the rear edge of the quarter light to the body joint.
        samples = [belt(i / N) for i in range(round(5.3 * N), JOIN * N + 1)]
        self.assertEqual({top for _, top in samples}, {STRIPE})
        sill = [round(low * N) for low, _ in samples]
        self.assertGreater(sill[0], sill[-1])
        self.assertEqual(sill[-1], BELT * N)
        self.assertTrue(all(a - b in (0, 1) for a, b in itertools.pairwise(sill)))

    def test_passenger_door_has_two_rounded_ends(self):
        for side in (-1, 1):
            with patch.object(Grid, "export", autospec=True) as export:
                pane(Mock(), side, 0, 2 * DOOR_HALF, door=True)
            cells = export.call_args.args[0].cells
            # Measure the through-hole, including both faces of the metal.
            blocked = {(x, y) for x, y, _ in cells}
            for direction in (-1, 1):
                widths = [
                    sum((x, direction * y) not in blocked for x in range(-17, 17))
                    for y in range(14)
                ]
                self.assertEqual(widths[:5], [16] * 5)
                self.assertEqual(widths[-2:], [6, 0])
                self.assertEqual(widths, sorted(widths, reverse=True))
                self.assertGreaterEqual(len(set(widths)), 5)
