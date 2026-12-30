"""The diesel's walkway rail rises at the intake and opens at the ladder."""

import pytest

from korean_trains_immersive_railroading.vehicles.dl7315.frame import handrails
from tests.mesh import by_paint, painted_mesh, spans, triangles


@pytest.mark.parametrize("side", [-1, 1])
def test_walkway_posts_reach_the_rail_and_leave_the_ladder_open(side):
    mesh = painted_mesh()
    handrails(mesh)
    # Locate bases on the sill, allowing the builder to adjust post spacing.
    bases = spans(
        (min(x), max(x))
        for x, _, z in (zip(*tri) for tri in by_paint(mesh)["blue_edge"])
        if all(side * w > 1.45 for w in z)
    )
    assert len(bases) == 15
    sections = []
    for tri in triangles(mesh, "FRAME_1"):
        if all(side * z > 1.45 for _, _, z in tri):
            xs, ys, _ = zip(*tri)
            sections.append((min(xs), max(xs), min(ys), max(ys)))

    def section(x):
        return spans((lo, hi) for left, right, lo, hi in sections if left <= x <= right)

    for left, right in bases:
        x = (left + right) / 2
        post = section(x)
        assert len(post) == 1, f"Gap above post at {x}"
        bottom, top = post[0]
        assert bottom < 1.55
        height = 2.97 if -5.5 < x < -4.6 else 2.4 if x > 6.9 else 2.65
        assert top == pytest.approx(height, abs=0.05)

    # The chain sags below the rail on each side of the ladder.
    assert 2.38 < max(top for _, top in section(-3.665)) < 2.44
