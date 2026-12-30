"""Exercise the install archive with real geometry and an offline font."""

import json
from io import BytesIO
from pathlib import Path

import pytest
from PIL import Image, PngImagePlugin

from korean_trains_immersive_railroading.fleet import select
from korean_trains_immersive_railroading.ir.archive import (
    STOCK,
    vehicle_files,
    write_stock,
)
from korean_trains_immersive_railroading.pack import META, index, validate


def test_saved_vehicles_keep_their_category_and_id():
    # Taken from the published ZIP. New stock can be added without migrating saves.
    released = json.loads(Path(__file__).with_name("stock-0.1.0.json").read_bytes())
    current = index(select())
    for kind, ids in released.items():
        assert set(ids) <= set(current.get(kind, [])), kind


def test_maum_cabs_and_coaches():
    assert index(select("itx_maum")) == {
        "locomotives": ["kr_maum_1", "kr_maum_4"],
        "passenger": ["kr_maum_2", "kr_maum_3"],
    }


def test_build_selection():
    assert [c.key for c in select("itx_cheongchun")] == [
        f"kr_youth_{n}" for n in range(1, 9)
    ]
    for car in select():
        assert select(car.key) == [car]
    with pytest.raises(ValueError, match="kr_missing"):
        select("kr_missing")


def check(files, cars):
    buf = BytesIO()
    write_stock(buf, files)
    validate(buf, cars)


def sample_pack(build_vehicle, key):
    cars = select(key)
    (car,) = cars
    mesh, tex, definition = build_vehicle(car.key)
    files = {
        STOCK: index(cars),
        "pack.mcmeta": META,
        "LICENSE": Path("LICENSE").read_bytes(),
        "CREDITS.txt": Path(
            "src/korean_trains_immersive_railroading/CREDITS.txt"
        ).read_bytes(),
        **vehicle_files(car.kind, mesh, tex, definition),
    }
    check(files, cars)
    return files, cars


@pytest.fixture(scope="module")
def train(build_vehicle):
    return sample_pack(build_vehicle, "kr_eum_1")


def test_reject_wrong_tank_capacity(build_vehicle):
    files, cars = sample_pack(build_vehicle, "kr_oil_40020")
    path = next(p for p in files if p.endswith("/kr_oil_40020.json"))
    files[path]["tank"]["capacity_l"] = 1
    with pytest.raises(AssertionError, match="capacity_l"):
        check(files, cars)


def test_partial_pack_is_not_a_full_install(train):
    files, _ = train
    with pytest.raises(ValueError, match="stock"):
        check(files, select())


@pytest.mark.parametrize("name", ["LICENSE", "CREDITS.txt"])
def test_missing_or_outdated_notices(train, name):
    files, cars = train
    incomplete = files.copy()
    incomplete.pop(name)
    with pytest.raises(ValueError, match=name):
        check(incomplete, cars)
    with pytest.raises(ValueError, match=name):
        check({**files, name: b"outdated"}, cars)


@pytest.mark.parametrize(
    "changes, error, reason",
    [
        ({"modeler": "unexpected credit"}, ValueError, "modeler"),
        ({"name": "KTX-이음 517 · 11호차 우등실 (IR 디젤)"}, ValueError, "1호차"),
        (
            {"name": "KTX-이음 5170 · 1호차 우등실 (IR 디젤)"},
            ValueError,
            "KTX-이음 517",
        ),
        ({"properties": {"weight_kg": 48}}, AssertionError, "kg"),
        ({"passenger": {"slots": 47}}, AssertionError, "slots"),
    ],
    ids=["credit", "car-number", "set-number", "tonnes", "passenger-limit"],
)
def test_reject_wrong_vehicle_data(train, changes, error, reason):
    files, cars = train
    path = next(p for p in files if p.endswith("/kr_eum_1.json"))
    data = files[path].copy()
    for key, value in changes.items():
        data[key] = {**data[key], **value} if isinstance(value, dict) else value
    with pytest.raises(error, match=reason):
        check({**files, path: data}, cars)


@pytest.mark.parametrize("tag", ["text", "exif"])
def test_reject_texture_metadata(train, tag):
    files, cars = train
    path = next(p for p in files if p.endswith("/texture.png"))
    buf = BytesIO()
    with Image.open(BytesIO(files[path])) as texture:
        if tag == "text":
            info = PngImagePlugin.PngInfo()
            info.add_text("Comment", "sample")
            texture.save(buf, "PNG", pnginfo=info)
        else:
            exif = Image.Exif()
            exif[305] = "sample"
            texture.save(buf, "PNG", exif=exif)
    with pytest.raises(AssertionError, match="Texture metadata"):
        check({**files, path: buf.getvalue()}, cars)
