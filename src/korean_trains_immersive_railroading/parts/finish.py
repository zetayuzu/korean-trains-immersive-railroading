"""Small, high contrast signs and discontinuous fabric highlights for IR atlases."""

from PIL import Image, ImageDraw, ImageFont


def destination(
    image, tile, font, service, route, accent, service_en, left_en, right_en
):
    """Draw one enamel plate at its own resolution. Preserve the atlas margin."""
    ink = "#172e52"
    paper = "#fff6de"
    plate = Image.new("RGB", (198, 36), paper)
    pen = ImageDraw.Draw(plate)
    pen.fontmode = "1"
    pen.rectangle((0, 0, 67, 35), fill=accent)
    pen.rectangle((0, 0, 197, 35), outline=ink)

    def label(text, center, bounds, face, color):
        # A Korean syllable can touch the frame even when its baseline fits.
        left, top, right, bottom = pen.textbbox(center, text, font=face, anchor="mm")
        x0, y0, x1, y1 = bounds
        if not text.strip() or not (
            x0 <= left < right <= x1 and y0 <= top < bottom <= y1
        ):
            raise ValueError(f"Destination label does not fit: {text!r}")
        pen.text(center, text, font=face, anchor="mm", fill=color)

    face = ImageFont.truetype(font, 18)
    label(service, (34, 12), (1, 1, 68, 23), face, "white")
    label(route, (133, 12), (68, 1, 197, 23), face, ink)
    small = ImageFont.truetype(font, 10)
    label(service_en, (34, 28), (1, 23, 68, 35), small, "white")
    label(left_en, (102, 28), (68, 23, 133, 35), small, ink)
    label(right_en, (164, 28), (133, 23, 197, 35), small, ink)
    x0, y0, x1, y1 = tile
    image.paste(
        plate.resize((x1 - x0 + 1, y1 - y0 + 1), Image.Resampling.NEAREST), (x0, y0)
    )


def upholstery(draw, tile, thread):
    """Sparse woven checks on the pad itself, without extra floating geometry."""
    x, y, r, b = tile
    for j in range(2, b - y, 4):
        for i in range(2 + j % 8 // 4 * 3, r - x, 6):
            draw.line((x + i, y + j, x + i + 1, y + j), fill="#" + thread)


PAINT = {
    "white": "ecf0f1",
    "pearl": "dfe4e8",
    "mist": "c7cfd6",
    "seam": "99a6b4",
    "navy": "154699",
    "blue": "113779",
    "steel": "657383",
    "iron": "414953",
    "ink": "101b2e",
    "dark": "202834",
    "silver": "b2bfca",
    "aqua": "00bac1",
    "rose": "e33138",
    "glass": "26568164",
    "rubber": "131a24",
    "spring": "525967",
    "ice": "779ec1",
    "ivory": "fff1d6",
    "warm": "e6d8bf",
    "trim": "b79774",
    "light": "fff8d8",
    "seat": "1c516e",
    "back": "183751",
    "pillow": "e9e2d4",
    "leather": "816863",
    "hide": "584646",
    "linen": "c6ab94",
    "rug": "385065",
    "aisle": "516b76",
    "screen": "0e1d32",
    "red": "ff5059",
    "jade": "58e4bb",
    "gold": "f3c673",
}
