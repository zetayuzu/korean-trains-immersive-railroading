"""Read the raised lettering from outside each face of the train."""

from itertools import pairwise

import pytest

from korean_trains_immersive_railroading.parts.markings import NUMBER, WORD, relief
from korean_trains_immersive_railroading.vehicles.itx_saemaeul.body import brand
from tests.mesh import by_paint, horizontal_spans, painted_mesh


def strokes(faces, side):
    # Compare visible cross sections rather than the way the faces are split.
    projected = [
        tuple((side * x if side else z, y, 0) for x, y, z in tri) for tri in faces
    ]
    heights = sorted({y for tri in projected for _, y, _ in tri})
    return {
        (a, b): horizontal_spans(projected, (a + b) / 2) for a, b in pairwise(heights)
    }


@pytest.mark.parametrize("rows", [WORD, NUMBER], ids=["korail", "7315"])
def test_emblems_read_from_both_sides_and_front(rows):
    views = []
    for side in (1, -1, None):
        mesh = painted_mesh()
        relief(mesh, (0, 0, 0), 1.0, "ink", side=side, rows=rows)
        views.append(strokes(by_paint(mesh)["ink"], side))
    assert views[0] and views[0] == views[1] == views[2]


def test_itx_lettering_keeps_its_order_on_both_sides():
    def layers(side):
        mesh = painted_mesh()
        brand(mesh, 0, 0, side)
        paint = by_paint(mesh)
        return strokes(paint["scarlet"], side), strokes(paint["nickel"], side)

    cap, letters = layers(1)
    assert (cap, letters) == layers(-1)
    assert min(a for a, b in cap) > max(b for a, b in letters)
    # The cap starts over the Latin word, with Hangul extending to its right.
    cap_x = [x for row in cap.values() for span in row for x in span]
    text_x = [x for row in letters.values() for span in row for x in span]
    assert min(text_x) <= min(cap_x) < 0 < max(cap_x) < max(text_x)
