"""Bind each IR ID to its builder and its series checks in archive order."""

from collections.abc import Callable
from dataclasses import dataclass
from functools import partial
from pathlib import Path
from zipfile import ZipFile

from .ir.archive import BuiltVehicle, Fleet
from .vehicles.dl7315 import build as diesel
from .vehicles.dl7315.check import check as check_diesel
from .vehicles.freight import build as freight
from .vehicles.freight.check import check as check_freight
from .vehicles.freight.layout import CARS as FREIGHT
from .vehicles.itx_cheongchun import build as youth
from .vehicles.itx_cheongchun.check import check as check_youth
from .vehicles.itx_cheongchun.layout import CARS as YOUTH
from .vehicles.itx_maum import build as maum
from .vehicles.itx_maum.check import check as check_maum
from .vehicles.itx_maum.layout import CARS as MAUM
from .vehicles.itx_saemaeul import build as itx
from .vehicles.itx_saemaeul.check import check as check_itx
from .vehicles.itx_saemaeul.layout import CARS as ITX
from .vehicles.ktx1 import build as power
from .vehicles.ktx1.check import check as check_power
from .vehicles.ktx1.trailers import build as trailers
from .vehicles.ktx1.trailers.check import check as check_trailer
from .vehicles.ktx1.trailers.layout import COACHES
from .vehicles.ktx_eum import build as eum
from .vehicles.ktx_eum.check import check as check_eum
from .vehicles.ktx_eum.layout import CARS as EUM
from .vehicles.mugunghwa import build as mugunghwa
from .vehicles.mugunghwa.check import check as check_mugunghwa
from .vehicles.saemaeul import build as saemaeul
from .vehicles.saemaeul.check import check as check_saemaeul


@dataclass(frozen=True)
class Vehicle:
    key: str
    kind: str
    build: Callable[[Path], BuiltVehicle]
    check: Callable[[ZipFile, Fleet], None]


def multiple_unit(cars, build, check):
    for c in cars:
        yield Vehicle(
            c.key, "locomotives" if c.cab else "passenger", partial(build, c=c), check
        )


FAMILIES = {
    "dl7315": [Vehicle(diesel.STOCK, "locomotives", diesel.build, check_diesel)],
    "saemaeul": [Vehicle(saemaeul.CAR, "passenger", saemaeul.build, check_saemaeul)],
    "mugunghwa": [
        Vehicle(mugunghwa.CAR, "passenger", mugunghwa.build, check_mugunghwa)
    ],
    "ktx1": [
        Vehicle(power.CAR, "locomotives", power.build, check_power),
        *(
            Vehicle(
                key,
                "passenger",
                partial(trailers.build, key=key, c=c),
                check_trailer,
            )
            for key, c in COACHES.items()
        ),
    ],
    "itx_saemaeul": list(multiple_unit(ITX, itx.build, check_itx)),
    "ktx_eum": list(multiple_unit(EUM, eum.build, check_eum)),
    "itx_cheongchun": list(multiple_unit(YOUTH, youth.build, check_youth)),
    "itx_maum": list(multiple_unit(MAUM, maum.build, check_maum)),
    "freight": [
        Vehicle(c.key, c.kind, partial(freight.build, car=c), check_freight)
        for c in FREIGHT
    ],
}


def select(only: str | None = None) -> list[Vehicle]:
    cars = [
        c
        for name, family in FAMILIES.items()
        for c in family
        if only in (None, name, c.key)
    ]
    if not cars or len({c.key for c in cars}) != len(cars):
        raise ValueError(f"Unknown selection or duplicate vehicle ID: {only}")
    return cars
