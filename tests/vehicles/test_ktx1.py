"""Exterior markings and the 18-coach seating plan of set 042."""

import pytest

from korean_trains_immersive_railroading.vehicles.ktx1.trailers.body import entrance
from korean_trains_immersive_railroading.vehicles.ktx1.trailers.layout import (
    COACHES,
    FORMATION,
)
from tests.mesh import by_paint, horizontal_spans, painted_mesh, spans


@pytest.mark.parametrize("side", [-1, 1])
@pytest.mark.parametrize("key", COACHES)
def test_stripe_is_on_jamb_and_lip_only(side, key):
    mesh = painted_mesh()
    entrance(mesh, 0, side, COACHES[key])
    paint = by_paint(mesh)
    stripe = paint["rose" if COACHES[key].first else "aqua"]
    xs = [x for tri in stripe for x, _, z in tri if side * z > 1.4]
    assert min(xs) < -0.6 and max(xs) < -0.3
    assert paint["badge"]
    assert all(
        x < -0.58 and side * z > 1.4 for tri in paint["badge"] for x, _, z in tri
    )
    assert any(a < 0 < b for a, b in horizontal_spans(paint["navy"], 2.15))


def test_window_bays_on_set_040():
    # The prototype side view of set 040 is the reference for 042.
    for number, token in enumerate(FORMATION, 1):
        coach = COACHES["kr_ktx1_" + token.lstrip("-")]
        assert coach.first == (number in (2, 3, 4))
        widths = [width for _, width in coach.windows]
        assert sum(w > 1 for w in widths) == (5 if number == 2 else 6), number
        assert (widths[-1] < 1) == (number in (3, 5, 7, 9, 10, 12, 14, 16)), number


def seat_rows(faces):
    # Project the upholstered surfaces onto the floor. Gaps separate rows
    # along X and individual seats across Z, regardless of triangulation.
    bounds = []
    for tri in faces:
        x, _, z = zip(*tri)
        bounds.append((min(x), max(x), min(z), max(z)))
    for start, end in spans((a, b) for a, b, _, _ in bounds):
        columns = spans((c, d) for a, b, c, d in bounds if start <= a and b <= end)
        yield (start + end) / 2, [(c + d) / 2 for c, d in columns]


@pytest.mark.parametrize("key", COACHES)
def test_chairs_and_wheelchair_bays(build_vehicle, key):
    coach = COACHES[key]
    mesh, _, definition = build_vehicle(key)
    paint = by_paint(mesh, "INTERIOR_1")
    pads = paint["leather" if coach.first else "seat"]
    seats = list(seat_rows(tri for tri in pads if max(y for _, y, _ in tri) < 1.75))
    backs = list(seat_rows(tri for tri in pads if max(y for _, y, _ in tri) > 2))
    # IR counts the two wheelchair spaces on car 2 as passenger places.
    assert sum(len(row) for _, row in seats) == definition["passenger"]["slots"] - (
        2 if coach.number == 2 else 0
    )
    for i, ((x, row), (back, back_row)) in enumerate(zip(seats, backs, strict=True)):
        assert row == pytest.approx(back_row)
        assert (back < x) == (not coach.first and coach.number != 5 and i < 8)
    if coach.number == 2:
        assert seats[0][0] - coach.door > 2
    if coach.number == 5:
        assert [z > 0 for z in seats[0][1]] == [False, False, True]
