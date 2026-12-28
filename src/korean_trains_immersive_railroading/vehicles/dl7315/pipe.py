"""Faceted pipe runs for the locomotive's railings, hoses and brake rigging."""

from itertools import pairwise
from math import cos, hypot, sin, tau


def _unit(v):
    length = hypot(*v)
    return tuple(x / length for x in v)


def _cross(a, b):
    return tuple(a[i - 2] * b[i - 1] - a[i - 1] * b[i - 2] for i in range(3))


def pipe(m, paint, radius, *points, steps=8):
    """Carry the section along the path, bisecting bends at shared rings."""
    directions = [
        _unit(tuple(y - x for x, y in zip(a, b))) for a, b in pairwise(points)
    ]
    # Pick a perpendicular on the first segment. Transport it across subsequent bends.
    u = (0, 0, 1) if abs(directions[0][2]) < 0.9 else (1, 0, 0)
    previous = None
    for i, p in enumerate(points):
        tangent = _unit(
            tuple(
                x + y
                for x, y in zip(
                    directions[max(i - 1, 0)], directions[min(i, len(directions) - 1)]
                )
            )
        )
        v = _unit(_cross(tangent, u))
        u = _cross(v, tangent)
        ring = []
        for k in range(steps):
            a = k * tau / steps
            ring.append(
                tuple(
                    c + radius * (x * cos(a) + y * sin(a)) for c, x, y in zip(p, u, v)
                )
            )
        if previous is not None:
            m.join(paint, previous, ring)
        if i in (0, len(points) - 1):
            for j in range(1, steps - 1):
                m.face(paint, ring[0], ring[j], ring[j + 1], reverse=i == 0)
        previous = ring
