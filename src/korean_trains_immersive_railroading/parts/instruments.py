import math

from PIL import Image, ImageDraw, ImageFont

PAINT = {
    "mist": "a6abaf",
    "white": "f0f1ee",
    "pearl": "e3e6e6",
    "silver": "d1d6db",
    "shade": "bcc4ca",
    "edge": "939fab",
    "blue": "15469e",
    "navy": "103978",
    "red": "ec312d",
    "roof": "78838e",
    "mask": "414e60",
    "rubber": "131926",
    "ink": "0c1523",
    "lens": "26415a",
    "glass": "24354e55",
    "lamp": "fff4ce",
    "ice": "a4e8fa",
    "skirt": "384352",
    "keel": "202a39",
    "seam": "566373",
    "chrome": "b2bfc6",
    "dark": "252b36",
    "shadow": "1e2732",
    "steel": "646e77",
    "iron": "424a53",
    "bronze": "a89879",
    "dust": "706761",
    "ruby": "cb2d33",
    "ceramic": "533639",
    "seat": "274570",
    "slate": "343947",
    "screen": "0a1119",
    "yellow": "ffbd35",
    "green": "56cc94",
    "aqua": "60c5cd",
}


def instruments(font, *, scale_step=10):
    im = Image.new("RGBA", (512, 512), "#ffffff")
    draw = ImageDraw.Draw(im)
    tiles = {}
    for i, (k, col) in enumerate(PAINT.items()):
        x, y = 32 * (i % 16), 32 * (i // 16)
        draw.rectangle((x, y, x + 31, y + 31), "#" + col)
        tiles[k] = (x + 9, y + 9, x + 22, y + 22)

    def label(name, rect, txt, sz, bg, fg):
        a, b, c, d = rect
        draw.rectangle(rect, bg)
        draw.text(
            ((a + c) / 2, (b + d) / 2),
            txt,
            fill=fg,
            font=ImageFont.truetype(font, sz),
            anchor="mm",
        )
        tiles[name] = (a + 2, b + 2, c - 2, d - 2)

    for i, txt in enumerate(("견인", "역전", "제동", "기적", "시동")):
        label(txt, (i * 100, 300, i * 100 + 96, 341), txt, 28, "#141c2a", "#ffffed")
    draw.rectangle((0, 350, 159, 509), "#111820")
    for n in range(31):
        angle = math.radians(-130 + 260 * n / 30)

        def polar(r, angle=angle):
            return 80 + r * math.sin(angle), 430 - r * math.cos(angle)

        draw.line(
            [polar(68), polar(54 if n % 5 == 0 else 62)],
            fill="#ffda62" if n >= 29 else "#ededda",
            width=3,
        )
        if n % 5 == 0:
            draw.text(
                polar(43),
                str(n * scale_step),
                font=ImageFont.truetype(font, 13),
                anchor="mm",
                fill="#ffffff",
            )
    draw.text(
        (80, 474),
        "km/h",
        font=ImageFont.truetype(font, 17),
        anchor="mm",
        fill="#ffffff",
    )
    tiles["speed"] = (2, 352, 157, 507)
    # Common backing plate for the train identifier on the cab display.
    draw.rectangle((221, 361, 509, 420), "#142b3e")
    return tiles, im, label
