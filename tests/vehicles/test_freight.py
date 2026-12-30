"""IR uses occupied inventory slots to decide which load groups are visible."""

import pytest


@pytest.mark.parametrize(
    "key, thresholds",
    [
        ("kr_box_70021", [1, 28]),
        ("kr_box_70101", [1]),
        ("kr_open_50051", [1, 18, 36, 54, 72]),
        ("kr_hopper_60051", [1, 18, 36, 54, 72]),
    ],
)
def test_first_occupied_slot_for_each_load_stage(build_vehicle, key, thresholds):
    mesh, _, definition = build_vehicle(key)
    slots = definition["freight"]["slots"]
    levels = sorted(
        int(row.removeprefix("g CARGO_FILL_"))
        for row in mesh.export().splitlines()
        if row.startswith("g CARGO_FILL_")
    )
    assert [
        next(i for i in range(slots + 1) if i * 100 // slots >= pct) for pct in levels
    ] == thresholds


def test_tank_retains_its_save_id_and_capacity(build_vehicle):
    _, _, tank = build_vehicle("kr_oil_40020")
    assert "40026" in tank["name"]
    assert tank["tank"]["capacity_l"] == 54_000
