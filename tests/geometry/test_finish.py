import unittest
from unittest.mock import patch

from PIL import Image, ImageDraw, ImageFont

from korean_trains_immersive_railroading.parts.finish import destination, upholstery


class FinishTest(unittest.TestCase):
    def test_board_stays_in_tile_and_rejects_overflow(self):
        plate = Image.new("RGBA", (220, 48))
        labels = ("ABC", "A - B", "red", "Express", "Seoul", "Busan")
        small = ImageFont.load_default()
        with patch.object(ImageFont, "truetype", return_value=small):
            destination(plate, (4, 2, 201, 37), None, *labels)
            self.assertEqual(plate.getbbox(), (4, 2, 202, 38))
            # Both the service and route panels must contain visible text.
            for region in ((6, 4, 70, 23), (74, 4, 199, 23), (74, 26, 199, 36)):
                self.assertGreater(len(set(plate.crop(region).get_flattened_data())), 1)
            with self.assertRaisesRegex(ValueError, "does not fit"):
                destination(plate, (4, 2, 201, 37), None, *labels[:-1], "X" * 50)

    def test_weave_cannot_bleed_into_other_materials(self):
        im = Image.new("RGBA", (32, 32))
        upholstery(ImageDraw.Draw(im), (9, 9, 22, 22), "123456")
        bounds = im.getbbox()
        assert bounds is not None
        left, top, right, bottom = bounds
        self.assertGreaterEqual(min(left, top), 9)
        self.assertLessEqual(max(right, bottom), 23)
