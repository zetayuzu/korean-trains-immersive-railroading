"""Cast and welded side frames, brake gear, bolsters and end sills."""

from korean_trains_immersive_railroading.geometry.mesh import SIDES
from korean_trains_immersive_railroading.parts.coach import sign, wheelset
from korean_trains_immersive_railroading.parts.markings import relief


def springs(m, x, y, z):
    m.box("dark", x, y, z, 0.134, 0.236, 0.116)
    for j in range(4):
        m.box("axle", x, y + (j - 1.5) * 0.059, z, 0.161, 0.029, 0.154)


def side_frame(m, s, axle, welded):
    z = s * 1.055
    # The open truss carries the bolster on a central nest on the cast truck.
    # The welded truck has a dipped transom and springs flanking each journal.
    if welded:
        m.box("steel", 0, 0.795, z, 2.89, 0.068, 0.237)
        m.box("iron", 0, 0.465, z, 0.42, 0.135, 0.201)
        m.box("iron", 0, 0.283, z, 0.378, 0.248, 0.174)
        m.box("steel", 0, 0.626, z, 0.348, 0.178, 0.169)
    else:
        m.box("iron", 0, 0.689, z, 1.818, 0.109, 0.203)
        m.box("steel", 0, 0.751, z, 1.712, 0.035, 0.227)
        m.box("iron", 0, 0.188, z, 0.62, 0.153, 0.209)
        m.box("steel", 0, 0.555, z, 0.558, 0.114, 0.239)
        for dx in (-0.17, 0, 0.17):
            springs(m, dx, 0.382, s * 1.117)
    for k in SIDES:
        x = k * axle
        if welded:
            m.box("iron", k * 0.38, 0.562, z, 0.206, 0.288, 0.195, k * 0.462)
            m.box("iron", x, 0.703, z, 1.02, 0.121, 0.196)
            m.box("steel", x, 0.272, z, 0.845, 0.068, 0.203)
            for dx in SIDES:
                springs(m, x + dx * 0.315, 0.42, s * 1.094)
                m.box("iron", x + dx * 0.323, 0.585, z, 0.21, 0.114, 0.214)
                m.box("iron", x + dx * 0.448, 0.453, z, 0.065, 0.379, 0.16, dx * 0.093)
        else:
            m.box("iron", k * 0.478, 0.39, z, 0.179, 0.439, 0.188, k * 0.47)
            m.box("steel", k * 0.333, 0.45, z, 0.098, 0.391, 0.199, k * 0.045)
            m.box("iron", x, 0.624, z, 0.381, 0.163, 0.197, -k * 0.098)
        m.box("iron", x, 0.472, z, 0.315, 0.372, 0.204)
        m.box("dark", x, 0.439, s * 1.158, 0.299, 0.301, 0.059)
        # Hang the brake shoe clear of the tread.
        m.box("rust", x + k * 0.478, 0.482, s * 0.757, 0.075, 0.201, 0.112, -k * 0.016)
        m.box("steel", x + k * 0.47, 0.586, s * 0.69, 0.064, 0.079, 0.182)


def truck(m, c, direction, tag):
    m = m.translated((direction * c.pivot, 0, 0))
    axle = 0.838 if c.cast_bogie else 0.9
    for i, x in enumerate((-axle, axle), 1):
        m.group = f"{tag}_WHEEL_{i}"
        wheelset(m, x)
    m.group = tag
    m.box("iron", 0, 0.68, 0, 0.46, 0.24, 2.32)
    m.cylinder("dark", 0, 0.815, 0, 0.247, 0.03, True)
    for k in SIDES:
        m.box("iron", k * (axle + 0.47), 0.586, 0, 0.058, 0.07, 1.411)
        m.box("iron", k * (axle + 0.47), 0.611, k * 0.415, 0.073, 0.089, 0.095)
        m.box(
            "steel",
            k * (axle + 0.47) / 2,
            0.621,
            k * 0.415,
            axle + 0.47,
            0.046,
            0.042,
        )
    for s in SIDES:
        side_frame(m, s, axle, not c.cast_bogie)
        for k in SIDES:
            bearing(m, k * axle, s)


def bearing(m, x, s):
    m.cylinder("axle", x, 0.43, s * 1.213, 0.142, 0.07, steps=10)
    m.cylinder("iron", x, 0.43, s * 1.26, 0.095, 0.043, steps=8)
    for dx, dy in ((0, 0.05), (0.043, -0.03), (-0.043, -0.03)):
        m.box("rim", x + dx, 0.43 + dy, s * 1.29, 0.033, 0.033, 0.024)


