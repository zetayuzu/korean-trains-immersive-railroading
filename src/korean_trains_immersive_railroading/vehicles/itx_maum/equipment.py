"""Class 220000 roof and underframe layout."""

from korean_trains_immersive_railroading.parts.itx_bogie import running_bogies
from korean_trains_immersive_railroading.parts.itx_gear import (
    climate_unit,
    collector,
    underframe,
)


def running_gear(m, c):
    motor = not c.cab
    running_bogies(m, c.pivots, motor)
    underframe(m, c, motor)
    m.group = "SHELL_1"
    climate_unit(m, 13.1 if c.cab else 11.75, 2.88)
    if motor:
        collector(m, 4.1 if c.number == 2 else 19.4, 1 if c.number == 2 else -1)
        m.box("iron", 21.12, 3.883, 0, 1, 0.269, 1.4)
        for i in range(6):
            m.box("steel", 20.72 + i * 0.157, 4.041, 0, 0.062, 0.062, 1.427)
    else:
        climate_unit(m, 6.96, 1.048)
        m.box("steel", 5.42, 3.785, 0, 0.341, 0.095, 0.243)
        m.cylinder("alloy", 5.42, 3.896, 0, 0.081, 0.155, True, 10)
