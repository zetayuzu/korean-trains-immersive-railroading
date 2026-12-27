from korean_trains_immersive_railroading.parts.itx_finish import COLORS as BASE
from korean_trains_immersive_railroading.parts.itx_finish import painted_atlas

COLORS = {
    **BASE,
    "crown": "ae343b",
    "spring": "88919b",
    "rib": "787d85",
    "stripe": "9da2aa",
}


def atlas(font, c):
    return painted_atlas(font, c, COLORS, "07", "부 산", "서울  ›  부산")
