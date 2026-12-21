"""07 set. X increases from the cab, or from the end towards car 1."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Car:
    number: int
    serial: int
    mass_kg: int
    slots: int
    rows: int
    start: float

    @property
    def key(self):
        return f"kr_itx_{self.number}"

    @property
    def cab(self):
        return self.number in (1, 6)

    @property
    def length(self):
        return 24.505 if self.cab else 23.50

    @property
    def pivots(self):
        return (5.44 if self.cab else 3.20, self.length - 3.20)

    @property
    def door(self):
        return self.length - 1.26 if self.cab else 1.26

    def seat_x(self, row):
        return (
            self.start + ((self.rows - row) if self.number == 6 else (row - 1)) * 0.98
        )

    def places(self):
        for row in range(1, self.rows + 1):
            for letter in "ABCD":
                kind = "chair"
                if (self.number == 1 and row == 15 and letter in "CD") or (
                    self.number not in (1, 3) and row == 1 and letter in "AB"
                ):
                    kind = "rack"
                if self.number == 3 and (row < 3 or row == 3 and letter in "CD"):
                    kind = {
                        (1, "A"): "power",
                        (2, "A"): "wheel",
                        (2, "D"): "power",
                        (3, "D"): "wheel",
                    }.get((row, letter))
                    if not kind:
                        continue
                yield row, letter, kind

    def windows(self, s):
        # One pair of rows per large pane. The end rack replaces half a bay.
        xs = sorted(
            {
                self.seat_x(r)
                for r, l, k in self.places()
                if k != "rack" and (l in "AB") == (s < 0 if self.number != 6 else s > 0)
            }
        )
        if not self.cab and len(xs) % 2:
            yield xs.pop(0), 0.79
        while len(xs) > 1:
            yield (xs.pop(0) + xs.pop(0)) / 2, 1.56
        if xs:
            yield xs[0], 0.79


CARS = (
    Car(1, 210709, 44800, 58, 15, 6.4475),
    Car(2, 210755, 48700, 74, 19, 3.34),
    Car(3, 210704, 37000, 50, 14, 6.22),
    Car(4, 210753, 46600, 62, 16, 5.12),
    Car(5, 210752, 48600, 74, 19, 3.34),
    Car(6, 210701, 44800, 58, 15, 6.4475),
)
