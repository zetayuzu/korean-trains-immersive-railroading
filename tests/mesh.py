"""Read the generated triangles without depending on the drawing commands."""

from collections import defaultdict
from itertools import pairwise

from korean_trains_immersive_railroading.geometry.mesh import Mesh


def painted_mesh():
    # One texel per material lets us identify paint by UV without loading fonts.
    def texel():
        x = len(tiles) + 1
        return x, 1, x, 1

    tiles = defaultdict(texel)
    return Mesh(tiles, "test")


def triangles(mesh, group):
    points = list(mesh.vertices)
    for face in mesh.faces[group]:
        yield tuple(points[int(ref.split("/")[0]) - 1] for ref in face.split()[1:])


def by_paint(mesh, group=None):
    names = {
        (x / mesh.size, 1 - y / mesh.size): name
        for name, (left, top, right, bottom) in mesh.tiles.items()
        for x in (left, right)
        for y in (top, bottom)
    }
    uv = list(mesh.uv)
    painted = defaultdict(list)
    for key in [group] if group else mesh.faces:
        faces = mesh.faces[key]
        for face, tri in zip(faces, triangles(mesh, key), strict=True):
            index = int(face.split()[1].split("/")[1]) - 1
            painted[names[uv[index]]].append(tri)
    return painted


def spans(intervals):
    """Merge touching projections so splitting a face doesn't change the result."""
    merged = []
    for left, right in sorted(intervals):
        if merged and left <= merged[-1][1]:
            merged[-1] = (merged[-1][0], max(right, merged[-1][1]))
        else:
            merged.append((left, right))
    return merged


def horizontal_spans(faces, height):
    """Intersect the surface with a horizontal plane and project onto X."""
    segments = []
    for tri in faces:
        xs = [
            round(a + (u - a) * (height - b) / (v - b), 5)
            for (a, b, _), (u, v, _) in pairwise(tri + tri[:1])
            if min(b, v) <= height < max(b, v)
        ]
        if xs:
            segments.append((min(xs), max(xs)))
    return spans(segments)
