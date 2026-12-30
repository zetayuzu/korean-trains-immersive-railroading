"""Read and check the triangular single-atlas OBJ format produced by the fleet builder."""

import io
import math
import re
from collections import defaultdict

from PIL import Image, PngImagePlugin

from .archive import model_files


def check_name(name: str, *terms: str) -> None:
    """Match complete search terms so 11호차 cannot stand in for 1호차."""
    for term in terms:
        if not re.search(rf"(?<!\w){re.escape(term)}(?!\w)", name):
            raise ValueError(f"Missing {term!r} in vehicle name")


def read_model(z, definition):
    model = "assets/" + definition["model"].replace(":", "/")
    data, assets = model_files(z, model)
    obj = data.decode().splitlines()
    mtl = assets[obj[0].split()[1]].decode().splitlines()
    assert mtl[0] == "newmtl carriage"
    png = Image.open(io.BytesIO(assets["texture.png"]))
    assert isinstance(png, PngImagePlugin.PngImageFile)
    assert png.mode == "RGBA"
    png.load()
    assert not png.text and "exif" not in png.info, f"Texture metadata in {model}"
    pools = {"v": [], "vt": [], "vn": []}
    groups = defaultdict(set)
    group = None
    for line in obj[1:]:
        key, *values = line.split()
        if key in pools:
            point = tuple(map(float, values))
            if key == "vt":
                assert all(0 < x < 1 for x in point)
            if key == "vn":
                assert abs(math.hypot(*point) - 1) < 0.0001
            pools[key].append(point)
        elif key == "g":
            (group,) = values
        elif key == "usemtl":
            assert values == ["carriage"]
        else:
            assert key == "f" and len(values) == 3 and group
            for triple in values:
                vi, ti, ni = map(int, triple.split("/"))
                assert (
                    1 <= vi <= len(pools["v"])
                    and 1 <= ti <= len(pools["vt"])
                    and 1 <= ni <= len(pools["vn"])
                )
                vertex = pools["v"][vi - 1]
                groups[group].add(vertex)
    return png, pools["v"], groups
