"""Check door paint and the sequence of windows independently of the stock IDs."""

import unittest
from unittest.mock import Mock

from korean_trains_immersive_railroading.vehicles.ktx1.trailers.body import entrance
from korean_trains_immersive_railroading.vehicles.ktx1.trailers.layout import (
    COACHES,
    FORMATION,
)


class TestKtxLayout(unittest.TestCase):
    def test_stripe_is_on_jamb_and_lip_only(self):
        for name, coach in COACHES.items():
            for side in (-1, 1):
                with self.subTest(name=name, side=side):
                    mesh = Mock()
                    entrance(mesh, 0, side, coach)
                    color = "rose" if coach.first else "aqua"
                    boxes = [call.args for call in mesh.box.call_args_list]
                    stripe = [
                        (x, w)
                        for paint, x, y, z, w, h, _ in boxes
                        if paint == color and h > 1 and z * side > 1.4
                    ]
                    self.assertTrue(any(x < -0.6 for x, w in stripe))
                    self.assertTrue(all(x + w / 2 < -0.3 for x, w in stripe))
                    self.assertTrue(
                        any(
                            paint == "navy" and abs(x) < w / 2 and abs(y - 2.15) < h / 2
                            for paint, x, y, z, w, h, _ in boxes
                        )
                    )
                    (badge,) = [
                        call.args
                        for call in mesh.face.call_args_list
                        if call.args[0] == "badge"
                    ]
                    self.assertTrue(
                        all(x < -0.58 and side * z > 1.4 for x, y, z in badge[1:])
                    )

    def test_window_bays_on_set_040(self):
        for number, token in enumerate(FORMATION, 1):
            coach = COACHES["kr_ktx1_" + token.lstrip("-")]
            with self.subTest(car=number):
                self.assertEqual(coach.first, number in (2, 3, 4))
                widths = [width for _, width in coach.windows]
                self.assertEqual(sum(w > 1 for w in widths), 5 if number == 2 else 6)
                self.assertEqual(widths[-1] < 1, number in (3, 5, 7, 9, 10, 12, 14, 16))

    def test_chairs_and_wheelchair_bays(self):
        from unittest.mock import patch

        from korean_trains_immersive_railroading.vehicles.ktx1.trailers import body

        # Count the assembled seats, independently of the IR passenger definition.
        with patch.object(body, "chair") as chair:
            total = 0
            for number, token in enumerate(FORMATION, 1):
                coach = COACHES["kr_ktx1_" + token.lstrip("-")]
                mesh = Mock()
                mesh.translated.side_effect = lambda offset: offset
                chair.reset_mock()
                body.cabin(mesh, coach, coach.door, coach.half - 0.362)
                rows = {}
                for call in chair.call_args_list:
                    (x, _, z), back, first = call.args
                    rows.setdefault(x, []).append((z, back))
                    self.assertEqual(first, coach.first)
                bays = 2 if number == 2 else 0
                self.assertEqual(chair.call_count + bays, coach.seats, number)
                total += chair.call_count
                if number == 5:
                    self.assertEqual(
                        [z > 0 for z, _ in rows[min(rows)]], [False, False, True]
                    )
                    self.assertEqual({d for row in rows.values() for _, d in row}, {1})
                elif not coach.first:
                    self.assertEqual(
                        [row[0][1] for row in rows.values()],
                        [-1] * 8 + [1] * (coach.seats // 4 - 8),
                    )
            self.assertEqual(total, 953)
