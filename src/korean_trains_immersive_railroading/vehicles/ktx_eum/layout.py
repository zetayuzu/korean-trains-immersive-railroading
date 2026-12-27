"""KTX-Eum 517. Measure x from the end facing car 1 (cars 1–4) or car 6 (cars 5–6)."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Car:
    number: int
    slots: int
    rows: int
    start: float
    pitch: float
    mass_kg: int

    @property
    def key(self):
        return f"kr_eum_{self.number}"

    @property
    def cab(self):
        return self.number in (1, 6)

    @property
    def pan(self):
        return self.number in (2, 5)

    @property
    def length(self):
        return 26.25 if self.cab else 24.5

    @property
    def pivots(self):
        return (5.75 if self.cab else 3.25, self.length - 3.25)

    @property
    def windows(self):
        return tuple(self.start + i * self.pitch for i in range(self.rows))

    @property
    def door_end(self):
        # Cars 5 and 6 run reversed. Car 5 opens towards 4, not 6.
        return 1 if self.cab or self.number == 5 else -1

    @property
    def doors(self):
        return (self.length - 1.06,) if self.door_end == 1 else (1.06,)

    def side_windows(self, side):
        # The rack replaces the first opening on the A side of car 3.
        return self.windows[1:] if self.number == 3 and side == -1 else self.windows


CARS = (
    Car(1, 46, 12, 8.68, 1.12, 48_000),
    Car(2, 78, 20, 3.03, 0.98, 58_000),
    Car(3, 55, 15, 6.43, 1.01, 53_000),
    Car(4, 74, 19, 4.67, 0.98, 53_000),
    Car(5, 76, 19, 2.83, 0.975, 58_000),
    Car(6, 52, 13, 8.45, 1.04, 48_000),
)


def places(c):
    """Return row number, seat letter and fixture in local order."""
    for row in range(1, c.rows + 1):
        for seat in "ABCD":
            kind = "chair"
            if (c.number == 1 and row == 12 and seat in "AB") or (
                c.number in (2, 4) and row == 1 and seat in "CD"
            ):
                kind = "rack"
            if c.number == 3:
                if row == 1:
                    if seat in "BC":
                        continue
                    kind = "power" if seat == "D" else "rack"
                if row == 2:
                    if seat in "BC":
                        continue
                    kind = "power" if seat == "A" else "wheel"
                if row == 3 and seat in "AB":
                    kind = "wheel"
            yield row, seat, kind
