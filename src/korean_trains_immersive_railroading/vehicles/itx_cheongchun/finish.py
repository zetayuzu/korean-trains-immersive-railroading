"""Bright green shoulders, stainless panels and dark blue cloth."""

from korean_trains_immersive_railroading.parts.itx_finish import COLORS as BASE
from korean_trains_immersive_railroading.parts.itx_finish import painted_atlas

COLORS = {
    **BASE,
    "green": "44be60",
    "pine": "188858",
    "orange": "fa6d18",
    "skirt": "68717a",
    "fold": "476886",
    "nickel": "c8d0d3",
    "rim": "d2d8d8",
    "silver": "b5bfc5",
    "navy": "1954aa",
    "aisle": "818d92",
    "rug": "648990",
    "seat": "196490",
    "back": "133e64",
    "sand": "d9d9cd",
    "wind": "22395452",
    "pane": "16304643",
    "ink": "253448",
}


def atlas(font, c):
    return painted_atlas(
        font,
        c,
        COLORS,
        "06",
        "춘 천",
        "용산  ›  춘천",
        fleet=True,
    )
