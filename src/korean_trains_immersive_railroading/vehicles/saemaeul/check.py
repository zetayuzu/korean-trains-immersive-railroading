"""Check an exported Saemaeul-ho ZIP without a running game."""

import math
from zipfile import ZipFile

from korean_trains_immersive_railroading.ir.archive import Fleet
from korean_trains_immersive_railroading.ir.check import check_name, read_model


def check(archive: ZipFile, fleet: Fleet) -> None:
    _, definition = fleet["saemaeul_1991"]
    check_name(definition["name"], "Saemaeul-ho")
    assert definition["properties"] == {"weight_kg": 38000}
    assert definition["pivot"] == {"front": 7.95, "rear": -7.95}
    assert definition["passenger"]["slots"] == 64
    assert definition["passenger"]["center_y"] == 1.19
    png, vertices, groups = read_model(archive, definition)
    assert png.size == (512, 512)
    assert png.getextrema()[-1] == (38, 255)

    # IR prices each casting by its bounding box. Keep the couplers on the
    # chassis, but the roof and both gangways on the plate-built shell.
    def steel(group):
        spans = [max(axis) - min(axis) for axis in zip(*groups[group])]
        return math.ceil(0.6 * math.prod(spans))

    assert steel("FRAME_1") == 35
    frame_x, frame_y, _ = zip(*groups["FRAME_1"])
    assert (min(frame_x), max(frame_x)) == (-11.75, 11.75)
    assert max(frame_y) == 1.192
    # The old 20 m beams extended through the wheel paths at both ends.
    assert not any(
        6 < abs(x) < 10.2 and y < 0.86 and abs(z) < 0.95
        for x, y, z in groups["FRAME_1"]
    ), "Frame extends into the bogie opening"
    shell_x, shell_y, _ = zip(*groups["SHELL_1"])
    assert min(shell_x) < -11.68 and max(shell_x) > 11.68
    assert max(shell_y) == 3.7

    # Two rows of four per bay. Check both edges of every headrest cover.
    covers = {(x, z) for x, y, z in groups["INTERIOR_1"] if y == 2.3725}
    rows = sorted({x for x, _ in covers})
    columns = {z for _, z in covers}
    assert len(rows) == 32 and len(columns) == 8
    assert covers == {(x, z) for x in rows for z in columns}
    assert all(math.isclose(b - a, 1.14) for a, b in zip(rows, rows[2:]))

    # Measure clear glazing independently of the number of corner segments.
    glass = groups["SHELL_2_ALPHA"]
    assert {abs(z) for _, _, z in glass} == {1.467}
    for side in (-1, 1):
        panes = [(x, y) for x, y, z in glass if z * side > 0]
        door = [(x, y) for x, y in panes if x < -10.18]
        dx, dy = zip(*door)
        assert (min(dx), max(dx)) == (-11.074, -10.656)
        assert (min(dy), max(dy)) == (2.0125, 2.6675)
        assert (min(dx), max(dy)) not in door
        for bay in range(8):
            center = -9.04 + 2.28 * bay
            assert center - 1.14 < rows[4 * bay] < rows[4 * bay + 3] < center + 1.14
            opening = [
                (round(x - center, 4), y) for x, y in panes if abs(x - center) < 1.14
            ]
            px, py = zip(*opening)
            assert (min(px), max(px)) == (-0.924, 0.924)
            assert (min(py), max(py)) == (2.009, 2.671)
            assert (min(px), max(py)) not in opening
    body = [(x, z) for x, _, z in groups["SHELL_1"] if abs(z) == 1.5]
    assert min(x for x, _ in body) == -11.515 and max(x for x, _ in body) == 11.515

    x, y, z = zip(*vertices)
    assert (min(x), max(x), min(y), max(y)) == (-11.75, 11.75, 0, 3.7)
    assert (
        max(map(abs, z)) <= 1.61
    )  # Handrails and door lights extend past the side sheet.
    for bogey, mid in [("FRONT", -7.95), ("REAR", 7.95)]:
        name = "BOGEY_" + bogey
        assert steel(name) == 4
        for n, axle in [(1, mid - 1.25), (2, mid + 1.25)]:
            wheel = f"{name}_WHEEL_{n}"
            assert steel(wheel) == 2
            x, y, _ = zip(*groups[wheel])
            assert math.isclose((min(x) + max(x)) / 2, axle)
            assert (min(y), max(y)) == (0, 0.86)
