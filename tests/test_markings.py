"""Compare occupied cells before greedy face merging splits them differently."""

import unittest
from unittest.mock import patch

from korean_trains_immersive_railroading.geometry.mesh import Mesh
from korean_trains_immersive_railroading.geometry.voxel import Grid
from korean_trains_immersive_railroading.parts.markings import NUMBER, WORD, relief
from korean_trains_immersive_railroading.vehicles.itx_saemaeul.body import brand


class TestMarkings(unittest.TestCase):
    def cells(self, side, rows):
        m = Mesh({"ink": (8, 8, 8, 8)}, "test")
        with patch.object(Grid, "export", autospec=True) as export:
            relief(m, (0, 0, 0), 1.0, "ink", side=side, rows=rows)
        grid, _, group, origin = export.call_args.args
        self.assertEqual(group, m.group)
        return {
            tuple(
                round((i + 0.5) / grid.scale + offset, 6)
                for i, offset in zip(p, origin)
            )
            for p in grid.cells
        }

    def test_emblems_read_from_both_sides_and_front(self):
        for rows in (WORD, NUMBER):
            self.assertEqual(len(set(map(len, rows))), 1)
            right = self.cells(1, rows)
            self.assertEqual(len(right), sum(row.count("#") for row in rows))
            self.assertEqual(right, {(-x, y, -z) for x, y, z in self.cells(-1, rows)})
            self.assertEqual(right, {(z, y, -x) for x, y, z in self.cells(None, rows)})

    def test_itx_lettering_keeps_its_order_on_both_sides(self):
        def layers(side):
            m = Mesh({}, "test")
            with patch.object(Grid, "export", autospec=True) as export:
                brand(m, 0, 0, side)
            for call in export.call_args_list:
                grid, _, _, (x, y, _) = call.args
                yield {
                    (
                        round(side * (x + (i + 0.5) / grid.scale), 6),
                        round(y + (j + 0.5) / grid.scale, 6),
                    )
                    for i, j, _ in grid.cells
                }

        cap, latin, hangul = layers(1)
        self.assertEqual([cap, latin, hangul], list(layers(-1)))
        # Slanted letters can share an x coordinate at different heights.
        for y in {y for _, y in hangul}:
            self.assertLess(
                max(x for x, row in latin if row == y),
                min(x for x, row in hangul if row == y),
            )
        self.assertGreater(min(y for _, y in cap), max(y for _, y in latin | hangul))
