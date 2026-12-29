"""Pixel stencils, enamel number plates and painted steel."""

from io import BytesIO

from PIL import Image, ImageDraw, ImageFont

COLORS = {
    "dark": "1e2225",
    "iron": "36393b",
    "rim": "787c7c",
    "steel": "505253",
    "axle": "646263",
    "rust": "624334",
    "dust": "836451",
    "white": "e3e5d9",
    "rail": "c4cac9",
    "light": "f0eee2",
    "gold": "eeb63b",
    "red": "ce452d",
    "black": "151c21",
    "oil": "164c86",
    "oil+": "2162a3",
    "oil-": "11365a",
    "sky": "3e7ab4",
    "cement": "a9b2b1",
    "cap": "bcc6c4",
    "shadow": "818d8e",
    "strap": "707b7f",
    "bed": "7b3830",
    "edge": "a0533f",
    "well": "502b29",
    "ocean": "29649e",
    "ocean+": "3776af",
    "ocean-": "1b4b7b",
    "clay": "a5472b",
    "clay+": "bc583b",
    "clay-": "783323",
    "pine": "2d7967",
    "pine+": "41957c",
    "pine-": "205b51",
}


MINERAL_COLORS = {
    "panel": "234b80",
    "enamel": "2f619e",
    "worn": "4476ac",
    "navy": "152f54",
    "lip": "6585a2",
    "scuff": "50545c",
    "liner": "30363e",
    "ore": "88624d",
    "ore+": "b68156",
    "ore-": "604941",
    "ore*": "bc936e",
    "coal": "282f39",
    "coal+": "3d4651",
    "coal-": "181b22",
    "coal*": "515763",
}


def atlas(font, car):
    im = Image.new("RGBA", (512, 512), "#181d20")
    d = ImageDraw.Draw(im)
    tiles = {}
    palette = COLORS | MINERAL_COLORS if car.mineral else COLORS
    # Keep swatch changes local to the wagons that use them.
    if car.kind == "tank":
        palette = COLORS | {"oil": "33383f", "oil+": "3d434b", "oil-": "282d34"}
    if car.boxes:
        palette = COLORS | {"bed": "204d85", "edge": "366da8"}
    for i, (name, color) in enumerate(palette.items()):
        x, y = i % 16 * 16, i // 16 * 16
        d.rectangle((x, y, x + 15, y + 15), "#" + color)
        tiles[name] = (x + 6, y + 6, x + 10, y + 10)

    def stencil(name, text, y, w, h, base, ink="white"):
        d.rectangle((0, y, w, y + h), "#" + palette[base])
        d.text(
            (w // 2, y + h // 2),
            text,
            font=ImageFont.truetype(str(font), int(h * 0.84)),
            anchor="mm",
            fill="#" + COLORS[ink],
        )
        tiles[name] = (1, y + 1, w - 1, y + h - 1)

    # The saved key can carry a former running number.
    serial = next(word for word in car.name.split() if word.isdecimal())
    if car.kind == "tank":
        stencil("number", serial, 64, 117, 44, "oil")
        stencil("capacity", "54", 201, 48, 35, "oil")
    elif car.mineral:
        stencil("series", serial[:3], 64, 90, 52, "panel", "light")
        stencil("unit", serial[3:], 202, 62, 52, "panel", "light")
    elif car.boxes:
        stencil("number", serial, 64, 180, 44, "bed", "light")
        stencil("type", "22G1" if len(car.boxes) == 2 else "42G1", 156, 84, 32, "dark")
    else:
        stencil("number", serial, 64, 148, 44, "dark")
    base = "panel" if car.mineral else "bed" if car.boxes else "dark"
    stencil("weight", f"자중 {car.mass_kg / 1000:.1f} t", 117, 148, 28, base)
    if not car.boxes:
        label = {"ore": "광석", "coal": "유연탄"}.get(
            car.mineral, "유류" if not car.slots else "벌크시멘트"
        )
        stencil("cargo", label, 156, 152, 32, base)
    for i, col in enumerate(car.boxes):
        stencil("code" + col, f"KRLU {serial}{i}", 200 + i * 36, 182, 26, col + "-")
    # Hand-cut freight mark with twin speed bars, kept opaque over the ribs.
    for i, col in enumerate(car.boxes):
        y = 294 + 80 * i
        d.rectangle((0, y, 201, y + 59), "#" + COLORS[col])
        for x in (0, 16):
            for j in range(8):
                d.rectangle(
                    (x + 6 + j * 3, y + 7 + j * 5, x + 16 + j * 3, y + 12 + j * 5),
                    "#f8bc3c",
                )
        for off, rows in enumerate(
            (
                (
                    "1100011",
                    "1100110",
                    "1101100",
                    "1111000",
                    "1101100",
                    "1100110",
                    "1100011",
                ),
                (
                    "1111110",
                    "1100011",
                    "1100011",
                    "1111110",
                    "1101100",
                    "1100110",
                    "1100011",
                ),
                ("1100000",) * 5 + ("1111111",) * 2,
            )
        ):
            for j, row in enumerate(rows):
                for k, v in enumerate(row):
                    if v == "1":
                        u, t = 54 + 48 * off + 6 * k + 6 - j, y + 9 + 6 * j
                        d.rectangle((u, t, u + 6, t + 5), "#f3efe1")
        tiles["mark" + col] = (1, y + 1, 200, y + 58)
    buf = BytesIO()
    im.save(buf, "PNG")
    return tiles, buf.getvalue()
