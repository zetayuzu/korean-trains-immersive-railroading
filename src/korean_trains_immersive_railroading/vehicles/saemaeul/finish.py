import io

from PIL import Image, ImageDraw, ImageFont

from korean_trains_immersive_railroading.parts.finish import destination, upholstery

PAINT = {
    "blue": "317ecd",
    "sky": "5fa6df",
    "navy": "184788",
    "yellow": "ffbc18",
    "seam": "183756",
    "silver": "bbc2c7",
    "pearl": "e3e5de",
    "rib": "f5f3e9",
    "shadow": "86929e",
    "steel": "647382",
    "roof": "9ba6b0",
    "dark": "30383e",
    "rubber": "151c23",
    "iron": "495360",
    "rim": "b2b6b7",
    "red": "ae1638",
    "wine": "68102c",
    "velvet": "931233",
    "berry": "ce2545",
    "ivory": "fff9ec",
    "fabric": "ebdec4",
    "sand": "c4b69e",
    "chestnut": "83523b",
    "walnut": "5a322b",
    "oak": "996549",
    "glow": "fffad3",
    "stop": "cf3721",
    "blind": "c3b69f",
    "glass": "729aad",
    "glassedge": "38546b",
    "brass": "d29e4b",
    "teak": "af8263",
    "tread": "252937",
}
TILES = {
    "board": (8, 144, 503, 235),
    "car": (8, 360, 103, 455),
    "number": (118, 360, 374, 409),
    "cover": (118, 423, 374, 496),
    "exit": (388, 360, 503, 410),
}


def atlas(font):
    tiles = TILES.copy()
    image = Image.new("RGBA", (512, 512), "#a5adb0")
    draw = ImageDraw.Draw(image)
    for i, (name, rgb) in enumerate(PAINT.items()):
        x, y = i % 16 * 32, i // 16 * 32
        draw.rectangle(
            (x, y, x + 31, y + 31), "#" + rgb + ("26" if name == "glass" else "ff")
        )
        tiles[name] = (x + 10, y + 10, x + 21, y + 21)

    def text(x, y, label, size, color):
        face = ImageFont.truetype(font, size)
        draw.text((x, y), label, fill=color, anchor="mm", font=face)

    ink = "#163668"
    destination(
        image,
        tiles["board"],
        font,
        "새마을",
        "포항 ← 서울",
        ink,
        "Saemaeul",
        "Pohang",
        "Seoul",
    )
    upholstery(draw, tiles["berry"], "ed455b")
    draw.rectangle((0, 354, 110, 463), ink)
    text(55, 402, "4", 85, "white")
    draw.rectangle((111, 354, 381, 415), "#222c3a")
    text(246, 384, "새마을  1004", 32, "white")
    draw.rectangle((111, 417, 381, 505), "#fff9ec")
    text(246, 458, "새마을호", 28, "#8e909d")
    draw.rectangle((382, 353, 510, 417), "#15754d")
    text(445, 384, "출입문", 29, "white")
    png = io.BytesIO()
    image.save(png, format="PNG")
    return tiles, png.getvalue()
