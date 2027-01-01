"""The engine serves any site folder, taking everything specific from its
``site.toml``.  These tests build a second, unrelated site to prove it."""

import pytest

from flash_cards import create_app
from flash_cards.config import load_site
from flash_cards.static_site import build

SITE_TOML = """
id = "kitchen"
name = "Kitchen Flash Cards"
short_name = "Kitchen Cards"
description = "Cards about cooking."
card_description = "A cooking card."
url_prefix = "/cards/kitchen"

[sections]
required = ["Summary", "Method"]
summary = "Summary"
formula = "Ratio"

[topics]
"Bread & Dough" = "#123456"
"""

CARD = """# {name}

**Topic:** Bread & Dough
**Tags:** one, two, three
**Author:** Unknown

---

## Summary

{name} explained.

## Ratios

Five parts flour.

## Method

Knead.
"""


@pytest.fixture
def root(tmp_path):
    root = tmp_path / "kitchen"
    cards = root / "cards" / "bread"
    cards.mkdir(parents=True)
    (root / "site.toml").write_text(SITE_TOML, encoding="utf-8")
    for name in ("Dough", "Loaf"):
        (cards / f"{name.lower()}.md").write_text(
            CARD.format(name=name), encoding="utf-8"
        )
    (root / "edges.json").write_text(
        '[{"source": "bread/dough", "target": "bread/loaf"}]', encoding="utf-8"
    )
    return root


def test_builds_from_its_own_settings_alone(root, tmp_path):
    out = tmp_path / "dist"
    site = load_site(root)
    # A full build also fails on any link that no file serves.
    build(create_app(site), out, site.url_prefix)

    assert (root / "graph.db").is_file()
    pages = {p: p.read_text(encoding="utf-8") for p in out.rglob("*.html")}
    for page, html in pages.items():
        for other in ("Quantitative", "QF Flash", "/flashcards"):
            assert other not in html, (page, other)

    card = pages[out / "card/bread/loaf.html"]
    assert "Loaf — Kitchen Cards" in card
    assert "Loaf explained." in card  # description comes from the summary section
    assert "'kitchen:visited_cards'" in card
    assert 'const FC_STORAGE_PREFIX = "kitchen:";' in card
    assert "Five parts flour." in pages[out / "formulas.html"]
    assert (out / "topic/bread-dough.html").is_file()
    assert "'kitchen:quiz_known'" in pages[out / "quiz/bread-dough.html"]


def test_storage_prefix_can_be_left_empty(root):
    (root / "site.toml").write_text(
        'storage_prefix = ""\n' + SITE_TOML, encoding="utf-8"
    )
    html = create_app(root).test_client().get("/card/bread/loaf").get_data(as_text=True)
    assert "'visited_cards'" in html
    assert "FC_STORAGE_PREFIX" not in html


def test_unknown_topic_stops_startup(root):
    (root / "cards/bread/dough.md").write_text(
        CARD.format(name="Dough").replace("Bread & Dough", "Sauces"), encoding="utf-8"
    )
    with pytest.raises(ValueError, match=r"Unknown topic 'Sauces'.*site\.toml"):
        create_app(root)


def test_removing_a_topic_invalidates_the_cached_cards(root):
    create_app(root)
    (root / "site.toml").write_text(
        SITE_TOML.replace("Bread & Dough", "Sauces"), encoding="utf-8"
    )
    with pytest.raises(ValueError, match="Unknown topic"):
        create_app(root)


@pytest.mark.parametrize(
    ("old", "new", "message"),
    [
        ('id = "kitchen"', 'id = "My Kitchen"', "'id' must be"),
        ('name = "Kitchen Flash Cards"\n', "", "'name' must be"),
        ('url_prefix = "/cards/kitchen"', 'storage_prefix = "a\'b"', "storage_prefix"),
        ('required = ["Summary", "Method"]', 'required = "Summary"', "required"),
        (
            '"Bread & Dough" = "#123456"',
            '"Bread & Dough" = "#123456"\n"Bread Dough" = "#654321"',
            "share a URL slug",
        ),
    ],
)
def test_bad_settings_are_reported(root, old, new, message):
    (root / "site.toml").write_text(SITE_TOML.replace(old, new), encoding="utf-8")
    with pytest.raises(ValueError, match=message):
        load_site(root)


def test_folder_without_settings_is_reported(tmp_path):
    with pytest.raises(ValueError, match=r"No site\.toml"):
        load_site(tmp_path)
