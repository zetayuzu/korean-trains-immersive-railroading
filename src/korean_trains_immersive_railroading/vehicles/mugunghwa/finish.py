import io

from PIL import Image, ImageDraw, ImageFont

from korean_trains_immersive_railroading.parts.finish import destination, upholstery
from korean_trains_immersive_railroading.parts.markings import WORD

PAINT = {
    "enamel": "eeeae1",
    "shade": "cbcbd0",
    "edge": "abafb9",
    "white": "faf9ee",
    "red": "e92636",
    "red_light": "ff5150",
    "blue": "123ba2",
    "navy": "10265b",
    "blue_light": "2954c6",
    "ink": "0b1736",
    "logo": "143783",
    "roof": "c7ccd0",
    "seam": "919ba8",
    "rubber": "11151d",
    "trim": "222933",
    "seal": "1a343c",
    "glass": "196061",
    "frost": "829c9f",
    "acrylic": "22c8af",
    "silver": "a2b3bc",
    "steel": "707c8a",
    "dark": "24272a",
    "iron": "464748",
    "rim": "8e9094",
    "dust": "635e5b",
    "grease": "16181d",
    "slot": "323337",
    "light": "ffd364",
    "orange": "eb7635",
    "hall": "dcd9d0",
    "floor": "377787",
    "floor_edge": "2d5668",
    "teal": "247b85",
    "lilac": "6864ac",
    "cobalt": "34368c",
    "cloth": "282474",
    "indigo": "191950",
    "marine": "252960",
    "rim_blue": "454da9",
    "cyan": "3dceda",
    "rail": "288d96",
    "bulb": "fff6db",
    "tray": "858b98",
    "ice": "c6f6f7",
    "night": "14373c",
    "lamp": "b51923",
    "bronze": "918171",
}


def atlas(font):
    img = Image.new("RGBA", (512, 512), "#eeeeee")
    draw = ImageDraw.Draw(img)
    tiles = {}
    alpha = {"glass": "59", "acrylic": "a8"}
    for i, (name, hexcode) in enumerate(PAINT.items()):
        x, y = i % 16 * 32, i // 16 * 32
        draw.rectangle(
            (x, y, x + 31, y + 31),
            "#" + hexcode + alpha.get(name, "ff"),
        )
        tiles[name] = (x + 8, y + 8, x + 23, y + 23)

    def label(x, y, text, size, color):
        draw.text(
            (x, y), text, fill=color, font=ImageFont.truetype(font, size), anchor="mm"
        )

    # Only small service markings use print. Main side emblem is raised geometry.
    tiles["board"] = (3, 115, 508, 199)
    destination(
        img,
        tiles["board"],
        font,
        "무궁화",
        "서울 → 부산",
        "#b21632",
        "Mugunghwa",
        "Seoul",
        "Busan",
    )
    upholstery(draw, tiles["cobalt"], PAINT["lilac"])
    draw.rectangle((0, 215, 108, 323), "#1843a5")
    label(54, 265, "5", 80, "white")
    tiles["car"] = (3, 218, 105, 320)
    draw.rectangle((118, 215, 381, 286), "#2c323c")
    label(249, 248, "무궁화  12541", 30, "#fffde7")
    tiles["number"] = (120, 217, 379, 284)
    draw.rectangle((390, 215, 510, 279), "#18654d")
    label(449, 245, "출입문", 28, "white")
    tiles["exit"] = (392, 218, 508, 276)
    draw.rectangle((0, 340, 276, 462), "#f3f1e9")
    # Reuse the side emblem as printed fabric. No repeated geometry per seat.
    for y, row in enumerate(WORD):
        for x, cell in enumerate(row):
            if cell == "#":
                u = 138 + 3 * (x - len(row) // 2) + 4 - y
                v = 383 + 3 * y
                draw.rectangle((u, v, u + 2, v + 2), "#648799")
    tiles["cover"] = (4, 344, 272, 458)
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    return tiles, buf.getvalue()
