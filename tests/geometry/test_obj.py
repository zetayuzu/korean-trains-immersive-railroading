"""Reload edited parts in the caller's local frame and IR group."""

import pytest

from korean_trains_immersive_railroading.geometry.mesh import Mesh
from korean_trains_immersive_railroading.geometry.obj import add_part

pytest.importorskip("trimesh", reason="install the studio extra for editable parts")
VERTICES = "o bracket\nv 0 0 0\nv 1 0 0\nv 0 1 0\n"


def test_second_edit_is_loaded_without_cached_geometry(tmp_path):
    mesh = Mesh({"metal": (1, 2, 3, 4)}, "test")
    mesh.group = "SHELL_1"
    path = tmp_path / "bracket.obj"
    path.write_text(VERTICES + "f 1 2 3\n")
    add_part(mesh.translated((-3, 1, 0)), "metal", path)
    assert len(mesh.faces["SHELL_1"]) == 1

    path.write_text(VERTICES + "v 1 1 0\nf 1 2 3\nf 3 2 4\n")
    add_part(mesh.translated((-3, 1, 0)), "metal", path)
    assert len(mesh.faces["SHELL_1"]) == 3
    assert (-2, 2, 0) in mesh.vertices
    assert set(mesh.normals) == {(0, 0, 1)}


@pytest.mark.parametrize(
    "suffix, reason",
    [
        ("f 1 1 3", "collapsed"),
        ("v -1 1 0\nf 1 2 3 4", "triangulated"),
        ("mtllib other.mtl\nf 1 2 3", "materials"),
        ("vt 0 0\nf 1 2 3", "UV"),
        ("o other\nf 1 2 3", "one triangulated object"),
    ],
)
def test_reject_unsupported_or_collapsed_geometry(tmp_path, suffix, reason):
    path = tmp_path / "bracket.obj"
    path.write_text(VERTICES + suffix + "\n")
    mesh = Mesh({"metal": (1, 2, 3, 4)}, "test")
    with pytest.raises(ValueError, match=reason):
        add_part(mesh, "metal", path)
