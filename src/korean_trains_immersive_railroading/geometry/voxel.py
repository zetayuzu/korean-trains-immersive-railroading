"""Author rail vehicles in integer cells, export exposed surfaces in metres."""

from collections import defaultdict
from itertools import product


class Grid:
    """Half-open X/Y/Z bounds. X runs from the nose to the tail, Y points up."""

    def __init__(self, scale=16):
        self.scale = scale
        self.cells = {}

    def fill(self, paint, x0, x1, y0, y1, z0, z1):
        if not (x0 < x1 and y0 < y1 and z0 < z1):
            raise ValueError((paint, x0, x1, y0, y1, z0, z1))
        for pos in product(range(x0, x1), range(y0, y1), range(z0, z1)):
            if paint is None:
                self.cells.pop(pos, None)
            else:
                self.cells[pos] = paint

    def pair(self, paint, x0, x1, y0, y1, inner, outer):
        self.fill(paint, x0, x1, y0, y1, inner, outer)
        self.fill(paint, x0, x1, y0, y1, -outer, -inner)

    def export(
        self, mesh, group, origin=(0, 0, 0), *, stretch=(1, 1, 1), top_paint=None
    ):
        """Cull shared faces, then merge coplanar rectangles of the same paint."""
        mesh.group = group
        # Visit both neighbours while the cell is hot. Keep axis and face order
        # stable because they also determine the OBJ vertex indices.
        for axis, (dx, dy, dz) in enumerate(((1, 0, 0), (0, 1, 0), (0, 0, 1))):
            planes = defaultdict(set)
            u_axis, v_axis = (axis + 1) % 3, (axis + 2) % 3
            for pos, paint in self.cells.items():
                x, y, z = pos
                if (x - dx, y - dy, z - dz) not in self.cells:
                    planes[pos[axis], -1, paint].add((pos[u_axis], pos[v_axis]))
                if (x + dx, y + dy, z + dz) not in self.cells:
                    planes[pos[axis] + 1, 1, paint].add((pos[u_axis], pos[v_axis]))
            for (level, sign, paint), points in planes.items():
                if axis == 1 and sign > 0 and top_paint:
                    paint = top_paint.get(paint, paint)
                for u, v, w, h in rectangles(points):
                    corners = []
                    for i, j in ((u, v), (u + w, v), (u + w, v + h), (u, v + h)):
                        xyz = (level, i, j)
                        corners.append(
                            tuple(
                                origin[k]
                                + xyz[(k - axis) % 3] * stretch[k] / self.scale
                                for k in range(3)
                            )
                        )
                    mesh.face(paint, *corners, reverse=sign < 0)


def rectangles(points):
    """Consume a flat set of cells in scan order without crossing holes."""
    for u, v in sorted(points):
        if (u, v) not in points:
            continue
        w = h = 1
        while (u + w, v) in points:
            w += 1
        while all((i, v + h) in points for i in range(u, u + w)):
            h += 1
        points.difference_update(product(range(u, u + w), range(v, v + h)))
        yield u, v, w, h
