"""The diesel's walkway rail rises at the intake and opens at the ladder."""

from collections import defaultdict

import pytest

from korean_trains_immersive_railroading.geometry.mesh import Mesh
from korean_trains_immersive_railroading.vehicles.dl7315.frame import handrails


@pytest.mark.parametrize("side", [-1, 1])
def test_walkway_posts_reach_the_rail_and_leave_the_ladder_open(side):
    mesh = Mesh(defaultdict(lambda: (8, 8, 8, 8)), "7315")
    handrails(mesh)
    vertices = list(mesh.vertices)
    spans = []
    for face in mesh.faces["FRAME_1"]:
        corners = [vertices[int(ref.split("/")[0]) - 1] for ref in face.split()[1:]]
        if all(side * z > 1.45 for _, _, z in corners):
            xs, ys, _ = zip(*corners)
            spans.append((min(xs), max(xs), min(ys), max(ys)))

    def section(x):
        return sorted((lo, hi) for left, right, lo, hi in spans if left <= x <= right)

    posts = [-6.01, -5.21, -4.68, *(-3.12 + i * 1.051 for i in range(10)), 7.1, 8.23]
    for x in posts:
        height = 1.55
        for bottom, top in section(x):
            assert bottom <= height, f"Gap above post at {x}"
            height = max(height, top)
        rail = 2.97 if -5.5 < x < -4.6 else 2.4 if x > 6.9 else 2.65
        assert height == pytest.approx(rail + 0.029, abs=0.005)

    # The chain sags below the rail on each side of the ladder.
    assert 2.38 < max(top for _, top in section(-3.665)) < 2.44
