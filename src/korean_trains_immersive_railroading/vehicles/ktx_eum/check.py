"""Verify the exported consist, including bogie ownership and drive controls."""

from zipfile import ZipFile

from korean_trains_immersive_railroading.ir.archive import Fleet
from korean_trains_immersive_railroading.ir.check import check_name, read_model

from .finish import swatch
from .layout import CARS, places


def check(archive: ZipFile, fleet: Fleet) -> None:
    for c in CARS:
        if c.key not in fleet:
            continue
        _, d = fleet[c.key]
        check_name(d["name"], "KTX-이음 517", f"{c.number}호차")
        assert d["properties"]["weight_kg"] == c.mass_kg, (
            f"{c.key}: expected {c.mass_kg} kg"
        )
        im, pts, g = read_model(archive, d)
        assert im.size == (512, 512) and im.getextrema()[-1][0] < 255
        x, y, w = zip(*pts)
        h = c.length / 2
        assert min(y) == 0 and 1.575 <= max(w) <= 1.65 and min(w) == -max(w)
        assert (min(x), max(x)) == (-h, h)
        assert not any(d["couplers"].values())
        assert max(y) > 4.4 if c.pan else max(y) < 4.3
        assert g["SHELL_2_ALPHA"] and g["FRAME_1"]
        assert sum(t != "rack" for _, _, t in places(c)) == d["passenger"]["slots"], (
            f"{c.key}: passenger slots do not match the seating plan"
        )
        for side, x0 in zip(("front", "rear"), c.pivots, strict=True):
            tag = "BOGEY_" + side.upper()
            assert g[tag] and d["pivot"][side] == h - x0
            for i, dx in enumerate((-1.5, 1.5), 1):
                xx, yy, _ = zip(*g[f"{tag}_WHEEL_{i}"])
                assert abs((max(xx) + min(xx)) / 2 - (x0 - h + dx)) < 0.00001
                assert (min(yy), max(yy)) == (0, 0.92)
        if c.cab:
            assert d["properties"]["multi_unit_capable"] and g["CAB_INTERIOR_1"]
            assert g["ENGINE_BLOCK"] and g["FUEL_TANK"]
            # The inherited instrument atlas also has unused translucent paint.
            u, v = swatch("wind")
            assert 0 < im.getpixel((u + 16, v + 12))[3] <= 85
            for i in (1, 2):
                assert g[f"HEADLIGHT_{i}_0xFFF4DE"]
            for key in (
                "THROTTLE_1",
                "REVERSER_1",
                "TRAIN_BRAKE_1",
                "GAUGE_SPEED_1",
                "GAUGE_SPEED_2",
            ):
                pivot = d["widgets"][key]["ROT"]["POINT"]
                bounds = tuple(zip(*g[key]))
                assert all(
                    min(values) - 0.011 <= pivot[axis] <= max(values) + 0.011
                    for values, axis in zip(bounds, "XYZ")
                )
        else:
            assert "era" not in d
