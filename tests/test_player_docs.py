"""Both guides and the shared gallery should lead to the same trains."""

import re
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
GALLERY = ROOT / "docs/gallery"


def test_player_routes():
    pages = {page.name: page.read_text() for page in GALLERY.glob("*.md")}
    index = pages.pop("README.md")
    assert pages and set(re.findall(r'href="([\w.-]+\.md)"', index)) == pages.keys()
    for suffix in ("", ".ko"):
        home = (ROOT / f"README{suffix}.md").read_text()
        guide = (ROOT / f"docs/trains{suffix}.md").read_text()
        assert f"docs/trains{suffix}.md" in home
        for text in (home, guide):
            assert set(re.findall(r"gallery/([\w.-]+\.md)", text)) == pages.keys() | {
                "README.md"
            }
        for name, page in pages.items():
            assert "](README.md)" in page
            anchor = re.search(r"\.\./trains\.md#([\w-]+)", page)
            assert anchor
            _, marker, rest = guide.partition(f'<a id="{anchor[1]}"></a>')
            assert marker, f"Missing guide section for {name}"
            section = rest.partition("\n## ")[2].partition("\n## ")[0]
            assert f"](gallery/{name}" in section


def test_gallery_photos():
    for page in GALLERY.glob("*.md"):
        images = set(re.findall(r"([\w/-]+\.webp)", page.read_text()))
        assert images, page
        for image in images:
            assert (GALLERY / image).is_file(), image


def test_gallery_photos_have_no_embedded_metadata():
    for path in GALLERY.rglob("*.webp"):
        with Image.open(path) as photo:
            assert photo.format == "WEBP", path
            assert not {"exif", "xmp", "icc_profile"} & photo.info.keys(), path
