"""Swatches, lettering and seat fabric for the original red and charcoal livery."""

from io import BytesIO

from PIL import ImageDraw, ImageFont

from korean_trains_immersive_railroading.parts.finish import PAINT, upholstery
from korean_trains_immersive_railroading.parts.instruments import instruments

COLORS = {
    **PAINT,
    "rim": "aeb9bd",
    "band": "282933",
    "carbon": "20212a",
    "gasket": "10141c",
    "rubber": "13151d",
    "rimlight": "525762",
    "wind": "22395457",
    "pane": "1522379d",
    "smoke": "142135bd",
    "stripe": "8b909b",
    "rib": "686e7c",
    "chalk": "e0e4ed",
    "scarlet": "de202f",
    "vermilion": "f4363c",
    "lip": "b31929",
    "shut": "771522",
    "tail": "650e20",
    "rose": "c32230",
    "seat": "243558",
    "back": "1d2940",
    "pillow": "f4eee1",
    "sand": "d4c9bb",
    "screen": "101720",
    "alloy": "9099a7",
    "nickel": "aab0bc",
}


def painted_atlas(
    font,
    c,
    colors,
    number,
    destination,
    route,
    *,
    fleet=False,
    thread=None,
    number_bg="band",
):
    tiles, im, _ = instruments(font, scale_step=5)
    d = ImageDraw.Draw(im)
    d.rectangle((0, 96, 511, 294), "#242733")
    for i, (name, color) in enumerate(colors.items()):
        x, y = i % 16 * 32, 96 + i // 16 * 20
        tiles[name] = (x + 4, y + 2, x + 27, y + 17)
        d.rectangle((x, y, x + 31, y + 19), "#" + color)
        if name == "seat" and thread:
            upholstery(d, tiles[name], thread)
        elif name == "seat":
            for j in range(4):
                yy = y + j * 4 + 2
                d.line(
                    [(x + 4, yy), (x + 16, yy + 2), (x + 27, yy)],
                    (("#5197a6", "#307dad") if fleet else ("#983049", "#425689"))[
                        j % 2
                    ],
                )

    def label(name, x, y, w, h, copy, sz, fg, bg):
        d.rectangle((x, y, x + w - 1, y + h - 1), "#" + colors[bg])
        d.text(
            (x + w / 2, y + h / 2 - 1),
            copy,
            fill="#" + colors[fg],
            font=ImageFont.truetype(font, sz),
            anchor="mm",
        )
        tiles[name] = (x + 1, y + 1, x + w - 2, y + h - 2)

    label("set", 0, 190, 70, 50, number, 38, "mist", number_bg)
    if hasattr(c, "serial"):
        label("serial", 72, 190, 160, 50, str(c.serial), 36, "white", "rib")
    label("num", 236, 190, 56, 50, str(c.number), 36, "white", "navy")
    if fleet:
        label("fleet", 294, 190, 188, 50, str(c.serial), 41, "navy", "pearl")
    label("led", 0, 242, 138, 50, destination, 36, "jade", "screen")
    label("route", 140, 242, 241, 50, route, 32, "jade", "screen")
    label("pc", 221, 361, 289, 59, f"ITX    {number}", 39, "jade", "screen")
    buf = BytesIO()
    im.save(buf, "PNG")
    return tiles, buf.getvalue()
