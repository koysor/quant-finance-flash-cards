"""Every card meets the mechanical authoring rules in scripts/check_cards.py."""

from pathlib import Path

import pytest

from flash_cards.config import load_site
from scripts.check_cards import check_card

SITE = load_site(Path(__file__).resolve().parent.parent)
CARDS = sorted(SITE.cards_dir.rglob("*.md"))

VALID = """# Name

**Topic:** Risk
**Tags:** one, two, three
**Author:** Unknown

---

## Definition

Text.

## Key Formula

$$x$$

## Example

Text.

## Remember

Text.
"""


def test_all_cards_pass():
    assert CARDS
    failures = {
        card.name: errors
        for card in CARDS
        if (errors := check_card(card.read_text(encoding="utf-8"), SITE)[0])
    }
    assert not failures


def test_valid_card_has_no_findings():
    assert check_card(VALID, SITE) == ([], [])


@pytest.mark.parametrize(
    ("old", "new", "expected"),
    [
        ("Risk", "Alchemy", "unknown topic"),
        ("**Author:** Unknown\n", "", "no **Author:**"),
        ("## Example", "## Worked", "'## Example'"),
        ("Text.", "The color.", "American spelling 'color'"),
        ("Text.", "| $|x|$ |", "bare '|'"),
        ("Text.", r"Here \(x\).", "not \\(...\\)"),
    ],
)
def test_broken_card_is_reported(old, new, expected):
    errors, _ = check_card(VALID.replace(old, new, 1), SITE)
    assert any(expected in error for error in errors), errors


def test_style_limits_only_warn():
    text = VALID.replace("one, two, three", "one").replace("Text.", "word " * 151, 1)
    errors, warnings = check_card(text, SITE)
    assert not errors
    assert len(warnings) == 2
