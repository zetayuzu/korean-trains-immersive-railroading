"""Two independently pivoting bogies, exposed cabinets and stowed collectors."""

from korean_trains_immersive_railroading.parts.itx_gear import hvac, truck, underframe
from korean_trains_immersive_railroading.parts.pantograph import pantograph


def running_gear(m, c):
    motor = c.number in (2, 4, 5)
    for x, end in zip(c.pivots, ("FRONT", "REAR")):
        truck(m, x, end, motor)
    m.group = "FRAME_1"
    underframe(m, c, motor)
    b = c.length - 0.25
    m.group = "SHELL_1"
    for x in (
        8.97 if c.cab else 9.54 if c.number == 2 else 4.58,
        13.41 if c.number == 5 else b - 4.38,
    ):
        hvac(m, x)
    if c.number in (2, 5):
        pantograph(m.translated((-14 if c.number == 2 else 0.53, 0.155, 0)))
    for x in (5.006, 6.032) if c.cab else (11.22,):
        m.box("iron", x, 3.777, 0, 0.314, 0.061, 0.341)
        m.cylinder("steel", x, 3.87, 0, 0.064, 0.155, True, 8)
        m.cylinder("alloy", x, 3.99, 0, 0.031, 0.143, True, 8)
