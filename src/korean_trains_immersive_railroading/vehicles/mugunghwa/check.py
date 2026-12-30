"""Verify the built coach, not the generator constants."""

from zipfile import ZipFile

from korean_trains_immersive_railroading.ir.archive import Fleet
from korean_trains_immersive_railroading.ir.check import check_name, read_model


def check(archive: ZipFile, fleet: Fleet) -> None:
    _, definition = fleet["kr_mugunghwa_limit"]
    check_name(definition["name"], "Mugunghwa")
    assert definition["properties"] == {"weight_kg": 40000}
    assert definition["pivot"] == {"front": 7.95, "rear": -7.95}
    assert definition["passenger"]["slots"] == 72
    assert definition["passenger"]["center_y"] == 1.2
    png, vertices, groups = read_model(archive, definition)
    assert png.size == (512, 512) and png.getextrema()[-1] == (89, 255)
    x, y, z = zip(*vertices)
    assert (min(x), max(x), min(y), max(y)) == (-11.75, 11.75, 0, 3.7)
    assert max(map(abs, z)) < 1.71
    assert groups["INTERIOR_2_FULLBRIGHT"] and groups["FRAME_1"]
    # Each white head cloth has four vertices on its top face. Each row has
    # two X edges and each of the four seat columns has two Z edges.
    points = [(x, z) for x, y, z in groups["INTERIOR_1"] if y == 2.4075]
    assert len(points) == 72 * 4
    xs = sorted({x for x, _ in points})
    zs = sorted({z for _, z in points})
    assert len(xs) == 36 and len(zs) == 8
    assert sorted(points) == [(x, z) for x in xs for z in zs]
    assert all(abs(b - a - 0.98) < 1e-5 for a, b in zip(xs, xs[2:]))
    assert min(map(abs, zs)) > 0.32
    # Check clear openings independently of the number of corner segments.
    glass = groups["SHELL_2_ALPHA"]
    for side in (-1, 1):
        panes = {(x * side, y) for x, y, z in glass if z == side * 1.555}
        for i in range(9):
            center = (i - 4) * 1.96
            corners = {
                (round(x - center, 4), y) for x, y in panes if abs(x - center) < 0.98
            }
            assert corners == {(dx, y) for dx in (-0.884, 0.884) for y in (2.11, 2.835)}
        extra = {(x, y) for x, y in panes if abs(x) > 8.82}
        assert extra == (
            {(x, y) for x in (9.06, 10.10) for y in (2.107, 2.838)}
            if side > 0
            else set()
        )
        door = [(x * side, y) for x, y, z in glass if z == side * 1.567]
        dx, dy = zip(*door)
        assert (min(dx), max(dx), min(dy), max(dy)) == (10.606, 11.044, 2.1035, 2.8115)
        assert (min(dx), max(dy)) not in door
    # The frosted pane is opaque and opposite the extra vestibule window.
    shell = groups["SHELL_1"]
    for x in (10.044, 10.616):
        assert (x, 2.845, -1.6065) in shell
        assert (-x, 2.845, 1.6065) not in shell
    for end, mid in (("FRONT", -7.95), ("REAR", 7.95)):
        name = "BOGEY_" + end
        assert groups[name]
        for i, axle in enumerate((mid - 1.15, mid + 1.15), 1):
            x, y, _ = zip(*groups[f"{name}_WHEEL_{i}"])
            assert abs((min(x) + max(x)) / 2 - axle) < 1e-5
            assert (min(y), max(y)) == (0, 0.86)
