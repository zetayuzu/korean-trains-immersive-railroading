"""KTX-I after the 2017 conversion of car 5. All dimensions in metres."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Coach:
    name: str
    seats: int
    number: int = 0
    motor: bool = False
    bridge: bool = False
    end_window: bool = False

    @property
    def door(self):
        return -self.half + (6.105 if self.motor else 2.946)

    @property
    def windows(self):
        """Centres and widths including the stepped blue surround, estimated from set 040."""
        # Car 2 has a blank bay next to the accessible vestibule.
        first = 1 if self.number == 2 else 0
        panes = [(self.door + 1.735 + i * 2.154, 1.855) for i in range(first, 6)]
        if self.end_window:
            panes.append((self.door + 14.16, 0.848))
        return panes

    @property
    def first(self):
        return self.number in (2, 3, 4)

    @property
    def half(self):
        return 21.845 / 2 if self.motor else 18.7 / 2

    @property
    def front(self):
        # The outer powered bogie sits inboard of the power car coupling.
        return 18.3 - self.half if self.motor else self.half


COACHES = {
    "kr_ktx1_end": Coach("1·18 동력객차", 56, motor=True),
    "kr_ktx1_t02": Coach("2 특실", 25, 2),
    "kr_ktx1_t03": Coach("3 특실", 35, 3, end_window=True),
    "kr_ktx1_t04": Coach("4 특실", 32, 4),
    "kr_ktx1_t05": Coach("5 순방향 일반실", 55, 5, end_window=True),
    "kr_ktx1_std": Coach("6·8·11·13·15·17 일반실", 60),
    "kr_ktx1_std_short": Coach("7·9·12·14·16 일반실 · 끝창", 60, end_window=True),
    "kr_ktx1_t10": Coach("10 양대차 일반실", 60, 10, bridge=True, end_window=True),
}

# Minus means place facing the other way. Only T10 carries two Jacobs bogies.
FORMATION = (
    "end",
    "t02",
    "t03",
    "t04",
    "t05",
    *("std", "std_short") * 2,
    "-t10",
    *("-std", "-std_short") * 3,
    "-std",
    "-end",
)
