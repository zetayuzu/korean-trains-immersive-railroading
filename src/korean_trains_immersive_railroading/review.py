"""Export a static inspection copy of one IR archive, preserving IR groups."""

import hashlib
import io
import json
import zipfile

import numpy as np
import trimesh
from PIL import Image

from korean_trains_immersive_railroading.ir.archive import model_files, vehicles


def review(data, assets):
    with Image.open(io.BytesIO(assets["texture.png"])) as png:
        atlas = np.array(png)
    names = {line[2:].decode() for line in data.splitlines() if line.startswith(b"g ")}
    scene = trimesh.load_scene(
        io.BytesIO(data),
        file_type="obj",
        resolver=assets,
        split_groups=True,
        process=False,
    )
    if set(scene.geometry) != names or sum(
        len(g.faces) for g in scene.geometry.values()
    ) != data.count(b"\nf "):
        raise ValueError("OBJ group or triangle loss")
    for name, g in scene.geometry.items():
        if not np.isfinite(g.vertices).all() or (g.area_faces <= 0).any():
            raise ValueError(f"{name}: invalid geometry")
        if g.visual.uv is None or g.visual.material.image is None:
            raise ValueError(f"{name}: missing atlas")
        mat = g.visual.material.to_pbr()
        mat.metallicFactor = 0.0
        mat.roughnessFactor = 0.85
        mat.alphaMode = "BLEND" if "ALPHA" in name else "OPAQUE"
        g.visual.material = mat
    blob = scene.export(file_type="glb")
    copy = trimesh.load_scene(io.BytesIO(blob), file_type="glb", process=False)
    if set(copy.graph.nodes_geometry) != names:
        raise ValueError("GLB node loss")
    groups = {}
    for name, g in scene.geometry.items():
        transform, key = copy.graph[name]
        mesh = copy.geometry[key]
        np.testing.assert_allclose(transform, np.eye(4))
        np.testing.assert_allclose(mesh.vertices, g.vertices, atol=1e-6)
        np.testing.assert_array_equal(mesh.faces, g.faces)
        np.testing.assert_allclose(mesh.visual.uv, g.visual.uv, atol=1e-6)
        if mesh.visual.material.baseColorTexture is None:
            raise ValueError(f"{name}: missing GLB texture")
        np.testing.assert_array_equal(
            np.asarray(mesh.visual.material.baseColorTexture), atlas
        )
        # A moved post can leave triangle counts and overall bounds unchanged.
        geometry = hashlib.sha256()
        for array, dtype in (
            (mesh.vertices, "<f4"),
            (mesh.faces, "<u4"),
            (mesh.visual.uv, "<f4"),
        ):
            geometry.update(np.asarray(array, dtype=dtype).tobytes())
        groups[name] = {
            "mesh_sha256": geometry.hexdigest(),
            "triangles": len(mesh.faces),
            "bounds_m": mesh.bounds.round(5).tolist(),
        }
    return blob, {
        "atlas_sha256": hashlib.sha256(assets["texture.png"]).hexdigest(),
        "groups": groups,
    }


def export(archive, output):
    digest = hashlib.sha256(archive.read_bytes()).hexdigest()
    output.mkdir(parents=True, exist_ok=True)
    manifest = {}
    with zipfile.ZipFile(archive) as z:
        for key, (obj, definition) in vehicles(z).items():
            blob, report = review(*model_files(z, obj))
            glb = output / f"{key}.glb"
            glb.write_bytes(blob)
            report["glb_sha256"] = hashlib.sha256(blob).hexdigest()
            report["definition"] = definition
            manifest[key] = report
            print(glb, len(report["groups"]), "groups")
    (output / "fleet.json").write_text(
        json.dumps({"archive_sha256": digest, "vehicles": manifest}, indent=2) + "\n"
    )
