"""Shared pytest fixtures for the flash card application."""

import pytest
import os
import sys
from dataclasses import replace
from pathlib import Path

# Add project root to path so 'flash_cards' can be imported
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from flash_cards import create_app
from flash_cards.config import load_site

SITE = load_site(Path(__file__).resolve().parent.parent)

# create_app() refuses to start without SECRET_KEY unless FLASK_DEBUG is on.
os.environ.setdefault("SECRET_KEY", "test-secret-key")


@pytest.fixture(scope="session")
def _template_db(tmp_path_factory):
    """Build graph.db once per session; each test copies it."""
    path = tmp_path_factory.mktemp("template") / "graph.db"
    create_app(replace(SITE, db_path=path))
    return path


@pytest.fixture
def app(tmp_path, _template_db):
    # Isolate writable state: tests must never touch the real graph.db or edges.json.
    import shutil

    edges = tmp_path / "edges.json"
    shutil.copy(SITE.edges_path, edges)
    shutil.copy(_template_db, tmp_path / "graph.db")
    app = create_app(replace(SITE, db_path=tmp_path / "graph.db", edges_path=edges))
    app.config.update(
        {
            "TESTING": True,
        }
    )
    # Use a dummy resources config if not present
    if "RESOURCES" not in app.config:
        app.config["RESOURCES"] = {}
    yield app


@pytest.fixture
def client(app):
    return app.test_client()
