"""Small geometry fixtures for the IR authoring tools."""

import unittest

from korean_trains_immersive_railroading.geometry.mesh import Mesh
from korean_trains_immersive_railroading.geometry.voxel import Grid
from tests.mesh import horizontal_spans, triangles


class TestRailVoxel(unittest.TestCase):
    def setUp(self):
        self.m = Mesh({"red": (8, 8, 8, 8), "blue": (24, 8, 24, 8)}, "test")
        self.g = Grid()

    def test_one_prism_with_outward_faces(self):
        self.g.fill("red", -7, 7, 0, 16, -2, 2)
        self.g.export(self.m, "SHELL")
        self.assertEqual(len(self.m.faces["SHELL"]), 12)
        self.assertEqual(len(self.m.vertices), 8)
        self.assertEqual(len(self.m.normals), 6)
        for f in self.m.faces["SHELL"]:
            vi, _, ni = map(int, f.split()[1].split("/"))
            point = tuple(self.m.vertices)[vi - 1]
            normal = tuple(self.m.normals)[ni - 1]
            self.assertGreater(
                sum((v - c) * n for v, c, n in zip(point, (0, 0.5, 0), normal)), 0
            )

    def test_longitudinal_cylinder_uses_truck_origin_and_outward_normals(self):
        mount = self.m.translated((5, 1, -1))
        mount.cylinder("red", 1, 0, 0, 0.125, 0.5, steps=8, longitudinal=True)
        bounds = [(min(v), max(v)) for v in zip(*self.m.vertices)]
        self.assertEqual(bounds, [(5.75, 6.25), (0.875, 1.125), (-1.125, -0.875)])
        for f in self.m.faces["FRAME_1"]:
            vi, _, ni = map(int, f.split()[1].split("/"))
            point = tuple(self.m.vertices)[vi - 1]
            normal = tuple(self.m.normals)[ni - 1]
            self.assertGreater(
                sum((v - c) * n for v, c, n in zip(point, (6, 1, -1), normal)), 0
            )

    def test_adjacent_paints_keep_seams_without_buried_faces(self):
        self.g.fill("red", 0, 1, 0, 1, 0, 1)
        self.g.fill("blue", 1, 2, 0, 1, 0, 1)
        self.g.export(self.m, "SHELL")
        self.assertEqual(len(self.m.faces["SHELL"]), 20)
        self.assertEqual(len(self.m.uv), 2)

    def test_window_cut_and_mirror(self):
        self.g.pair("red", 0, 5, 0, 4, 2, 3)
        self.g.pair(None, 1, 4, 1, 3, 2, 3)
        self.g.export(self.m, "SHELL")
        # The 3 by 2 opening must stay clear on all four wall surfaces.
        walls = list(triangles(self.m, "SHELL"))
        for z in (-3, -2, 2, 3):
            surface = [tri for tri in walls if all(v[2] == z / 16 for v in tri)]
            assert horizontal_spans(surface, 2 / 16) == [(0, 1 / 16), (4 / 16, 5 / 16)]
            for y in (0.5, 3.5):
                assert horizontal_spans(surface, y / 16) == [(0, 5 / 16)]

    def test_local_coordinate_frames_preserve_parent_group(self):
        self.g.fill("red", 0, 1, 0, 1, 0, 1)
        mount = self.m.translated((-1, 2, 1))
        self.g.export(mount.translated((0, 0, 0.125)), "CAB")
        self.assertIn((-1, 2, 1.125), self.m.vertices)
        self.assertEqual(self.m.group, "FRAME_1")
        self.assertIn("g CAB\n", self.m.export())