def frame(m, c):
    h = c.length / 2
    for s, tag in zip(SIDES, ("FRONT", "REAR"), strict=True):
        truck(m, c, s, "BOGEY_" + tag)
    vessel = not (c.boxes or c.mineral)
    paint = "bed" if c.boxes else "iron" if c.slots else "oil-"
    if vessel:
        for s in SIDES:
            m.box(paint, 0, 1.023, s * 1.172, c.length - 1.07, 0.168, 0.14)
            m.box("steel", 0, 1.098, s * 1.169, c.length - 1.04, 0.043, 0.211)
            m.box("iron", s * (h / 2 + 0.32), 0.925, 0, h - 1.49, 0.19, 0.54)
    else:
        m.box("iron", 0, 0.925, 0, c.length - 0.85, 0.19, 0.54)
    for s in SIDES:
        m.box(paint, s * c.pivot, 1, 0, 0.44, 0.195, 2.62)
        m.box(paint, s * (h - 0.58), 1, 0, 0.25, 0.29, 2.67)
        m.box("dark", s * (h - 0.35), 0.855, 0, 0.42, 0.175, 0.225)
        m.box("iron", s * (h - 0.135), 0.86, s * 0.05, 0.27, 0.253, 0.28)
        m.box("steel", s * (h - 0.077), 0.86, -s * 0.114, 0.144, 0.193, 0.121)
        m.box("black", s * (h - 0.35), 0.634, s * 0.32, 0.06, 0.451, 0.067, s * 0.252)
        m.box("rust", s * (h - 0.22), 0.419, s * 0.32, 0.11, 0.086, 0.092)
        for k in SIDES:
            m.box("steel", s * (h - 0.43), 1.02, k * 1.147, 0.055, 0.209, 0.177)
            m.box("red", s * (h - 0.39), 1.02, k * 1.147, 0.031, 0.118, 0.128)
        # Centre the flatcar steps on the end sill to clear the turning truck.
        step = h - (0.58 if c.boxes else 0.71)
        for dx in (-0.155, 0.155):
            m.box("white", s * (step + dx), 0.753, s * 1.389, 0.042, 0.697, 0.045)
        for j in range(2):
            m.box("rail", s * step, 0.42 + j * 0.31, s * 1.374, 0.356, 0.055, 0.162)
        if vessel:
            x = 1.8 * s
            m.cylinder("steel", x, 0.777, s * 0.666, 0.162, 1.112, longitudinal=True)
            for dx in SIDES:
                m.box("dark", x + dx * 0.369, 0.783, s * 0.666, 0.092, 0.372, 0.336)
            m.box("rust", 0, 0.899, s * 0.989, 4.73, 0.057, 0.063)
            continue
        if c.mineral:
            # Air reservoir, retaining straps and brake linkage between the trucks.
            x = s * 1.12
            m.cylinder("steel", x, 0.741, s * 0.706, 0.177, 1.31, longitudinal=True)
            for k in SIDES:
                m.box("iron", x + k * 0.423, 0.778, s * 0.706, 0.091, 0.448, 0.382)
                m.cylinder(
                    "iron",
                    x + k * 0.659,
                    0.741,
                    s * 0.706,
                    0.09,
                    0.05,
                    longitudinal=True,
                )
            m.box("steel", s * 1.961, 0.76, s * 0.594, 0.09, 0.079, 0.951)
            m.box("iron", s * 1.961, 0.878, s * 1.01, 0.13, 0.323, 0.114)
            m.box("rust", x, 0.782, s * 1.038, 1.78, 0.05, 0.05)
            m.box("iron", s * 0.26, 0.86, s * 1.038, 0.074, 0.219, 0.088)
            m.box("steel", s * 0.26, 0.99, s * 1.038, 0.51, 0.078, 0.106)
            m.box("iron", s * 2.56, 0.807, s * 0.156, 1.17, 0.061, 0.073)
    if c.boxes:
        flatcar(m, c)
        return
    for i in range(-5, 6):
        if vessel and i == 0:
            continue
        m.box(paint, i * 1.036, 1.013, 0, 0.139, 0.154, 2.434)


