import itertools
import unittest
from collections import Counter, defaultdict

from korean_trains_immersive_railroading.geometry.mesh import Mesh
from korean_trains_immersive_railroading.vehicles.ktx_eum.layout import CARS, places
from korean_trains_immersive_railroading.vehicles.ktx_eum.nose import (
    BELT,
    EAVES,
    JOIN,
    STRIPE,
    N,
    belt,
    crown,
    hood,
    roof,
    section,
    side_section,
)
from korean_trains_immersive_railroading.vehicles.ktx_eum.openings import (
    DOOR_HALF,
    pane,
)


class TestEum(unittest.TestCase):
    def test_consist(self):
        cars = sorted(CARS, key=lambda c: c.number)
        self.assertEqual([c.slots for c in cars], [46, 78, 55, 74, 76, 52])
        self.assertEqual([c.number for c in cars if c.pan], [2, 5])
        self.assertEqual(sum(c.length for c in cars), 150.5)
        for c in cars:
            self.assertEqual(len(c.doors), 1)
            for x in c.windows:
                self.assertGreater(min(abs(door - x) for door in c.doors), 1.35)
            self.assertEqual(len(c.windows), c.rows)

    def test_accessible_spaces(self):
        seats = Counter(kind for car in CARS for _, _, kind in places(car))
        self.assertEqual(seats["chair"], 376)
        spaces = {
            (row, seat): kind
            for c in CARS
            if c.number == 3
            for row, seat, kind in places(c)
            if kind in ("power", "wheel")
        }
        self.assertEqual(
            spaces,
            {
                (1, "D"): "power",
                (2, "A"): "power",
                (2, "D"): "wheel",
                (3, "A"): "wheel",
                (3, "B"): "wheel",
            },
        )

    def test_cab_belt_joins_saloon(self):
        # From the rear edge of the quarter light to the body joint.
        samples = [belt(i / N) for i in range(round(5.3 * N), JOIN * N + 1)]
        self.assertEqual({top for _, top in samples}, {STRIPE})
        sill = [round(low * N) for low, _ in samples]
        self.assertGreater(sill[0], sill[-1])
        self.assertEqual(sill[-1], BELT * N)
        self.assertTrue(all(a - b in (0, 1) for a, b in itertools.pairwise(sill)))

    def test_door_positions_in_formation(self):
        offset = 0
        positions = []
        for c in CARS:
            (x,) = c.doors
            positions.append(round(offset + (c.length - x if c.number >= 5 else x), 2))
            offset += c.length
        self.assertEqual(positions, [25.19, 27.31, 51.81, 76.31, 100.81, 125.31])
        accessible = CARS[2]
        self.assertEqual(accessible.side_windows(-1), accessible.windows[1:])
        self.assertEqual(accessible.side_windows(1), accessible.windows)

    def test_shoulder_meets_roof(self):
        for x in (JOIN, JOIN + 1):
            z = hood(x)
            self.assertEqual(z, sorted(z))
            self.assertEqual(z[-1], 1.575)
            self.assertAlmostEqual(crown(x, z[-1]), EAVES)
            self.assertEqual(side_section(x)[-1], (EAVES, 1.575))
            self.assertGreater(crown(x, z[-2]), EAVES)
            self.assertEqual(section(x), section(JOIN - 0.01))
            self.assertEqual(belt(x), (BELT, STRIPE))

    def test_full_height_roofs_at_both_ends(self):
        for car in CARS:
            a, b = JOIN if car.cab else 0.45, car.length - 0.45
            mesh = Mesh(defaultdict(lambda: (0, 0, 1, 1)), car.key)
            roof(mesh, a, b)
            self.assertGreaterEqual(min(y for _, y, _ in mesh.vertices), EAVES)
            profiles = [
                {(y, z) for x, y, z in mesh.vertices if x == end and z != 0}
                for end in (a, b)
            ]
            self.assertTrue(profiles[0])
            self.assertEqual(*profiles)

    def test_passenger_door_has_two_rounded_ends(self):
        for side in (-1, 1):
            m = Mesh(defaultdict(lambda: (0, 0, 1, 1)), "door")
            pane(m, side, 0, 2 * DOOR_HALF, door=True)
            points = list(m.vertices)
            indices = {
                int(v.split("/")[0]) - 1
                for f in m.faces["SHELL_2_ALPHA"]
                for v in f.split()[1:]
            }
            outline = {
                (abs(points[i][0]), round(abs(points[i][1] - (STRIPE + BELT) / 2), 5))
                for i in indices
            }
            self.assertIn((0.246, 0.152), outline)
            self.assertIn((0, 0.398), outline)
            for x, y in outline - {(0, 0)}:
                self.assertAlmostEqual(x * x + (y - 0.152) ** 2, 0.246**2, places=5)
