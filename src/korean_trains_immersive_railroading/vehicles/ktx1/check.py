"""Check the exported head car, including taper, truck pivots and controls."""

from zipfile import ZipFile

from korean_trains_immersive_railroading.ir.archive import Fleet
from korean_trains_immersive_railroading.ir.check import read_model


def check(archive: ZipFile, fleet: Fleet) -> None:
    _, d = fleet["kr_ktx1_pc"]
    assert "042" in d["name"] and "동력차" in d["name"]
    assert d["properties"]["weight_kg"] == 66000
    assert d["era"] == "diesel" and d["properties"]["power_hp"] == 6061
    assert d["passenger"]["slots"] == 2
    png, v, g = read_model(archive, d)
    assert png.size == (512, 512) and png.getextrema()[-1] == (85, 255)
    x, y, z = zip(*v)
    assert (min(x), max(x), min(y), max(y)) == (-11.3035, 11.3035, 0, 4.10)
    assert max(map(abs, z)) < 1.50
    for name in (
        "FRAME_1",
        "ENGINE_BLOCK",
        "FUEL_TANK",
        "CAB_INTERIOR_1",
        "SHELL_2_ALPHA",
        "HEADLIGHT_1_0xFFF4DE",
        "HEADLIGHT_2_0xFFF4DE",
    ):
        assert g[name]
    for truck, center in (("front", -5.8035), ("rear", 8.1965)):
        assert abs(d["pivot"][truck] + center) < 1e-5
        name = "BOGEY_" + truck.upper()
        assert g[name]
        for idx, a in enumerate((center - 1.5, center + 1.5), 1):
            x, y, _ = zip(*g[f"{name}_WHEEL_{idx}"])
            assert abs((min(x) + max(x)) / 2 - a) < 1e-5
            assert (min(y), max(y)) == (0, 0.92)
    for key in (
        "THROTTLE_1",
        "TRAIN_BRAKE_1",
        "REVERSER_1",
        "GAUGE_SPEED_1",
        "GAUGE_SPEED_2",
    ):
        assert g[key] and d["widgets"][key]["ROT"]["DEGREES"]
    # The apex, light panel, windscreen and roof have different gradients.
    last = 0
    for station, low, high in (
        (0, 1, 1.26),
        (1, 1.75, 2.02),
        (2, 2.20, 2.5),
        (3, 2.53, 2.8),
        (4, 2.95, 3.34),
        (5, 3.49, 3.85),
        (6, 3.8, 4.04),
    ):
        crown = max(y for x, y, z in g["SHELL_1"] if abs(x + 11.3035 - station) < 0.10)
        assert low < crown <= high and crown > last, (station, crown)
        last = crown
