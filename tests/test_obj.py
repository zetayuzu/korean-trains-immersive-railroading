"""The optional edit path must preserve the caller's local frame and IR group."""

import unittest
from importlib.util import find_spec
from unittest.mock import Mock

from korean_trains_immersive_railroading.geometry.mesh import Mesh
from korean_trains_immersive_railroading.geometry.obj import add_part


@unittest.skipUnless(
    find_spec("trimesh"), "install the studio extra for editable parts"
)
class EditablePart(unittest.TestCase):
    def setUp(self):
        self.mesh = Mesh({"metal": (1, 2, 3, 4)}, "test")
        self.mesh.group = "SHELL_1"
        self.path = Mock()
        self.vertices = b"o bracket\nv 0 0 0\nv 1 0 0\nv 0 1 0\n"

    def test_second_edit_is_loaded_without_cached_geometry(self):
        self.path.read_bytes.side_effect = [
            self.vertices + b"f 1 2 3\n",
            self.vertices + b"v 1 1 0\nf 1 2 3\nf 3 2 4\n",
        ]
        for count in (1, 3):
            add_part(self.mesh.translated((-3, 1, 0)), "metal", self.path)
            self.assertEqual(len(self.mesh.faces["SHELL_1"]), count)
        self.assertIn((-2, 2, 0), self.mesh.vertices)
        self.assertEqual(list(self.mesh.normals), [(0, 0, 1)])

    def test_reject_unsupported_or_collapsed_geometry(self):
        for suffix in [
            b"f 1 1 3",
            b"f 1 2 3 4",
            b"mtllib other.mtl\nf 1 2 3",
            b"vt 0 0\nf 1 2 3",
            b"o other\nf 1 2 3",
        ]:
            with self.subTest(suffix=suffix), self.assertRaises(ValueError):
                self.path.read_bytes.return_value = self.vertices + suffix + b"\n"
                add_part(self.mesh, "metal", self.path)
