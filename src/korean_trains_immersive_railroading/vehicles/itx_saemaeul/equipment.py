"""Two independently pivoting bogies, exposed cabinets and stowed collectors."""

from korean_trains_immersive_railroading.geometry.mesh import SIDES
from korean_trains_immersive_railroading.parts.itx_bogie import running_bogies
from korean_trains_immersive_railroading.parts.itx_gear import (
    climate_unit,
    collector,
    underframe,
)


def running_gear(m, c):
    motor = c.number in (2, 4, 5)
    running_bogies(m, c.pivots, motor)
    m.group = "FRAME_1"
    if c.cab:
        for s in SIDES:
            for dx in (-0.21, 0.21):
                m.box("steel", 4.25 + dx, 0.803, s * 1.49, 0.032, 0.482, 0.067, -0.057)
            for y in (0.58, 0.79):
                m.box("alloy", 4.25, y, s * 1.49, 0.451, 0.042, 0.154)
    underframe(m, c, motor)
    b = c.length - 0.25
    m.group = "SHELL_1"
    for x in (
        8.97 if c.cab else 9.54 if c.number == 2 else 4.58,
        13.41 if c.number == 5 else b - 4.38,
    ):
        climate_unit(m, x, 1.95)
        for side in SIDES:
            m.cylinder("iron", x + side * 0.844, 4.119, 0, 0.564, 0.029, True, 24)
            for i in range(-5, 6):
                m.box(
                    "nickel",
                    x + side * 0.844 + i * 0.096,
                    4.145,
                    0,
                    0.04,
                    0.024,
                    1.09 - 0.021 * i * i,
                )
    if c.number in (2, 5):
        collector(m, 3.94 if c.number == 2 else 19.56, 1 if c.number == 2 else -1)
    for x in (5.006, 6.032) if c.cab else (11.22,):
        m.box("iron", x, 3.777, 0, 0.314, 0.061, 0.341)
        m.cylinder("steel", x, 3.87, 0, 0.064, 0.155, True, 8)
        m.cylinder("alloy", x, 3.99, 0, 0.031, 0.143, True, 8)
