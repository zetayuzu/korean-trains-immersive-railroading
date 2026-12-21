"""Barber-style cast side frames, brake gear, bolsters and end sills."""

from korean_trains_immersive_railroading.geometry.mesh import SIDES
from korean_trains_immersive_railroading.parts.coach import sign, wheelset


def truck(m, pivot, tag):
    m = m.translated((pivot, 0, 0))
    for i, x in enumerate((-0.9, 0.9), 1):
        m.group = f"{tag}_WHEEL_{i}"
        wheelset(m, x)
    m.group = tag
    m.box("iron", 0, 0.68, 0, 0.46, 0.24, 2.32)
    m.box("dark", 0, 0.856, 0, 0.53, 0.15, 1.72)
    for s in SIDES:
        z = s * 1.04
        m.box("iron", 0, 0.72, z, 2.28, 0.146, 0.208)
        m.box("steel", 0, 0.80, z, 1.76, 0.045, 0.23)
        m.box("iron", 0, 0.285, z, 0.75, 0.134, 0.21)
        for k in SIDES:
            m.box("steel", k * 0.57, 0.433, z, 0.21, 0.39, 0.19, k * 0.45)
            m.box("iron", k * 0.925, 0.579, z, 0.427, 0.25, 0.203)
            m.box("dark", k * 0.9, 0.453, s * 1.14, 0.37, 0.332, 0.128)
            m.cylinder("axle", k * 0.9, 0.43, s * 1.213, 0.142, 0.07, steps=10)
            m.cylinder("iron", k * 0.9, 0.43, s * 1.26, 0.095, 0.043, steps=8)
            for dx, dy in ((0, 0.05), (0.043, -0.03), (-0.043, -0.03)):
                m.box("rim", k * 0.9 + dx, 0.43 + dy, s * 1.29, 0.033, 0.033, 0.024)
            m.box("rust", k * 1.344, 0.55, s * 0.76, 0.09, 0.24, 0.145, -k * 0.05)
        m.box("dark", 0, 0.48, z, 0.56, 0.3, 0.13)
        for dx in (-0.18, 0, 0.18):
            m.box("black", dx, 0.483, s * 1.15, 0.137, 0.274, 0.084)
            for j in range(4):
                m.box("axle", dx, 0.38 + j * 0.064, s * 1.15, 0.15, 0.029, 0.113)
        m.box("steel", 0, 0.648, s * 1.131, 0.636, 0.104, 0.183)


def frame(m, c):
    h = c.length / 2
    for s, tag in zip(SIDES, ("FRONT", "REAR"), strict=True):
        truck(m, s * c.pivot, "BOGEY_" + tag)
    paint = "bed" if c.boxes else "iron" if c.slots else "navy"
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
        for dx in (-0.155, 0.155):
            m.box("white", s * (h - 0.71 + dx), 0.753, s * 1.389, 0.042, 0.697, 0.045)
        for j in range(2):
            m.box(
                "rail", s * (h - 0.71), 0.42 + j * 0.31, s * 1.374, 0.356, 0.055, 0.162
            )
        m.cylinder("steel", 0, 0.764, s * 0.62, 0.168, 1.24, longitudinal=True)
        m.box("rust", 0, 0.82, s * 0.94, 4.66, 0.052, 0.062)
        for dx in SIDES:
            m.box("dark", dx * 0.414, 0.77, s * 0.621, 0.09, 0.37, 0.365)
        m.box("dark", s * 2.234, 0.874, s * 1.024, 0.54, 0.346, 0.42)
        m.box("steel", s * 2.234, 0.884, s * 1.245, 0.433, 0.255, 0.055)
        if c.boxes:
            m.box("well", 0, 0.923, s * 1.239, c.length - 1.186, 0.361, 0.138)
            m.box("bed", 0, 0.789, s * 1.241, c.length - 1.165, 0.071, 0.219)
            for j in range(-10, 11):
                m.box("bed", j * 0.572, 0.933, s * 1.274, 0.126, 0.257, 0.159)
            m.box("edge", 0, 1.09, s * 1.238, c.length - 1.014, 0.102, 0.29)
            for j in (-5.94, -3.54, -0.19, 0.19, 3.54, 5.94):
                m.box("gold", j, 1.144, s * 1.206, 0.152, 0.073, 0.232)
            for j in (-5.31, -3.14, 3.14, 5.31):
                m.box("white", j, 0.966, s * 1.342, 0.24, 0.056, 0.013)
            m.box("black", s * 1.675, 0.932, s * 1.371, 1, 0.259, 0.032)
            sign(m, "number", s * 1.675, 0.933, s * 1.39, 0.818, 0.193)
    for i in range(-5, 6):
        m.box(paint, i * 1.036, 1.013, 0, 0.139, 0.154, 2.434)
    if c.boxes:
        m.box("rust", 0, 1.091, 0, c.length - 0.993, 0.092, 0.642)
        for k in SIDES:
            m.box("dust", 0, 1.143, k * 0.302, c.length - 1.051, 0.019, 0.052)
