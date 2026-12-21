from io import BytesIO

from PIL import ImageDraw, ImageFont

from korean_trains_immersive_railroading.parts.finish import PAINT, upholstery
from korean_trains_immersive_railroading.parts.instruments import instruments

COLOURS = {
    **PAINT,
    "azure": "719ad2",
    "steelblue": "89aade",
    "alloy": "96b0d2",
    "glint": "aac8ea",
    "cobalt": "6485b2",
    "sill": "6d89ae",
    "sky": "82a7d9",
    "visor": "172336",
    "frame": "34475b",
    "quarter": "203753be",
    "door_glass": "192d41ce",
    "wind": "28436243",
    "champagne": "eac078",
    "seam": "475973",
    "seat": "2b5994",
    "back": "b0aaa8",
    "pillow": "28528a",
    "leather": "385d73",
    "hide": "c4b5a7",
    "linen": "426880",
    "glass": "142e4aaf",
    "warm": "e2d9cf",
    "ruby": "af2835",
    "ice": "abcdde",
    "gold": "e8be76",
    "blue": "124591",
    "rose": "e93042",
}


def swatch(name):
    i = tuple(COLOURS).index(name)
    return (i % 16) * 32, 96 + i // 16 * 24


def atlas(font, c):
    tiles, im, _ = instruments(font)
    draw = ImageDraw.Draw(im)
    draw.rectangle((0, 96, 511, 297), "#ffffff")
    for key, col in COLOURS.items():
        x, y = swatch(key)
        draw.rectangle((x, y, x + 31, y + 23), "#" + col)
        tiles[key] = (x + 8, y + 5, x + 23, y + 19)
    upholstery(draw, tiles["seat"], "4270ac")

    def text(key, x, y, w, h, t, sz, fg, bg):
        draw.rectangle((x, y, x + w - 1, y + h - 1), "#" + COLOURS[bg])
        draw.text(
            (x + w / 2, y + h / 2),
            t,
            font=ImageFont.truetype(font, sz),
            anchor="mm",
            fill="#" + COLOURS[fg],
        )
        tiles[key] = (x + 1, y + 1, x + w - 2, y + h - 2)

    text("num", 0, 195, 58, 52, str(c.number), 39, "ink", "steelblue")
    text("led", 166, 195, 153, 50, "강 릉", 36, "red", "screen")
    text(
        "car",
        0,
        249,
        265,
        46,
        "우등실" if c.number == 1 else "일반실",
        33,
        "ink",
        "warm",
    )
    text("route", 270, 249, 240, 46, "서울  ›  강릉", 34, "jade", "screen")
    text("pc", 221, 361, 289, 59, "이음  517", 37, "jade", "screen")
    buf = BytesIO()
    im.save(buf, "PNG")
    return tiles, buf.getvalue()
