"""Cheongchun's green eyebrow and compact two-syllable mark."""

from korean_trains_immersive_railroading.parts.itx import CAP, ITX
from korean_trains_immersive_railroading.parts.markings import relief

CHEONGCHUN = (
    "...####...##.....####....",
    ".########.##...########..",
    "...####...##.....####....",
    "..######.###....######...",
    ".##....##.##...##....##..",
    "..........##..##########.",
    "...######.........##.....",
    "..##....##....##..##.....",
    "..##....##....##.........",
    "...######.....##########.",
)


def badge(m, x, y, s=None):
    # Lay out in the reading direction irrespective of which side is visible.
    pitch = 0.019 if s else 0.0165
    for rows, col, dx, dy in (
        (CAP, "green", 1, 16),
        (ITX, "ink", 0, 0),
        (CHEONGCHUN, "ink", 43, 1),
    ):
        skew = [
            ("." * ((len(rows) - i - 1) // 4) if rows is not CHEONGCHUN else "") + row
            for i, row in enumerate(rows)
        ]
        n = max(map(len, skew))
        offset = (dx + n / 2 - 35) * pitch
        location = (
            x + (s or 0) * offset,
            y + (dy + len(rows) / 2 - 8) * pitch,
            (1.562 * s if s else offset),
        )
        relief(
            m,
            location,
            n * pitch,
            col,
            side=s,
            rows=tuple(row.ljust(n, ".") for row in skew),
        )
