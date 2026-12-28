"""368x06. Both end cars face out, the intermediate cars face car 1."""

from dataclasses import dataclass
from math import cos, pi, sin

LOW = 0.375
HIGH = 2.375
FLOOR = 1.1875
PITCH = 0.96


@dataclass(frozen=True)
class Car:
    number: int
    mass_kg: int
    rows: int
    regular: int
    tip_up: int

    @property
    def key(self):
        return f"kr_youth_{self.number}"

    @property
    def serial(self):
        return f"368{(self.number - 1) if self.number < 8 else 9}06"

    @property
    def cab(self):
        return self.number in (1, 8)

    @property
    def bilevel(self):
        return self.number in (4, 5)

    @property
    def pan(self):
        return self.number in (2, 7)

    @property
    def length(self):
        return 21.005 if self.cab else 20.0

    @property
    def pivots(self):
        return (3.505 if self.cab else 3, self.length - 3)

    @property
    def doors(self):
        return (17.5,) if self.cab else (2.5, 17.5)

    @property
    def center(self):
        return {1: 10.75, 3: 11.7, 6: 9.14, 8: 10.75}.get(self.number, 10)

    def seats(self):
        for level in (LOW, HIGH) if self.bilevel else (FLOOR,):
            for i in range(self.rows):
                x = self.center + (i - (self.rows - 1) / 2) * PITCH
                for j, z in enumerate((-1.105, -0.58, 0.58, 1.105)):
                    if self.bilevel and ((i == 0 and j >= 2) or (i == 6 and j < 2)):
                        continue
                    if self.number == 3 and i < 3 and j in (1, 2):
                        continue
                    yield x, level, z


def deck_windows(side):
    # Paired bays alternate with the short pane by the stairs.
    for x, width in ((7.12, 0.706), (8.56, 1.64), (10.48, 1.64), (12.40, 1.64)):
        yield (x if side > 0 else 20 - x), width


CARS = (
    Car(1, 42000, 10, 40, 0),
    Car(2, 49000, 12, 48, 12),
    Car(3, 46000, 9, 30, 6),
    Car(4, 43000, 7, 48, 12),
    Car(5, 43000, 7, 48, 12),
    Car(6, 46000, 10, 40, 6),
    Car(7, 49000, 12, 48, 12),
    Car(8, 42000, 10, 40, 0),
)

WIDTH = 1.56


def roof_section(bilevel):
    base, radius = (4.02, 0.375) if bilevel else (3.375, 0.375)
    return [
        (base + radius * sin(i * pi / 16), WIDTH - radius + radius * cos(i * pi / 16))
        for i in range(9)
    ]
