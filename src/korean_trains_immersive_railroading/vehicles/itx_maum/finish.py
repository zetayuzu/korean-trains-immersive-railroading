"""Livery swatches and a hand-lettered, two-script badge."""

from korean_trains_immersive_railroading.parts.itx import CAP, ITX
from korean_trains_immersive_railroading.parts.itx_finish import COLORS as BASE
from korean_trains_immersive_railroading.parts.itx_finish import painted_atlas
from korean_trains_immersive_railroading.parts.markings import relief

COLORS = {
    **BASE,
    "band": "384d60",
    "crown": "506274",
    "scarlet": "e61639",
    "vermilion": "f52a47",
    "chalk": "e4eef0",
    "shut": "94132c",
    "tail": "b92136",
    "back": "868e96",
    "seat": "4c5162",
    "sand": "dddfe1",
    "pillow": "ebeff4",
    "rimlight": "243747",
    "rose": "8f9799",
    "ruby": "737e8b",
    "pane": "16233283",
}


def atlas(font, c):
    return painted_atlas(
        font,
        c,
        COLORS,
        "05",
        "부 산",
        "서울  ›  부산",
        thread="969cb0",
        number_bg="scarlet",
    )


MAEUM = (
    "#######.##... ...######...",
    "#######.##... ..########..",
    "##...##.##... ..##....##..",
    "##...##.##... ..########..",
    "##...##.##### ...######...",
    "##...##.##### ............",
    "##...##.##... ############",
    "#######.##... ............",
    "#######.##... .##########.",
    "........##... .##......##.",
    "........##... .##......##.",
    "........##... .##########.",
)
MAUM = (
    "##...## ..###.. ##...## ##...##",
    "###.### .##.##. ##...## ###.###",
    "####### ##...## ##...## #######",
    "##.#.## ####### ##...## ##.#.##",
    "##...## ####### ##...## ##...##",
    "##...## ##...## .#####. ##...##",
    "##...## ##...## ..###.. ##...##",
)


def badge(m, s):
    pitch = 0.018
    for lines, paint, offset, base in (
        (CAP, "scarlet", 2, 16),
        (ITX, "chalk", 0, 0),
        (MAEUM, "chalk", 42, 0),
        (MAUM, "chalk", 71, 0),
    ):
        slant = ["." * ((len(lines) - 1 - i) // 4) + row for i, row in enumerate(lines)]
        w = max(map(len, slant))
        relief(
            m,
            (
                6.41 + s * (offset + w / 2 - 51) * pitch,
                1.17 + (base + len(lines) / 2) * pitch,
                s * 1.575,
            ),
            w * pitch,
            paint,
            side=s,
            rows=tuple(r.ljust(w, ".") for r in slant),
        )
