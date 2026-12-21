"""IR rolling stock geometry and deterministic single-atlas archives."""

import copy
import math
from collections import defaultdict

SIDES = (-1, 1)


class Mesh:
    def __init__(self, tiles, car, size=512):
        self.origin = (0, 0, 0)
        self.tiles = tiles
        self.car = car
        self.size = size
        self.vertices = {}
        self.uv = {}
        self.normals = {}
        self.faces = defaultdict(list)
        self.group = "FRAME_1"

    def face(self, paint, *points, reverse=False, flip=False, pixels=None):
        corners = [
            tuple(round(x + off, 5) for x, off in zip(p, self.origin, strict=True))
            for p in points
        ]
        a, b, c = corners[:3]
        u, v = [[x - y for x, y in zip(end, a)] for end in (b, c)]
        n = [u[i - 2] * v[i - 1] - u[i - 1] * v[i - 2] for i in range(3)]
        size = math.hypot(*n)
        if size < 1e-9:
            return
        normal = tuple(round(t * (-1 if reverse else 1) / size, 5) for t in n)
        ni = self.normals.setdefault(normal, len(self.normals) + 1)
        if pixels is None:
            x0, y0, x1, y1 = self.tiles[paint]
            if flip:
                x0, x1 = x1, x0
            pixels = ((x0, y1), (x1, y1), (x1, y0), (x0, y0))[: len(corners)]
        ids = []
        for pos, (x, y) in zip(corners, pixels, strict=True):
            vi = self.vertices.setdefault(pos, len(self.vertices) + 1)
            ti = self.uv.setdefault(
                (x / self.size, 1 - y / self.size), len(self.uv) + 1
            )
            ids.append(f"{vi}/{ti}/{ni}")
        if reverse:
            ids.reverse()
        for i in range(1, len(ids) - 1):
            self.faces[self.group].append(f"f {ids[0]} {ids[i]} {ids[i + 1]}")

    def translated(self, origin):
        """Place an assembly in local coordinates, sharing all OBJ pools."""
        sub = copy.copy(self)
        sub.origin = tuple(a + b for a, b in zip(self.origin, origin, strict=True))
        return sub

    def box(
        self, paint, x, y, z, length, height, width, rake=0, rear=None, *, lining=None
    ):
        for axis in range(3):
            for side in SIDES:
                pts = []
                for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
                    d = [side, i, j]
                    dx, dy, dz = d[-axis:] + d[:-axis]
                    pts.append(
                        (
                            x + dx * length / 2 + dy * rake / 2,
                            y + dy * height / 2,
                            z + dz * width / 2,
                        )
                    )
                if lining and axis == 2 and side * z < 0:
                    self.face(lining, *pts, reverse=side < 0)
                elif rear and axis == 0 and side == 1:
                    # Orient the artwork on the actual sloped face, starting bottom left.
                    self.face(rear, pts[3], *pts[:3])
                else:
                    self.face(paint, *pts, reverse=side < 0)

    def join(self, paint, a, b, reverse=False):
        for i in range(len(a)):
            self.face(paint, a[i - 1], a[i], b[i], b[i - 1], reverse=reverse)

    def cylinder(
        self,
        paint,
        x,
        y,
        z,
        radius,
        width,
        vertical=False,
        steps=16,
        *,
        longitudinal=False,
    ):
        if vertical and longitudinal:
            raise ValueError("a cylinder has only one axis")

        def circle(side):
            for i in range(steps):
                angle = i * math.tau / steps
                a, b, c = (
                    math.cos(angle) * radius,
                    math.sin(angle) * radius,
                    width / 2 * side,
                )
                if longitudinal:
                    yield x + c, y + a, z + b
                elif vertical:
                    yield x + a, y + c, z - b
                else:
                    yield x + a, y + b, z + c

        a, b = (list(circle(s)) for s in SIDES)
        self.join(paint, a, b)
        for i in range(1, steps - 1):
            self.face(paint, a[0], a[i + 1], a[i])
            self.face(paint, b[0], b[i], b[i + 1])

    def export(self):
        lines = [f"mtllib {self.car}.mtl"]
        for tag, pool in [("v", self.vertices), ("vt", self.uv), ("vn", self.normals)]:
            lines.extend(tag + " " + " ".join(map(str, p)) for p in pool)
        for group, faces in self.faces.items():
            lines.extend(["g " + group, "usemtl carriage", *faces])
        return "\n".join(lines) + "\n"
