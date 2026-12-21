"""Verify the built coach, not the generator constants."""

from zipfile import ZipFile

from korean_trains_immersive_railroading.ir.archive import Fleet
from korean_trains_immersive_railroading.ir.check import read_model


def check(archive: ZipFile, fleet: Fleet) -> None:
    _, definition = fleet["kr_mugunghwa_limit"]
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
    glass = groups["SHELL_2_ALPHA"]
    assert len(glass) == 2 * 11 * 4
    for s in (-1, 1):
        panes = {(x * s, y) for x, y, z in glass if z == s * 1.555}
        assert len([x for x, y in panes if y == 2.835]) == 18
        assert {x for x, y in panes if y == 2.735} == {10.435, 10.945}
        assert {x for x, y in panes if y == 2.82} == {-10.60, -10.06}
    for end, mid in (("FRONT", -7.95), ("REAR", 7.95)):
        name = "BOGEY_" + end
        assert groups[name]
        for i, axle in enumerate((mid - 1.25, mid + 1.25), 1):
            x, y, _ = zip(*groups[f"{name}_WHEEL_{i}"])
            assert abs((min(x) + max(x)) / 2 - axle) < 1e-5
            assert (min(y), max(y)) == (0, 0.86)
