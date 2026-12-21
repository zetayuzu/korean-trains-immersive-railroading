import io

from PIL import ImageDraw

from korean_trains_immersive_railroading.parts.instruments import instruments


def atlas(font):
    tiles, im, label = instruments(font)
    draw = ImageDraw.Draw(im)
    label("unit", (325, 101, 510, 178), "042", 64, "#f0f1ee", "#253444")
    label("serial", (0, 158, 312, 202), "KTX     100 042", 30, "#15469e", "#f1f4fa")
    label("flag", (0, 210, 411, 292), "KTX    042", 48, "#337c9e", "#e6f4f5")
    for j, c in enumerate(("#ee4033", "#ffbc3b", "#52b381")):
        x = 12 + j * 22
        draw.polygon([(x, 215), (x + 19, 215), (x + 69, 287), (x + 50, 287)], c)
    label("pc", (221, 361, 509, 420), "KTX   042", 37, "#142b3e", "#b1f3ef")
    png = io.BytesIO()
    im.save(png, "PNG")
    return tiles, png.getvalue()
