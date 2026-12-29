"""The delivery ZIP and the inspection tool must agree on each car's files."""

import io
import json
import unittest
from zipfile import ZipFile

from korean_trains_immersive_railroading.ir.archive import STOCK, model_files, vehicles


def sample():
    files = {STOCK: json.dumps({"passenger": ["a", "b"]})}
    for key in "ab":
        path = f"passenger/{key}"
        root = f"models/rolling_stock/{path}/"
        files[STOCK.removesuffix("stock.json") + path + ".json"] = json.dumps(
            {"model": f"immersiverailroading:{root}{key}.obj"}
        )
        folder = "assets/immersiverailroading/" + root
        files[folder + key + ".obj"] = f"mtllib {key}.mtl\n"
        files[folder + key + ".mtl"] = "map_Kd texture.png\n"
        files[folder + "texture.png"] = key
    return files


def archive(files):
    buf = io.BytesIO()
    with ZipFile(buf, "w") as z:
        for path, data in files.items():
            z.writestr(path, data)
    return ZipFile(buf)


class FleetTest(unittest.TestCase):
    def test_each_vehicle_has_its_own_atlas(self):
        with archive(sample()) as z:
            fleet = vehicles(z)
            self.assertEqual(set(fleet), {"a", "b"})
            for key, (obj, _) in fleet.items():
                _, local = model_files(z, obj)
                self.assertEqual(local["texture.png"], key.encode())

    def test_duplicate_or_unregistered_id(self):
        for ids, reason in (
            (["a", "b", "a"], "stock id"),
            (["a"], "stock index"),
            (["a", "b", "../a"], "stock id"),
        ):
            with (
                self.subTest(ids=ids),
                archive({**sample(), STOCK: json.dumps({"passenger": ids})}) as z,
                self.assertRaisesRegex(ValueError, reason),
            ):
                vehicles(z)

    def test_model_cannot_borrow_another_atlas(self):
        files = sample()
        files[next(k for k in files if k.endswith("b.mtl"))] = (
            "map_Kd ../a/texture.png\n"
        )
        with archive(files) as z:
            obj, _ = vehicles(z)["b"]
            with self.assertRaisesRegex(ValueError, "atlas"):
                model_files(z, obj)

    def test_definition_cannot_substitute_a_sibling_model(self):
        files = sample()
        path = next(k for k in files if k.endswith("/a.json"))
        files[path] = files[path].replace("/a/a.obj", "/b/b.obj")
        with archive(files) as z, self.assertRaisesRegex(ValueError, "model"):
            vehicles(z)
