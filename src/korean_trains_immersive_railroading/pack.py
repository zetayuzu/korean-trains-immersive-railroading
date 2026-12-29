"""One assembly path for the fleet, a family or one vehicle."""

import hashlib
import json
from collections import defaultdict
from importlib.metadata import distribution
from importlib.resources import files
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile

from .fleet import Vehicle, select
from .ir.archive import (
    PACK_NAME,
    STOCK,
    vehicle_files,
    vehicles,
    write_stock,
)

PACKAGE = distribution("korean-trains-immersive-railroading")
VERSION = PACKAGE.version
FONT = "f96298f9fb18e364d2370f4c3ce948ac67a2b61af992d7234bc15c42b033c674"
META = {"pack": {"pack_format": 34, "description": f"{PACK_NAME} · {VERSION}"}}
# Wheels carry LICENSE in dist-info. uv editable installs use the checkout.
NOTICES = {
    "LICENSE": (
        PACKAGE.read_text("licenses/LICENSE")
        or (Path(__file__).resolve().parents[2] / "LICENSE").read_text(encoding="utf-8")
    ).encode(),
    "CREDITS.txt": files("korean_trains_immersive_railroading")
    .joinpath("CREDITS.txt")
    .read_bytes(),
}


def index(cars):
    stock = {}
    for car in cars:
        stock.setdefault(car.kind, []).append(car.key)
    return stock


def validate(archive: Path | BytesIO, cars: list[Vehicle]) -> None:
    if not __debug__:
        raise RuntimeError("Enable assertions for vehicle checks")
    with ZipFile(archive) as z:
        fleet = vehicles(z)
        for name, expected in NOTICES.items():
            if name not in z.namelist() or z.read(name) != expected:
                raise ValueError(f"Missing or outdated {name}")
        if (
            json.loads(z.read(STOCK)) != index(cars)
            or json.loads(z.read("pack.mcmeta")) != META
        ):
            raise ValueError("Unexpected stock or metadata")
        if len(z.namelist()) != 4 * len(cars) + 2 + len(NOTICES):
            raise ValueError("Unexpected resource count")
        checks = defaultdict(dict)
        for car in cars:
            obj, data = fleet[car.key]
            if data.get("pack") != PACK_NAME:
                raise ValueError(f"Unexpected pack name for {car.key}")
            if data.get("modeler") != "-":
                raise ValueError(f"Unexpected modeler for {car.key}")
            checks[car.check][car.key] = (obj, data)
        for check, subset in checks.items():
            try:
                check(z, subset)
            except (AssertionError, KeyError) as exc:
                exc.add_note(f"Checking {', '.join(subset)}")
                raise
    print(f"Checked {len(cars)} vehicle(s)")


def build(font: Path, out: Path, only: str | None = None) -> None:
    cars = select(only)
    if hashlib.sha256(font.read_bytes()).hexdigest() != FONT:
        raise ValueError("Expected NanumGothic-Bold.ttf (see docs/development.md)")
    contents = {"pack.mcmeta": META}
    for car in cars:
        mesh, png, definition = car.build(font)
        if mesh.car != car.key:
            raise ValueError(f"Wrong model for {car.key}")
        contents.update(vehicle_files(car.kind, mesh, png, definition))
    contents.update(NOTICES)
    contents[STOCK] = index(cars)
    buffer = BytesIO()
    write_stock(buffer, contents)
    validate(buffer, cars)
    out.mkdir(parents=True, exist_ok=True)
    suffix = f"-{only}" if only else ""
    output = out / f"{PACKAGE.name}-{VERSION}{suffix}.zip"
    digest = hashlib.sha256(buffer.getbuffer()).hexdigest()
    output.write_bytes(buffer.getbuffer())
    output.with_suffix(".zip.sha256").write_text(f"{digest}  {output.name}\n")
    print(output, digest)
