import unittest
from collections import Counter, defaultdict
from itertools import pairwise

from korean_trains_immersive_railroading.geometry.mesh import Mesh
from korean_trains_immersive_railroading.vehicles.itx_cheongchun.body import side
from korean_trains_immersive_railroading.vehicles.itx_cheongchun.layout import (
    CARS,
    HIGH,
    LOW,
)


def glass_at(mesh, height):
    """Merge the two-sided glass triangles into clear spans at a given height."""
    vertices = list(mesh.vertices)
    segments = []
    for face in mesh.faces["SHELL_2_ALPHA"]:
        tri = [vertices[int(v.split("/")[0]) - 1] for v in face.split()[1:]]
        xs = [
            round(a + (u - a) * (height - b) / (v - b), 5)
            for (a, b, _), (u, v, _) in pairwise(tri + tri[:1])
            if min(b, v) <= height < max(b, v)
        ]
        if xs:
            segments.append((min(xs), max(xs)))
    spans = []
    for left, right in sorted(segments):
        if spans and left <= spans[-1][1]:
            spans[-1] = (spans[-1][0], max(spans[-1][1], right))
        else:
            spans.append((left, right))
    return spans


class Cheongchun(unittest.TestCase):
    def test_consist(self):
        self.assertEqual(sorted(c.number for c in CARS), list(range(1, 9)))
        self.assertEqual({c.number for c in CARS if c.pan}, {2, 7})
        self.assertEqual({c.number for c in CARS if c.cab}, {1, 8})
        self.assertEqual({c.number for c in CARS if c.bilevel}, {4, 5})
        self.assertEqual(len({c.serial for c in CARS}), 8)

    def test_each_deck_has_clear_window_views(self):
        for c in (car for car in CARS if car.bilevel):
            self.assertEqual(Counter(y for _, y, _ in c.seats()), {HIGH: 24, LOW: 24})
            for s in (-1, 1):
                mesh = Mesh(defaultdict(lambda: (0, 0, 1, 1)), c.key)
                side(mesh, c, s, 0.25, 19.75)
                # Each vestibule has one small window and one glazed door.
                panes = glass_at(mesh, 2.35)
                self.assertEqual(
                    [round((a + b) / 2, 3) for a, b in panes],
                    [1.115, 2.5, 17.5, 18.885],
                )
                for floor in (LOW, HIGH):
                    spans = glass_at(mesh, floor + 1.08)
                    self.assertEqual(len(spans), 4)
                    for x, y, z in c.seats():
                        if y == floor and z * s > 1:
                            self.assertTrue(
                                any(a + 0.22 < x < b - 0.22 for a, b in spans),
                                (c.number, x, y, z),
                            )
