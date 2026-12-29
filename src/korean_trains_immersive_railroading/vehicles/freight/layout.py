"""Korean four-axle freight stock, metres over couplers and tare in kg."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Wagon:
    key: str
    name: str
    length: float
    mass_kg: int
    pivot: float
    slots: int = 0
    boxes: tuple[str, ...] = ()
    mineral: str = ""
    cast_bogie: bool = False

    @property
    def kind(self):
        return "freight" if self.slots else "tank"


CARS = (
    Wagon("kr_oil_40020", "유조차 40026", 12, 20600, 3.9, cast_bogie=True),
    Wagon("kr_bulk_490556", "벌크시멘트차 490556", 13.16, 22700, 4.38, 27),
    Wagon(
        "kr_box_70021",
        "컨테이너차 70021 · 20 ft × 2",
        13.41,
        18500,
        4.59,
        54,
        ("ocean", "clay"),
    ),
    Wagon(
        "kr_box_70101", "컨테이너차 70101 · 40 ft", 13.41, 17500, 4.59, 54, ("pine",)
    ),
    Wagon(
        "kr_open_50051",
        "일반무개차 50051",
        13.95,
        20500,
        4.65,
        72,
        mineral="ore",
        cast_bogie=True,
    ),
    Wagon(
        "kr_hopper_60051",
        "호퍼형 무개차 60051",
        13,
        23800,
        4.22,
        72,
        mineral="coal",
        cast_bogie=True,
    ),
)
