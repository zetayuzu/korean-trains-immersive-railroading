"""Check an exported Saemaeul-ho ZIP without a running game."""

import math
from zipfile import ZipFile

from korean_trains_immersive_railroading.ir.archive import Fleet
from korean_trains_immersive_railroading.ir.check import read_model


def check(archive: ZipFile, fleet: Fleet) -> None:
    _, definition = fleet["saemaeul_1991"]
    assert definition["properties"] == {"weight_kg": 38000}
    assert definition["pivot"] == {"front": 7.95, "rear": -7.95}
    assert definition["passenger"]["slots"] == 64
    png, vertices, groups = read_model(archive, definition)
    assert png.size == (512, 512)
    assert png.getextrema()[-1] == (38, 255)

    # IR prices each casting by its bounding box. Keep the couplers on the
    # chassis, but the roof and both gangways on the plate-built shell.
    frame_x, frame_y, _ = zip(*groups["FRAME_1"])
    assert (min(frame_x), max(frame_x)) == (-11.75, 11.75)
    assert max(frame_y) == 1.192
    shell_x, shell_y, _ = zip(*groups["SHELL_1"])
    assert min(shell_x) < -11.68 and max(shell_x) > 11.68
    assert max(shell_y) == 3.7

    headrests = {(round(x, 2), z) for x, y, z in groups["INTERIOR_1"] if y == 2.3725}
    # Each ivory cover has four distinct corners on its top surface.
    assert len(headrests) == 64 * 4
    assert groups["SHELL_2_ALPHA"] and {
        abs(z) for _, _, z in groups["SHELL_2_ALPHA"]
    } == {1.467}
    body = [(x, z) for x, _, z in groups["SHELL_1"] if abs(z) == 1.5]
    assert min(x for x, _ in body) == -11.515 and max(x for x, _ in body) == 11.515

    x, y, z = zip(*vertices)
    assert (min(x), max(x), min(y), max(y)) == (-11.75, 11.75, 0, 3.7)
    assert (
        max(map(abs, z)) <= 1.61
    )  # Handrails and door lights extend past the side sheet.
    for bogey, mid in [("FRONT", -7.95), ("REAR", 7.95)]:
        name = "BOGEY_" + bogey
        assert groups[name]
        for n, axle in [(1, mid - 1.25), (2, mid + 1.25)]:
            x, y, _ = zip(*groups[f"{name}_WHEEL_{n}"])
            assert math.isclose((min(x) + max(x)) / 2, axle)
            assert (min(y), max(y)) == (0, 0.86)
