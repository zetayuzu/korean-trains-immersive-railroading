import unittest
from collections import defaultdict
from pathlib import Path
from unittest.mock import patch

from korean_trains_immersive_railroading.vehicles.freight.build import build
from korean_trains_immersive_railroading.vehicles.freight.layout import CARS


def cargo_levels(car):
    tiles = defaultdict(lambda: (0, 0, 4, 4))
    with patch(
        "korean_trains_immersive_railroading.vehicles.freight.build.atlas",
        return_value=(tiles, b""),
    ):
        mesh, _, _ = build(Path(), car)
    obj = mesh.export()
    return sorted(
        int(row.split("_")[-1])
        for row in obj.splitlines()
        if row.startswith("g CARGO_FILL_")
    )


class Freight(unittest.TestCase):
    def test_container_indicators_at_slot_boundaries(self):
        for car in CARS:
            if not car.boxes:
                continue
            levels = cargo_levels(car)
            for used in (0, 1, 27, 28, 54):
                shown = [pct for pct in levels if pct <= 100 * used // car.slots]
                self.assertEqual(len(shown), min(len(car.boxes), (used + 26) // 27))

    def test_mineral_load_stages(self):
        for car in CARS:
            if not car.mineral:
                continue
            levels = cargo_levels(car)
            boundaries = [
                next(i for i in range(car.slots + 1) if i * 100 // car.slots >= pct)
                for pct in levels
            ]
            self.assertEqual(boundaries, [1, 18, 36, 54, 72])
