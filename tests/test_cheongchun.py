import unittest
from collections import Counter
from unittest.mock import patch

from korean_trains_immersive_railroading.geometry.mesh import Mesh
from korean_trains_immersive_railroading.vehicles.itx_cheongchun.body import side
from korean_trains_immersive_railroading.vehicles.itx_cheongchun.layout import (
    CARS,
    HIGH,
    LOW,
)


class Cheongchun(unittest.TestCase):
    def test_consist(self):
        self.assertEqual(sorted(c.number for c in CARS), list(range(1, 9)))
        self.assertEqual({c.number for c in CARS if c.pan}, {2, 7})
        self.assertEqual({c.number for c in CARS if c.cab}, {1, 8})
        self.assertEqual({c.number for c in CARS if c.bilevel}, {4, 5})
        self.assertEqual(len({c.serial for c in CARS}), 8)

    def test_each_deck_has_clear_window_views(self):
        c = next(c for c in CARS if c.bilevel)
        self.assertEqual(Counter(y for _, y, _ in c.seats()), {HIGH: 24, LOW: 24})
        for s in (-1, 1):
            with (
                patch(
                    "korean_trains_immersive_railroading.vehicles.itx_cheongchun.body.glass"
                ) as panes,
                patch(
                    "korean_trains_immersive_railroading.vehicles.itx_cheongchun.body.badge"
                ),
                patch("korean_trains_immersive_railroading.geometry.mesh.Mesh.face"),
            ):
                side(Mesh({}, c.key), c, s, 0.25, 19.75)
            for x, y, z in c.seats():
                if z * s < 1:
                    continue
                # The head must not fall behind a mullion or the stair wall.
                hits = 0
                for call in panes.call_args_list:
                    (a, b, _), _, (u, v, _), _ = call.args[2]
                    if a + 0.22 < x < u - 0.22 and b < y + 1.08 < v:
                        hits += 1
                self.assertEqual(hits, 1, (x, y, z))
