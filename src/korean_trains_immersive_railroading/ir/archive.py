"""Resolve this project's single-atlas vehicles inside a combined IR ZIP."""

import json
import re
import zipfile
from pathlib import PurePosixPath

from ..geometry.mesh import Mesh

BuiltVehicle = tuple[Mesh, bytes, dict]
Fleet = dict[str, tuple[str, dict]]

PACK_NAME = "Korean Trains Immersive Railroading"
STOCK = "assets/immersiverailroading/rolling_stock/stock.json"


def vehicles(z: zipfile.ZipFile) -> Fleet:
    names = set(z.namelist())
    if len(names) != len(z.namelist()) or z.testzip() is not None:
        raise ValueError("Duplicate or damaged ZIP entry")
    result = {}
    expected = {STOCK}
    for kind, ids in json.loads(z.read(STOCK)).items():
        if not isinstance(ids, list) or not re.fullmatch("[a-z_]+", kind):
            raise ValueError("Invalid stock category")
        for key in ids:
            if not re.fullmatch("[a-z0-9_-]+", key) or key in result:
                raise ValueError(f"Invalid or duplicate stock id: {key}")
            path = f"{kind}/{key}"
            definition = STOCK.removesuffix("stock.json") + path + ".json"
            data = json.loads(z.read(definition))
            model = f"immersiverailroading:models/rolling_stock/{path}/{key}.obj"
            if data["model"] != model:
                raise ValueError(f"{path}: expected local model {model}")
            obj = "assets/" + model.replace(":", "/")
            result[key] = (obj, data)
            expected.update((definition, obj))
    directory = STOCK.removesuffix("stock.json")
    actual = {
        n
        for n in names
        if (n.startswith(directory) and n.endswith(".json")) or n.endswith(".obj")
    }
    if not result or actual != expected:
        raise ValueError(f"Check stock index: {sorted(actual ^ expected)}")
    return result


def model_files(z, obj):
    """Never resolve texture.png by basename across vehicles."""
    root = PurePosixPath(obj).parent
    mtl = PurePosixPath(obj).with_suffix(".mtl").name
    data = z.read(obj)
    material = z.read(str(root / mtl))
    if (
        data.split(b"\n", 1)[0] != f"mtllib {mtl}".encode()
        or material.splitlines()[-1] != b"map_Kd texture.png"
    ):
        raise ValueError(f"Unexpected material or atlas reference: {obj}")
    return data, {mtl: material, "texture.png": z.read(str(root / "texture.png"))}


def write_stock(out, files):
    with zipfile.ZipFile(out, "w") as archive:
        for name, data in files.items():
            if isinstance(data, dict):
                data = json.dumps(data, ensure_ascii=False, indent=2)
            archive.writestr(
                zipfile.ZipInfo(name), data, compress_type=zipfile.ZIP_DEFLATED
            )


def vehicle_files(kind, mesh, png, definition):
    car = mesh.car
    root = "assets/immersiverailroading"
    models = f"models/rolling_stock/{kind}/{car}"
    definition = {
        "name": definition["name"],
        "pack": PACK_NAME,
        "modeler": "-",  # IR 1.11 always renders this field, even when missing.
        "model": f"immersiverailroading:{models}/{car}.obj",
        **definition,
    }
    return {
        f"{root}/rolling_stock/{kind}/{car}.json": definition,
        f"{root}/{models}/{car}.obj": mesh.export(),
        f"{root}/{models}/{car}.mtl": "newmtl carriage\nKd 1 1 1\nmap_Kd texture.png\n",
        f"{root}/{models}/texture.png": png,
    }
