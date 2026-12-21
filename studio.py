# /// script
# requires-python = "==3.13.*"
# dependencies = ["bpy==5.3.1"]
# ///
"""Open one review GLB as an editable Blender scene and render matched views."""

import argparse
import hashlib
import json
from fnmatch import fnmatchcase
from math import radians
from pathlib import Path

import bpy
from mathutils import Vector

# Blender imports glTF (X, Y, Z) as (X, -Z, Y). Nose is -X.
VIEWS = {
    "front": (-1, 0, 0),
    "left": (0, -1, 0),
    "right": (0, 1, 0),
    "roof": (0, 0, 1),
    "rear": (1, 0, 0),
    "angle": (-2, -1, 0.55),
}


def camera(scene, meshes, key):
    direction = Vector(VIEWS[key]).normalized()
    rotation = (-direction).to_track_quat("-Z", "Y")
    # Fit selected geometry, including its world transforms after glTF import.
    points = [
        rotation.inverted() @ (obj.matrix_world @ Vector(corner))
        for obj in meshes
        for corner in obj.bound_box
    ]
    axes = list(zip(*points))
    center = Vector([(max(axis) + min(axis)) / 2 for axis in axes])
    width, height, depth = [max(axis) - min(axis) for axis in axes]
    data = bpy.data.cameras.new(key)
    data.type = "ORTHO"
    data.ortho_scale = 1.1 * max(
        width, height * scene.render.resolution_x / scene.render.resolution_y
    )
    cam = bpy.data.objects.new(key, data)
    scene.collection.objects.link(cam)
    cam.location = rotation @ center + direction * (depth + 2)
    cam.rotation_euler = rotation.to_euler()
    return cam


def rig(scene, path, objects, yaw):
    manifest = path.with_name("fleet.json")
    if not manifest.exists():
        if yaw:
            raise ValueError(
                "Use korean-trains-immersive-railroading review to supply IR pivots"
            )
        return
    vehicle = json.loads(manifest.read_text())["vehicles"][path.stem]
    if hashlib.sha256(path.read_bytes()).hexdigest() != vehicle["glb_sha256"]:
        raise ValueError("Stale GLB or fleet.json")
    if set(vehicle["groups"]) != {obj.name for obj in objects}:
        raise ValueError("Blender did not preserve IR groups")
    for side, angle in (("front", yaw), ("rear", -yaw)):
        group = "BOGEY_" + side.upper()
        # Positive front offset in the IR definition is negative X in this OBJ.
        x = -vehicle["definition"]["pivot"][side]
        pivot = bpy.data.objects.new("PIVOT_" + side.upper(), None)
        pivot.location = (x, 0, 0)
        pivot.empty_display_size = 0.4
        scene.collection.objects.link(pivot)
        bpy.context.view_layer.update()
        for obj in objects:
            if obj.name == group or obj.name.startswith(group + "_WHEEL_"):
                obj.parent = pivot
                obj.matrix_parent_inverse = pivot.matrix_world.inverted()
        pivot.rotation_euler.z = radians(angle)


def studio(path, out, views, patterns, yaw):
    if not bpy.app.background:
        raise RuntimeError("Use a fresh background process")
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=str(path.resolve()))
    scene = bpy.context.scene
    objects = [o for o in scene.objects if o.type == "MESH"]
    rig(scene, path, objects, yaw)
    for pattern in patterns:
        if not any(fnmatchcase(o.name, pattern) for o in objects):
            raise ValueError(f"No IR group matches {pattern}")
    selected = []
    for obj in objects:
        visible = not patterns or any(fnmatchcase(obj.name, p) for p in patterns)
        obj.hide_render = obj.hide_viewport = not visible
        if visible:
            selected.append(obj)
    if not selected:
        raise ValueError("No visible mesh")
    for material in bpy.data.materials:
        if material.node_tree:
            for node in material.node_tree.nodes:
                if node.type == "TEX_IMAGE":
                    node.interpolation = "Closest"
    scene.world = bpy.data.worlds.new("Studio")
    background = scene.world.node_tree.nodes.get("Background")
    background.inputs["Color"].default_value = (0.40, 0.46, 0.54, 1)
    background.inputs["Strength"].default_value = 1.2
    light = bpy.data.lights.new("Key", "SUN")
    light.energy = 2
    sun = bpy.data.objects.new("Key", light)
    scene.collection.objects.link(sun)
    sun.rotation_euler = Vector((1, 1, -2)).to_track_quat("-Z", "Y").to_euler()
    scene.render.engine = "CYCLES"
    scene.cycles.samples = 4
    scene.cycles.max_bounces = 2
    scene.cycles.use_denoising = False
    scene.render.threads_mode = "FIXED"
    scene.render.threads = 4
    scene.render.resolution_x = 1000
    scene.render.resolution_y = 500
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"
    scene.view_settings.view_transform = "Standard"
    bpy.context.view_layer.update()
    cameras = [camera(scene, selected, k) for k in views]
    out.mkdir(exist_ok=True, parents=True)
    scene.camera = cameras[0]
    for screen in bpy.data.screens:
        for area in screen.areas:
            if area.type == "VIEW_3D":
                space = area.spaces.active
                space.overlay.show_overlays = False
                space.shading.color_type = "TEXTURE"
                space.region_3d.view_perspective = "CAMERA"
    bpy.ops.file.pack_all()
    bpy.context.preferences.filepaths.save_version = 0
    bpy.ops.wm.save_as_mainfile(
        filepath=str(out / (path.stem + ".blend")), compress=True
    )
    for cam in cameras:
        scene.camera = cam
        scene.render.filepath = str(out / (cam.name + ".png"))
        bpy.ops.render.render(write_still=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("glb", type=Path)
    parser.add_argument(
        "output", type=Path, help="Dedicated generated review directory"
    )
    parser.add_argument("--views", nargs="+", choices=VIEWS, default=list(VIEWS))
    parser.add_argument(
        "--only", nargs="+", default=[], help="Case-sensitive IR group globs"
    )
    parser.add_argument(
        "--yaw",
        type=float,
        default=0,
        help="Static front/rear bogey pose in opposite degrees",
    )
    args = parser.parse_args()
    studio(args.glb, args.output.resolve(), args.views, args.only, args.yaw)
