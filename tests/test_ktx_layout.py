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
