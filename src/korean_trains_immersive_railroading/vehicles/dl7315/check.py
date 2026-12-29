"""Check locomotive geometry and controls."""

from zipfile import ZipFile

from korean_trains_immersive_railroading.ir.archive import Fleet
from korean_trains_immersive_railroading.ir.check import check_name, read_model


def check(archive: ZipFile, fleet: Fleet) -> None:
    _, d = fleet["kr_dl7315"]
    check_name(d["name"], "7315호")
    assert d["passenger"]["slots"] == 2
    assert d["properties"]["weight_kg"] == 124000
    assert d["era"] == "diesel" and d["properties"]["throttle_notches"] == 8
    assert d["properties"]["independent_brake"]
    png, vertices, groups = read_model(archive, d)
    assert png.size == (1024, 1024) and png.getextrema()[-1] == (34, 255)
    x, y, z = zip(*vertices)
    assert min(x) == -10.3935 and max(x) == 10.3935 and min(y) == 0 and max(y) == 4.4735
    assert max(map(abs, z)) < 1.8
    for name in (
        "SHELL_1",
        "SHELL_2_ALPHA",
        "HEADLIGHT_1_0xFFF4DE",
        "HEADLIGHT_2_0xFFF4DE",
        "FRAME_1",
        "ENGINE_BLOCK",
        "FUEL_TANK",
        "EXHAUST_1",
        "CAB_INTERIOR_1",
    ):
        assert groups[name]
    for end, center in (("FRONT", 6.2485), ("REAR", -6.2485)):
        assert d["pivot"][end.lower()] == center and groups["BOGEY_" + end]
        for i in range(3):
            x, y, _ = zip(*groups[f"BOGEY_{end}_WHEEL_{i + 1}"])
            assert abs((min(x) + max(x)) / 2 - (-center + (i - 1) * 1.854)) < 1e-5
            assert (min(y), max(y)) == (0, 1.016)
    for key in (
        "THROTTLE",
        "REVERSER",
        "TRAIN_BRAKE",
        "(INDEPENDENT|IND)_BRAKE",
        "GAUGE_SPEED",
    ):
        name = key + "_1"
        assert groups[name.replace("(INDEPENDENT|IND)", "INDEPENDENT")]
        rot = d["widgets"][name]["ROT"]
        assert sum(t * t for t in rot["AXIS"].values()) == 1 and rot["DEGREES"]
    for button in (
        "ENGINE_START_1_TOGGLE",
        "HORN_CONTROL_1_PRESS",
        "BELL_CONTROL_1_TOGGLE",
    ):
        assert any(key.startswith(button) for key in groups)
