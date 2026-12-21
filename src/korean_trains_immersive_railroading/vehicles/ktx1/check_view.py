# /// script
# requires-python = "==3.13.*"
# dependencies = ["bpy==5.3.1"]
# ///
"""Check sight lines through the KTX-I and ITX-Saemaeul driving desks."""

import argparse
from pathlib import Path

import bpy
from mathutils import Vector


def check(glb):
    if not bpy.app.background:
        raise RuntimeError("Run as an isolated Python script")
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=str(glb.resolve()))
    scene = bpy.context.scene
    graph = bpy.context.evaluated_depsgraph_get()
    # Blender imports the exported metre coordinates as (X, -Z, Y).
    if glb.stem in ("kr_itx_1", "kr_itx_6"):
        half, driver, lateral, height = 12.2525, 4.25, 0.20, 2.56
        desk_x, desk_y = -0.74, -0.53
    else:
        half, driver, lateral, height = 11.3035, 5.032, 0.406, 3.05
        desk_x, desk_y = 0, 0
    for side in (-1, 1):
        eye = Vector((driver - half, side * lateral, height))
        for x, target_y, target_z, group in (
            (4.262 + desk_x, side * 0.382, 2.669 + desk_y, "CAB_INTERIOR_1"),
            (
                4.45 + desk_x,
                side * 0.62,
                2.673 + desk_y,
                "THROTTLE_1" if side == 1 else "TRAIN_BRAKE_1",
            ),
            (3.0, side * lateral, height, "SHELL_2_ALPHA"),
        ):
            target = Vector((x - half, target_y, target_z))
            hit, _, _, _, obj, _ = scene.ray_cast(
                graph, eye, (target - eye).normalized()
            )
            if not hit or obj.name != group:
                raise ValueError(f"Check sight line to {group} from {eye}, hit {obj}")
    print(glb.stem, "windscreen, dials and handles visible from both sides")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("glb", type=Path)
    check(parser.parse_args().glb)
