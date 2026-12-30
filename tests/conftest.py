"""Build stock offline. The full CI build uses the pinned Korean font."""

from pathlib import Path
from unittest.mock import patch

import pytest
from PIL import ImageFont

from korean_trains_immersive_railroading.fleet import select


@pytest.fixture(scope="module")
def build_vehicle():
    def build(key):
        (car,) = select(key)
        with patch.object(ImageFont, "truetype", return_value=ImageFont.load_default()):
            return car.build(Path())

    return build
