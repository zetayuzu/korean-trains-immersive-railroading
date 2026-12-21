import math

from PIL import Image, ImageDraw, ImageFont

SIZE = 1024


def atlas(font):
    img = Image.new("RGBA", (SIZE, SIZE), "#303538")
    tiles = {}
    draw = ImageDraw.Draw(img)
    colors = {
        "black": "16191c",
        "steel": "69727b",
        "rim": "a6acb5",
        "iron": "3d4650",
        "seat": "30455b",
        "dark": "282d32",
        "red": "e02820",
        "gold": "ffbe32",
        "white": "fff8de",
        "green": "55e799",
        "rubber": "202124",
        "amber": "e38639",
        "royal": "1744a4",
        "navy": "102f75",
        "sky": "3265bd",
        "blue_edge": "214c98",
        "crimson": "b91927",
        "scarlet": "eb3441",
        "wine": "95212c",
        "coral": "ff5251",
        "china": "e4e8eb",
        "shade": "c1ccd6",
        "seam": "a6b4c0",
        "soot": "101922",
        "oil": "222c36",
        "graphite": "313f4c",
        "cast": "393d42",
        "grease": "181b22",
        "wear": "847160",
        "hose": "171a1f",
        "brake": "605852",
        "enamel": "073782",
        "sun": "4187c2",
        "slate": "506070",
        "dull": "758391",
        "nickel": "abb8c2",
        "copper": "925037",
        "hazard": "ffb92b",
        "mint": "aec5b6",
        "sage": "859e92",
        "pine": "526c62",
        "trim": "d1dfcc",
        "glass": "#9cdeff22",
        "bulb": "fff4c5",
        "brass": "bd914d",
    }
    for i, (name, color) in enumerate(colors.items()):
        a = i * 16
        draw.rectangle((a, 0, a + 15, 15), "#" + color.lstrip("#"))
        tiles[name] = (a + 8, 8, a + 8, 8)

    def label(name, rect, txt, pt, bg, fg):
        x, y, w, h = rect
        draw.rectangle((x - 2, y - 2, x + w + 2, y + h + 2), bg)
        draw.text(
            (x + w / 2, y + h / 2),
            txt,
            font=ImageFont.truetype(str(font), pt),
            anchor="mm",
            fill=fg,
        )
        tiles[name] = (x, y, x + w, y + h)

    for i, txt in enumerate(
        ["가감간", "자동제동", "역전기", "단독제동", "기관시동", "기적", "종"]
    ):
        label(
            txt,
            (14 + i % 5 * 156, 188 + 65 * (i // 5), 147, 48),
            txt,
            31,
            "#252930",
            "#fffbd9",
        )
    label("caution", (16, 590, 231, 83), "제동 확인", 40, "#8b3822", "#fff2ce")
    label("power", (264, 590, 231, 83), "주회로", 41, "#252930", "#fff2ce")
    # Redraw a live dial calibrated to IR's 0..maximum-speed readout.
    draw.ellipse((820, 5 + 32, 938, 155), "#f8f7f1", outline="black", width=3)
    for speed in range(0, 151, 10):
        a = math.radians(-130 + 260 * speed / 150)

        def tick(r, a=a):
            return 879 + r * math.sin(a), 96 - r * math.cos(a)

        draw.line((tick(47), tick(54)), fill="black", width=2)
        if speed % 30 == 0:
            draw.text(
                tick(37),
                str(speed),
                font=ImageFont.truetype(str(font), 12),
                fill="black",
                anchor="mm",
            )
    draw.text((879, 119), "km/h", fill="black", anchor="mm")
    tiles["dial"] = (820, 5 + 32, 938, 155)
    label("warning", (542, 585, 254, 90), "전차선주의", 43, "#fff6ec", "#9b2c29")
    label("safe", (14, 354, 145, 58), "안 전", 43, "#1744a4", "#ffd551")
    label("check", (178, 354, 145, 58), "확 인", 43, "#1744a4", "#ffd551")
    label("monitor", (350, 350, 238, 86), "DL 7315", 52, "#12252a", "#a0ffdc")
    label("volts", (620, 350, 198, 56), "BATTERY", 32, "#272e33", "#e8eadf")
    return img, tiles
