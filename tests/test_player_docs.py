"""Follow local links as a player would, including Markdown and inline HTML."""

from pathlib import Path
from urllib.parse import unquote, urlsplit

import pytest
from bs4 import BeautifulSoup
from markdown_it import MarkdownIt
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
GALLERY = ROOT / "docs/gallery"
INDEX = GALLERY / "README.md"
TRAINS = set(GALLERY.glob("*.md")) - {INDEX}
GUIDES = ROOT / "docs/trains.md", ROOT / "docs/trains.ko.md"
HOMES = ROOT / "README.md", ROOT / "README.ko.md"


@pytest.fixture(scope="module")
def pages():
    markdown = MarkdownIt().enable("table")
    return {
        path: BeautifulSoup(
            markdown.render(path.read_text(encoding="utf-8")), "html.parser"
        )
        for path in (*HOMES, *GUIDES, INDEX, *TRAINS)
    }


def local_target(page, href):
    url = urlsplit(href)
    if url.scheme or url.netloc:
        return None
    return (page.parent / unquote(url.path)).resolve() if url.path else page


def test_local_links_and_sections(pages):
    for path, page in pages.items():
        for link in page.select("a[href]"):
            href = link["href"]
            target = local_target(path, href)
            if target is None:
                continue
            assert target.is_relative_to(ROOT) and target.is_file(), (path, href)
            anchor = unquote(urlsplit(href).fragment)
            if anchor:
                doc = pages[target]
                # The README installation headings have automatic GitHub anchors.
                assert doc.find(id=anchor) or any(
                    h.get_text().casefold() == anchor for h in doc.select("h2")
                ), (path, href)


def test_gallery_navigation(pages):
    def links(path):
        return {local_target(path, a["href"]) for a in pages[path].select("a[href]")}

    assert TRAINS and TRAINS <= links(INDEX)
    for home, guide in zip(HOMES, GUIDES, strict=True):
        assert TRAINS | {INDEX, guide} <= links(home)
        assert TRAINS | {INDEX} <= links(guide)
        for train in TRAINS:
            assert INDEX in links(train)
            # The shared gallery returns to the English guide. Both guides use
            # the same section IDs, even when a train has several subsections.
            sections = {
                urlsplit(a["href"]).fragment
                for a in pages[train].select("a[href]")
                if local_target(train, a["href"]) == GUIDES[0]
            }
            assert sections, train
            for section in sections:
                marker = pages[guide].find(id=section)
                assert marker, (guide, section)
                heading = marker.find_next(["h2", "h3"])
                if heading.name == "h3":
                    heading = heading.find_previous("h2")
                assert any(
                    local_target(guide, a["href"]) == train
                    and a.find_previous("h2") is heading
                    for a in pages[guide].select("a[href]")
                ), (guide, section, train)


def test_photos_open_the_right_page_or_original(pages):
    published = set()
    for path in (*HOMES, INDEX, *TRAINS):
        photos = set()
        for img in pages[path].select("img"):
            image = local_target(path, img["src"])
            if image is None:
                continue
            assert image.is_file() and image.is_relative_to(GALLERY), (path, image)
            assert img.get("alt", "").strip(), (path, image)
            link = img.find_parent("a", href=True)
            assert link, (path, image)
            target = local_target(path, link["href"])
            if path in TRAINS:
                expected = image
            elif image.parent == GALLERY / "images":
                expected = INDEX if path in HOMES else image
            else:
                expected = GALLERY / f"{image.parent.name}.md"
            assert target == expected, (path, image)
            photos.add(image)
        assert photos, path
        published.update(photos)
    assert published == set(GALLERY.rglob("*.webp"))


def test_gallery_photos_have_no_embedded_metadata():
    for path in GALLERY.rglob("*.webp"):
        with Image.open(path) as photo:
            assert photo.format == "WEBP", path
            assert not {"exif", "xmp", "icc_profile"} & photo.info.keys(), path
