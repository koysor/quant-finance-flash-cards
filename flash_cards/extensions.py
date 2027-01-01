import os

from flask import current_app

from flash_cards.config import Site


def current_site() -> Site:
    """The settings of the site the current app serves."""
    return current_app.config["SITE"]


def edge_edit_enabled() -> bool:
    """
    True when ``ALLOW_EDGE_EDIT=1`` switches on the remove-link button.  That is
    the only runtime write: it makes request database connections writable and
    creates the CSRF token.
    """
    return os.environ.get("ALLOW_EDGE_EDIT") == "1"
