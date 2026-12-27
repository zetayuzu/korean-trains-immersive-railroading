"""Set 05. Distances from the cab, or the intermediate end facing car 1."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Car:
    number: int
    mass_kg: int
    slots: int
    rows: int
    start: float
    panes: int
    first_window: float

    @property
    def key(self):
        return f"kr_maum_{self.number}"

    @property
    def cab(self):
        return self.number in (1, 4)

    @property
    def length(self):
        # Coupling planes. TC includes its nose, M has a 250 mm return at each end.
        return 24.85 if self.cab else 23.50

    @property
    def pivots(self):
        rear = self.length - (3.55 + 0.25)
        return rear - 15.90, rear

    @property
    def door(self):
        return self.length - 1.21 if self.cab else 1.21

    def seat_x(self, row):
        return self.start + (self.rows - row if self.number == 4 else row - 1) * 0.98

    def places(self):
        # KORAIL's map is numbered from Seoul. Keep the asymmetric half rows.
        for row in range(1, self.rows + 1):
            for letter in "ABCD":
                if self.number == 1 and row > 13:
                    if row == 14 and letter in "ACD":
                        yield row, letter, "wheel"
                    if row == 15 and letter == "A":
                        yield row, letter, "power"
                elif (self.number == 2 and row == 1 and letter in "CD") or (
                    self.number == 4 and row == 16 and letter in "AB"
                ):
                    yield row, letter, "rack"
                else:
                    yield row, letter, "chair"

    def windows(self):
        return [self.first_window + 1.96 * i for i in range(self.panes)]


# Individual tare estimates sum to the published 205 t set mass.
CARS = (
    Car(1, 48500, 56, 15, 6.25, 7, 6.74),
    Car(2, 54000, 74, 19, 3.44, 9, 4.42),
    Car(3, 54000, 72, 18, 3.86, 9, 4.35),
    Car(4, 48500, 62, 16, 6.25, 8, 6.74),
)
