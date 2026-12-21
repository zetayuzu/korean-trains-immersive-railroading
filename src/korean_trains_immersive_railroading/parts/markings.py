"""Small raised enamel signs. Read left to right from outside on either side."""

from korean_trains_immersive_railroading.geometry.voxel import Grid

# One continuous raised wordmark. The lower half of the roundel sits below the
# two stepped arcs seen on the short hood.
WORD = tuple(
    row.replace(" ", "..")
    for row in (
        "##....## ...#####... #######. ...###... ## ##.....",
        "##...##. ..#######.. ######## ..#####.. ## ##.....",
        "##..##.. .##.....##. ##....## .###.###. ## ##.....",
        "##.##... ########... ##....## .##...##. ## ##.....",
        "####.... ##....####. #######. ##.....## ## ##.....",
        "####.... .#####...## ######.. ######### ## ##.....",
        "##.##... .########.. ##.###.. ######### ## ##.....",
        "##..##.. .#########. ##..###. ##.....## ## ##.....",
        "##...##. ..#######.. ##...### ##.....## ## #######",
        "##....## ...#####... ##....## ##.....## ## #######",
    )
)
NUMBER = (
    "####..####...#...####",
    "...#.....#..##...#...",
    "..#...####...#...####",
    ".#.......#...#......#",
    ".#....####..###..####",
)


def relief(m, center, width, paint, *, side=None, rows=WORD):
    """Use shallow strokes so adjacent letters stay distinct at oblique angles."""
    # A sign scales as a unit. X and Z are exchanged on the short hood.
    shift = 3 if rows is WORD else 0
    cols = len(rows[0]) + shift
    grid = Grid(scale=cols / width)
    for y, line in enumerate(reversed(rows)):
        for x, char in enumerate(line):
            if char == "#":
                u = x + round(shift * y / (len(rows) - 1))
                if side is None:
                    grid.fill(paint, -1, 0, y, y + 1, u, u + 1)
                else:
                    a = u if side == 1 else cols - u - 1
                    grid.fill(paint, a, a + 1, y, y + 1, min(side, 0), max(side, 0))
    x, y, z = center
    depth = min(0.012 * grid.scale, 0.28)
    grid.export(
        m,
        m.group,
        (
            x - (width / 2 if side else 0),
            y - len(rows) / (2 * grid.scale),
            z - (0 if side else width / 2),
        ),
        stretch=(1, 1, depth) if side else (depth, 1, 1),
    )
