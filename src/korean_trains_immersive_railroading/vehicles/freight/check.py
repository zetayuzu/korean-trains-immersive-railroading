"""Verify stock roles, assembly groups, running gear and IR load display."""

import math
from zipfile import ZipFile

from korean_trains_immersive_railroading.ir.archive import Fleet
from korean_trains_immersive_railroading.ir.check import read_model

from .layout import CARS


def check(archive: ZipFile, fleet: Fleet) -> None:
    for c in CARS:
        if c.key not in fleet:
            continue
        obj, d = fleet[c.key]
        assert d["name"] == c.name
        assert d["passenger"]["slots"] == 0
        assert f"/{c.kind}/" in obj
        assert d["properties"]["weight_kg"] == c.mass_kg
        assert ("tank" in d) != ("freight" in d)
        if c.slots:
            assert d["freight"] == {
                "slots": c.slots,
                "width": 12 if c.mineral else 9,
                "cargo": ["all"],
            }
            assert d["show_current_load_only"] == bool(c.mineral)
        else:
            assert d["tank"]["capacity_l"] == 54000, (
                f"{c.key}: unexpected tank capacity_l {d['tank']['capacity_l']}"
            )
        image, points, groups = read_model(archive, d)
        assert image.size == (512, 512)
        assert groups["FRAME_1"] and groups["SHELL_1"]
        x, y, w = zip(*points)
        assert (
            min(x) == -c.length / 2
            and max(x) == c.length / 2
            and not any(d["couplers"].values())
        )
        assert min(y) == 0 and max(y) < 4.55
        assert -1.55 <= min(w) < -1.3 and 1.3 < max(w) <= 1.55
        half = 0.838 if c.cast_bogie else 0.9
        for name, s in (("front", -1), ("rear", 1)):
            tag = "BOGEY_" + name.upper()
            assert groups[tag] and d["pivot"][name] == -s * c.pivot
            for n, dx in enumerate((-half, half), 1):
                xx, yy, _ = zip(*groups[f"{tag}_WHEEL_{n}"])
                assert abs((min(xx) + max(xx)) / 2 - (s * c.pivot + dx)) < 0.00001
                assert (min(yy), max(yy)) == (0, 0.86)
        # Only cast components contribute to the standard-gauge steel cost.
        steel = sum(
            math.ceil(0.6 * math.prod(max(a) - min(a) for a in zip(*pts)))
            for key, pts in groups.items()
            if key.startswith(("BOGEY_", "FRAME_"))
        )
        if c.boxes:
            assert steel == 35
        elif c.mineral:
            assert steel == (35 if c.mineral == "ore" else 34)
        else:
            assert steel == (34 if c.slots else 33)
            assert max(y) == (3.951 if c.slots else 4.446)
        loads = {key for key in groups if key.startswith("CARGO_")}
        if c.mineral:
            levels = [f"CARGO_FILL_{pct}" for pct in (1, 25, 50, 75, 100)]
            assert loads == set(levels)
            coal = c.mineral == "coal"
            last = 0
            for key in levels:
                xx, yy, zz = zip(*groups[key])
                assert min(yy) > 1.10 and last < max(yy)
                last = max(yy)
                if coal:
                    assert max(map(abs, zz)) < 1.348
                    assert all(
                        abs(x) < 5.15 and abs(x - round(x / 2.6) * 2.6) > 0.0445
                        for x in xx
                    )
                else:
                    assert max(map(abs, zz)) < 1.296 and max(map(abs, xx)) < 6.2775
            rim = max(pt[1] for pt in groups["SHELL_1"])
            assert max(v[1] for v in groups[levels[1]]) < rim < last
        else:
            assert loads == set(("CARGO_FILL_1", "CARGO_FILL_51")[: len(c.boxes)])
        if c.boxes:
            deck = max(
                y for key, pts in groups.items() if key not in loads for _, y, _ in pts
            )
            assert 1.16 < deck < 1.3
            for key in loads:
                xx, yy, zz = zip(*groups[key])
                assert deck <= min(yy) < deck + 0.002
                assert max(yy) > 3.72 and max(map(abs, zz)) < 1.25
                if len(loads) == 2:
                    assert max(xx) < 0 if key == "CARGO_FILL_1" else min(xx) > 0
