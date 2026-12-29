"""Exercise selection and inspection on the bytes sent to IR."""

import io
import unittest
from collections import defaultdict
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from PIL import Image

from korean_trains_immersive_railroading.fleet import FAMILIES, select
from korean_trains_immersive_railroading.ir.archive import (
    STOCK,
    vehicle_files,
    write_stock,
)
from korean_trains_immersive_railroading.pack import META, index, validate
from korean_trains_immersive_railroading.vehicles.freight import build as freight


class Assembly(unittest.TestCase):
    def test_catalog_and_selection(self):
        cars = select()
        self.assertEqual(len(cars), 42)
        for family, series in FAMILIES.items():
            self.assertEqual(select(family), series)
            for car in series:
                self.assertEqual(select(car.key), [car])
        self.assertEqual(
            [c.key for c in select("itx_cheongchun")],
            [f"kr_youth_{n}" for n in range(1, 9)],
        )
        with self.assertRaises(ValueError):
            select("unknown")

    def test_install_zip(self):
        # Keep real tank geometry and replace only the font-dependent atlas.
        key = "kr_oil_40020"
        (car,) = select(key)
        png = io.BytesIO()
        Image.new("RGBA", (512, 512), "white").save(png, "PNG")
        with patch.object(
            freight,
            "atlas",
            return_value=(defaultdict(lambda: (1, 1, 2, 2)), png.getvalue()),
        ):
            mesh, tex, d = car.build(Path())
        data = {
            STOCK: index([car]),
            "pack.mcmeta": META,
            "LICENSE": Path("LICENSE").read_bytes(),
            "CREDITS.txt": Path(
                "src/korean_trains_immersive_railroading/CREDITS.txt"
            ).read_bytes(),
            **vehicle_files(car.kind, mesh, tex, d),
        }

        def check(cars):
            buf = io.BytesIO()
            write_stock(buf, data)
            with redirect_stdout(io.StringIO()):
                validate(buf, cars)

        check([car])
        for name in ("LICENSE", "CREDITS.txt"):
            original = data.pop(name)
            with self.assertRaisesRegex(ValueError, name):
                check([car])
            data[name] = b"outdated"
            with self.assertRaisesRegex(ValueError, name):
                check([car])
            data[name] = original
        with self.assertRaises(ValueError):
            check(select())
        path = next(p for p in data if p.endswith(key + ".json"))
        tank = data[path]
        assert isinstance(tank, dict)
        tank["modeler"] = "unexpected credit"
        with self.assertRaises(ValueError):
            check([car])
        tank["modeler"] = "-"
        tank["tank"]["capacity_l"] = 1
        with self.assertRaises(AssertionError):
            check([car])
