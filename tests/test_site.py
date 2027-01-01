"""This site's content and settings.  The engine is tested in its own repository."""

from pathlib import Path

from flash_cards import checks
from flash_cards.config import load_site

SITE = load_site(Path(__file__).resolve().parent.parent)


def test_every_card_and_edge_passes():
    assert checks.run(SITE, []) == 0


def test_readers_keep_their_saved_progress():
    """Browsers hold progress under unprefixed keys; a prefix would lose it."""
    assert SITE.storage_prefix == ""
