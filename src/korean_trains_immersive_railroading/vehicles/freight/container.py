"""Empty skeletal flat and sequential ISO loads, with outward-facing locks."""

from korean_trains_immersive_railroading.geometry.mesh import SIDES
from korean_trains_immersive_railroading.parts.coach import sign


def unit(m, col, length, door):
    # Cargo lives entirely in its own IR group, including the marks and hinges.
    h = length / 2
    y = 2.46
    m.box(col, 0, y, 0, length - 0.19, 2.472, 2.337)
    m.box(col + "+", 0, 3.712, 0, length - 0.063, 0.075, 2.356)
    count = 24 if length < 7 else 48
    for i in range(count):
        x = ((i + 0.5) / count - 0.5) * (length - 0.35)
        m.box(col + "+", x, 3.764, 0, 0.096, 0.032, 2.089)
        for s in SIDES:
            m.box(col, x, y, s * 1.187, 0.127, 2.398, 0.062)
            m.box(col + "-", x - 0.064, y, s * 1.189, 0.026, 2.398, 0.042)
    for s in SIDES:
        for yy in (1.246, 3.683):
            m.box(
                col + "-" if yy < 2 else col + "+",
                0,
                yy,
                s * 1.167,
                length,
                0.143,
                0.105,
            )
            m.box(col, s * (h - 0.052), yy, 0, 0.095, 0.143, 2.36)
            for k in SIDES:
                m.box("steel", s * (h - 0.064), yy, k * 1.154, 0.15, 0.151, 0.151)
                m.box("black", s * (h - 0.063), yy, k * 1.233, 0.072, 0.055, 0.012)
        for k in SIDES:
            m.box(col + "-", k * (h - 0.077), y, s * 1.153, 0.146, 2.365, 0.142)
            m.box("gold", k * (h - 0.192), 3.534, s * 1.214, 0.137, 0.102, 0.021)
        sign(
            m,
            "mark" + col,
            -s * length * 0.086,
            2.756,
            s * 1.222,
            2.84 if length < 7 else 4.66,
            0.808 if length < 7 else 1.326,
        )
        sign(m, "code" + col, s * (h - 0.836), 3.462, s * 1.223, 1.021, 0.151)
        m.box(col, door * (h - 0.065), y, s * 0.544, 0.11, 2.319, 1.067)
        for j in range(4):
            m.box(
                col + "-",
                door * (h - 0.003),
                1.588 + j * 0.534,
                s * 0.53,
                0.019,
                0.342,
                0.869,
            )
            m.box(
                "rail",
                door * (h + 0.018),
                1.535 + j * 0.583,
                s * 1.029,
                0.067,
                0.092,
                0.239,
            )
        for k in (0.252, 0.855):
            m.box("rail", door * (h + 0.048), y, s * k, 0.06, 2.299, 0.052)
            for yy in (1.427, 2.579, 3.488):
                m.box("steel", door * (h + 0.053), yy, s * k, 0.095, 0.093, 0.122)
            m.box(
                "light", door * (h + 0.101), 1.978, s * (k - 0.099), 0.049, 0.055, 0.25
            )
    # The right-hand door carries the box ID and size code between the rods.
    x = door * (h + 0.011)
    for label, height, width in (("code" + col, 3.31, 0.49), ("type", 3.16, 0.245)):
        a = -door * (0.305 + width)
        b = -door * 0.305
        m.face(
            label,
            (x, height, b),
            (x, height, a),
            (x, height + 0.106, a),
            (x, height + 0.106, b),
        )
    for j in range(-4, 5):
        m.box(col, -door * (h - 0.065), y, j * 0.228, 0.096, 2.358, 0.124)


def containers(m, car):
    if len(car.boxes) == 1:
        m.group = "CARGO_FILL_1"
        unit(m, car.boxes[0], 12.192, -1)
    else:
        # Align the outside corner castings with those on the 40 ft load.
        offset = (12.192 - 6.058) / 2
        for s, col, percent in zip(SIDES, car.boxes, (1, 51), strict=True):
            m.group = f"CARGO_FILL_{percent}"
            unit(m.translated((s * offset, 0, 0)), col, 6.058, s)
