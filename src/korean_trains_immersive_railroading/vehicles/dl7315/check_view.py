# /// script
# requires-python = "==3.13.*"
# dependencies = ["bpy==5.3.1"]
# ///
"""Check static sight lines to the two brake labels in a DL7315 inspection GLB."""

import argparse
from pathlib import Path

import bpy
from mathutils import Vector


def label_bounds(mesh, tile):
    # Each label uses a single atlas rectangle, two triangles. Locate it by UV,
    # independently of its position or occluders in the current cab.
    uv = mesh.uv_layers.active.data
    points = set()
    for face in mesh.polygons:
        if all(
            tile[0] < uv[i].uv.x * 1024 < tile[1]
            and 187 < (1 - uv[i].uv.y) * 1024 < 237
            for i in face.loop_indices
        ):
            points.update(face.vertices)
    if len(points) != 4:
        raise ValueError(f"Expected one brake label in atlas interval {tile}")
    axes = list(zip(*(mesh.vertices[i].co for i in points)))
    return Vector(tuple(map(min, axes))), Vector(tuple(map(max, axes)))


def check(glb):
    if not bpy.app.background:
        raise RuntimeError("Run as an isolated Python script")
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=str(glb.resolve()))
    scene = bpy.context.scene
    graph = bpy.context.evaluated_depsgraph_get()
    cab = scene.objects["CAB_INTERIOR_1"]
    for name, tile in [("자동제동", (169, 318)), ("단독제동", (481, 630))]:
        low, high = label_bounds(cab.data, tile)
        for eye in ((-7.52, 1.04, 3.26), (-7.6, 1.0, 3.28), (-7.6, 1.23, 3.28)):
            # Blender imports glTF coordinates as (X, -Z, Y).
            origin = Vector(eye)
            visible = 0
            for i in range(1, 8):
                for j in range(1, 4):
                    target = cab.matrix_world @ (
                        low + (high - low) * Vector((i / 8, 0, j / 4))
                    )
                    ok, hit, _, _, _, _ = scene.ray_cast(
                        graph, origin, (target - origin).normalized()
                    )
                    if ok and (hit - target).length < 0.0005:
                        visible += 1
            print(name, eye, visible, "/ 21")
            if visible != 21:
                raise ValueError(f"Inspect {name} for obstruction from {eye}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("glb", type=Path)
    check(parser.parse_args().glb)