def flatcar(m, c):
    # The shallow ends clear the rotating trucks. Only the midspan drops
    # below the frame of the truck, with two long openings on each side.
    m.box("bed", 0, 1.072, 0, 12.25, 0.097, 0.49)
    for s in SIDES:
        z = s * 1.249
        m.box("edge", 0, 1.102, z, 12.38, 0.063, 0.22)
        m.box("bed", 0, 0.967, z, 12.18, 0.21, 0.1)
        m.box("edge", 0, 0.549, z, 4.18, 0.058, 0.194)
        m.box("bed", 0, 0.597, z, 4.16, 0.048, 0.1)
        m.box("bed", 0, 0.741, z, 0.36, 0.241, 0.1)
        for k in SIDES:
            m.box("bed", k * 1.914, 0.741, z, 0.34, 0.241, 0.1)
            m.box("edge", k * 4.53, 0.888, z, 3.16, 0.05, 0.2)
            m.box("edge", k * 2.519, 0.719, z, 0.124, 0.394, 0.201, k * 0.94)
            # Taper from the full-depth web to the end sill.
            web = [
                (k * 2.08, 0.55),
                (k * 2.98, 0.898),
                (k * 2.98, 1.07),
                (k * 2.08, 1.07),
            ]
            faces = [[(x, y, z + dz) for x, y in web] for dz in (-0.051, 0.051)]
            m.join("bed", *faces, reverse=k < 0)
            for side, face in zip(SIDES, faces, strict=True):
                m.face("bed", *face, reverse=side != k)
            for x in (3.04, c.pivot, 5.65):
                m.box("edge", k * x, 0.986, z, 0.063, 0.174, 0.193)
            for x in (0.19, 1.74):
                m.box("edge", k * x, 0.82, z, 0.06, 0.5, 0.18)
            for x, rake in ((0.22, 0.065), (1.7, -0.065)):
                m.box("bed", k * x, 0.65, z, 0.071, 0.068, 0.098, -k * rake)
                m.box("bed", k * x, 0.83, z, 0.071, 0.068, 0.098, k * rake)
        relief(m, (-s * 0.963, 0.969, s * 1.30), 1.13, "light", side=s)
        sign(m, "number", s * 0.968, 0.967, s * 1.302, 1.12, 0.206)
        sign(m, "weight", s * 3.77, 0.988, s * 1.302, 0.72, 0.136)

        # Deck panels over each truck, with openings beside the centre sill.
        m.box("bed", s * c.pivot, 1.103, 0, 1.62, 0.048, 2.41)
        m.box("bed", s * 5.92, 1.102, 0, 0.55, 0.052, 2.43)
        for x in (0.16, 2.05, 3.04, 5.61):
            m.box("bed", s * x, 1.02, 0, 0.167, 0.194, 2.45)
        for k in SIDES:
            m.box("bed", s * 6.04, 0.99, k * 1.316, 0.39, 0.232, 0.075)
            m.face(
                "gold",
                (s * 5.88, 0.882, k * 1.367),
                (s * 6.227, 0.882, k * 1.367),
                (s * 6.227, 1.119, k * 1.367),
                reverse=s != k,
            )
            m.box("white", s * 5.33, 0.99, k * 1.301, 0.251, 0.057, 0.014)
            m.box("gold", s * 6.032, 1.144, k * 1.154, 0.169, 0.052, 0.18)
            if len(c.boxes) == 2:
                m.box("gold", s * 0.102, 1.143, k * 1.154, 0.164, 0.054, 0.18)
        # Step brackets, end grab and the release lever beside the coupler.
        m.box("bed", s * 6.125, 0.908, s * 1.364, 0.398, 0.06, 0.113)
        m.box("white", s * 6.276, 1.117, s * 0.874, 0.041, 0.04, 0.483)
        for dz in (0.65, 1.098):
            m.box("white", s * 6.246, 1.063, s * dz, 0.1, 0.124, 0.04)
        m.box("steel", s * 6.297, 0.86, -s * 0.78, 0.044, 0.045, 0.964)
        m.box("gold", s * 6.295, 0.808, -s * 1.239, 0.049, 0.146, 0.051)
        m.box("iron", s * 6.25, 0.891, -s * 0.983, 0.118, 0.088, 0.065)

        # Air reservoirs and pipes visible through the deck.
        x = s * 0.95
        m.cylinder("steel", x, 0.835, s * 0.62, 0.153, 1.24, longitudinal=True)
        for dx in SIDES:
            m.box("dark", x + dx * 0.414, 0.86, s * 0.621, 0.083, 0.346, 0.334)
        m.box("rust", 0, 0.88, s * 0.94, 4.66, 0.052, 0.062)
        m.box("iron", s * 2.234, 0.91, s * 0.941, 0.54, 0.28, 0.418)
