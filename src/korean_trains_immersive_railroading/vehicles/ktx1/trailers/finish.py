import io

from PIL import Image, ImageDraw, ImageFont

from korean_trains_immersive_railroading.parts.finish import PAINT, upholstery


def atlas(font, car):
    im = Image.new("RGBA", (512, 512), "#ffffff")
    draw = ImageDraw.Draw(im)
    tiles = {}
    for i, (key, value) in enumerate(PAINT.items()):
        x, y = i % 16 * 32, i // 16 * 32
        draw.rectangle((x, y, x + 31, y + 31), "#" + value)
        tiles[key] = (x + 9, y + 9, x + 22, y + 22)

    def label(key, x, y, w, h, txt, sz, fg, bg):
        draw.rectangle((x, y, x + w - 1, y + h - 1), "#" + PAINT[bg])
        draw.text(
            (x + w / 2, y + h / 2 - 1),
            txt,
            anchor="mm",
            font=ImageFont.truetype(font, sz),
            fill="#" + PAINT[fg],
        )
        tiles[key] = (x + 2, y + 2, x + w - 2, y + h - 2)

    upholstery(draw, tiles["seat"], "336984")
    kind = "특실" if car.first else "일반실"
    label("panel", 0, 100, 203, 62, "부산", 44, "red", "screen")
    label("class", 218, 100, 160, 62, kind, 41, "ink", "white")
    label(
        "badge",
        0,
        170,
        120,
        92,
        str(car.number) if car.number else "KTX",
        57,
        "ink",
        "white",
    )
    label("display", 0, 272, 465, 111, "서울   KTX   부산", 55, "jade", "screen")
    png = io.BytesIO()
    im.save(png, "PNG")
    return tiles, png.getvalue()
