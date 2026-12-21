"""The intake raises part of the handrail above the usual walkway height."""

import unittest

from korean_trains_immersive_railroading.geometry.voxel import Grid
from korean_trains_immersive_railroading.vehicles.dl7315.body import deck


class HandrailTest(unittest.TestCase):
    def test_walkway_posts_reach_top_rail_on_both_sides(self):
        grid = Grid()
        deck(grid)
        for z in (-25, 24):
            for x in range(-108, 149, 16):
                top = 46 if -92 <= x < -70 else 43
                for y in range(28, top + 1):
                    self.assertTrue((x, y, z) in grid.cells, (x, y, z))
