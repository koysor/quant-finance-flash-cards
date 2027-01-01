"""
SQLite persistence layer for the flash card graph store.

Schema
------
cards
    One row per Markdown file.  ``id`` is the card's URL path segment, e.g.
    ``stochastic-processes/brownian-motion``.  ``html_content`` is pre-rendered
    HTML stored at load time so page renders require no Markdown processing.
    ``notation`` and ``key_terms`` are JSON arrays of symbol/meaning objects
    extracted from the card's LaTeX at load time.  ``file_mtime`` is used to
    skip re-parsing cards whose source files have not changed since the last run.

edges
    Directed relationships between cards, loaded from ``edges.json``.
    ``source_id`` → ``target_id`` with a short ``label`` and a plain-English
    ``description``.  The edges table is fully replaced on each startup from
    the committed ``edges.json`` file, which is the canonical source of truth.

Both tables are created idempotently; ``init_db`` also runs ``ALTER TABLE``
migrations for columns added after the initial schema was deployed.
"""

import json
import logging
import os
import sqlite3
from collections.abc import Generator
from contextlib import contextmanager
from pathlib import Path
from typing import Any

from flask import g

from flash_cards.extensions import edge_edit_enabled

# Set by configure(); create_app() points them at the site folder.  They are
# module globals, so one process serves or builds one site at a time.
DB_PATH: Path
EDGES_PATH: Path


def configure(db_path: Path, edges_path: Path) -> None:
    """Use this database cache and this ``edges.json``."""
    global DB_PATH, EDGES_PATH
    DB_PATH, EDGES_PATH = db_path, edges_path


DDL = """
CREATE TABLE IF NOT EXISTS cards (
    id           TEXT PRIMARY KEY,
    name         TEXT NOT NULL,
    topic        TEXT NOT NULL,
    tags         TEXT NOT NULL,
    html_content TEXT NOT NULL,
    created_date TEXT NOT NULL DEFAULT '',
    author       TEXT NOT NULL DEFAULT '',
    file_mtime   REAL NOT NULL
);
CREATE TABLE IF NOT EXISTS edges (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    source_id   TEXT NOT NULL REFERENCES cards(id) ON DELETE CASCADE,
    target_id   TEXT NOT NULL REFERENCES cards(id) ON DELETE CASCADE,
    label       TEXT NOT NULL DEFAULT '',
    description TEXT NOT NULL DEFAULT '',
    created_at  TEXT NOT NULL DEFAULT (datetime('now'))
);
CREATE UNIQUE INDEX IF NOT EXISTS idx_edges_pair ON edges(source_id, target_id);

CREATE INDEX IF NOT EXISTS idx_edges_source ON edges(source_id);
CREATE INDEX IF NOT EXISTS idx_edges_target ON edges(target_id);
CREATE INDEX IF NOT EXISTS idx_cards_topic  ON cards(topic);
"""


class _ClosingConnection(sqlite3.Connection):
    """Connection whose ``with`` block commits and then closes it."""

    def __exit__(self, exc_type, exc, tb):
        try:
            return super().__exit__(exc_type, exc, tb)
        finally:
            self.close()


_bulk_conn: sqlite3.Connection | None = None


@contextmanager
def bulk_connection() -> Generator[sqlite3.Connection]:
    """
    Share one connection and one transaction between all ``db.py`` calls made
    outside a request context (startup card load), then commit and close it.
    """
    global _bulk_conn
    conn = _open_connection(sqlite3.Connection)
    _bulk_conn = conn
    try:
        yield conn
        conn.commit()
    except BaseException:
        conn.rollback()
        raise
    finally:
        _bulk_conn = None
        conn.close()


def _open_connection(
    factory: type[sqlite3.Connection] = _ClosingConnection,
) -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH, factory=factory)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA journal_mode = WAL")  # concurrent readers during writes
    conn.execute(
        "PRAGMA synchronous = NORMAL"
    )  # durable on OS crash; safe for derived cache
    conn.execute(
        "PRAGMA cache_size = -32000"
    )  # 32 MB in-process page cache per connection
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def _open_read_only() -> sqlite3.Connection:
    """
    Open a read-only connection for a request.  Outside edge-edit mode nothing
    writes to the database after startup, so request connections skip the
    PRAGMAs: WAL mode is already persisted in the file, and a per-connection
    page cache is discarded at the end of each request anyway.  This halves the
    cost of opening one (about 1.8 ms to 0.95 ms).
    """
    conn = sqlite3.connect(DB_PATH.resolve().as_uri() + "?mode=ro", uri=True)
    conn.row_factory = sqlite3.Row
    return conn


def get_db() -> sqlite3.Connection:
    """
    Return the SQLite connection for the current context.

    Inside a Flask request the connection is stored on ``g`` and reused for
    the lifetime of the request, then closed by the teardown registered in
    ``create_app()``.  It is read-only unless edge editing is on.  Outside a request context (startup, tests) a fresh
    connection is opened and returned directly; the caller owns its lifecycle.
    """
    if _bulk_conn is not None:
        # Startup load: always use its one shared transaction, even if some
        # other app's request context happens to be active (as under tests).
        return _bulk_conn
    try:
        if "db" not in g:
            g.db = (
                _open_connection(sqlite3.Connection)
                if edge_edit_enabled()
                else _open_read_only()
            )
        return g.db
    except RuntimeError:
        # No active application context — startup or test path.
        return _open_connection()


def init_db() -> None:
    """
    Create the database schema and run any pending column migrations.

    Safe to call on every startup — all DDL statements use ``IF NOT EXISTS``.
    Migrations use ``ALTER TABLE ... ADD COLUMN`` wrapped in a try/except so
    they silently succeed if the column already exists.
    """
    with get_db() as conn:
        conn.executescript(DDL)
        # Edges table: add description column introduced after initial release.
        try:
            conn.execute(
                "ALTER TABLE edges ADD COLUMN description TEXT NOT NULL DEFAULT ''"
            )
        except sqlite3.OperationalError as e:
            if "duplicate column" not in str(e).lower():
                raise

        # Cards table: add columns introduced after the initial schema.
        for col in (
            "created_date TEXT NOT NULL DEFAULT ''",
            "author TEXT NOT NULL DEFAULT ''",
            "notation TEXT NOT NULL DEFAULT '[]'",
            "key_terms TEXT NOT NULL DEFAULT '[]'",
        ):
            try:
                conn.execute(f"ALTER TABLE cards ADD COLUMN {col}")
            except sqlite3.OperationalError as e:
                if "duplicate column" not in str(e).lower():
                    raise


# ---------------------------------------------------------------------------
# Card queries
# ---------------------------------------------------------------------------


def upsert_card(card: dict[str, Any]) -> None:
    """
    Insert a card row or update it in place if the ID already exists.

    All fields are replaced on conflict so that editing a card's source file and
    restarting the server immediately reflects the change.

    Parameters
    ----------
    card
        Dict with keys matching the ``cards`` column names as returned by
        ``loader._parse_card()``.
    """
    sql = """
    INSERT INTO cards (id, name, topic, tags, html_content, created_date, author, notation, key_terms, file_mtime)
    VALUES (:id, :name, :topic, :tags, :html_content, :created_date, :author, :notation, :key_terms, :file_mtime)
    ON CONFLICT(id) DO UPDATE SET
        name         = excluded.name,
        topic        = excluded.topic,
        tags         = excluded.tags,
        html_content = excluded.html_content,
        created_date = excluded.created_date,
        author       = excluded.author,
        notation     = excluded.notation,
        key_terms    = excluded.key_terms,
        file_mtime   = excluded.file_mtime
    """
    with get_db() as conn:
        conn.execute(sql, card)


def get_meta(key: str) -> str | None:
    """Return the ``meta`` value stored under *key*, or ``None``."""
    with get_db() as conn:
        conn.execute(
            "CREATE TABLE IF NOT EXISTS meta (key TEXT PRIMARY KEY, value TEXT)"
        )
        row = conn.execute("SELECT value FROM meta WHERE key = ?", (key,)).fetchone()
    return row["value"] if row else None


def set_meta(key: str, value: str) -> None:
    """Store *value* under *key* in the ``meta`` table."""
    with get_db() as conn:
        conn.execute(
            "CREATE TABLE IF NOT EXISTS meta (key TEXT PRIMARY KEY, value TEXT)"
        )
        conn.execute(
            "INSERT INTO meta (key, value) VALUES (?, ?)"
            " ON CONFLICT(key) DO UPDATE SET value = excluded.value",
            (key, value),
        )


def get_stored_mtime(card_id: str) -> float | None:
    """
    Return the ``file_mtime`` stored for *card_id*, or ``None`` if not in the DB.
    """
    with get_db() as conn:
        row = conn.execute(
            "SELECT file_mtime FROM cards WHERE id = ?", (card_id,)
        ).fetchone()
    return row["file_mtime"] if row else None


def get_all_card_mtimes() -> dict[str, float]:
    """
    Return a mapping of ``card_id → file_mtime`` for every card in the database.

    Used by the loader to skip unchanged files in a single bulk query instead
    of issuing one SELECT per card file.
    """
    with get_db() as conn:
        return {
            r["id"]: r["file_mtime"]
            for r in conn.execute("SELECT id, file_mtime FROM cards").fetchall()
        }


def get_all_card_ids() -> set[str]:
    """Return the set of every card ID currently stored in the database."""
    with get_db() as conn:
        return {r[0] for r in conn.execute("SELECT id FROM cards").fetchall()}


def delete_card(card_id: str) -> None:
    """
    Permanently delete a card from the database.

    Called by the loader when a ``.md`` source file has been removed from disk
    so that stale entries do not linger in the cache.
    """
    with get_db() as conn:
        conn.execute("DELETE FROM cards WHERE id = ?", (card_id,))


def get_all_cards() -> list[sqlite3.Row]:
    """
    Return a lightweight summary of every card, ordered by topic then name.

    Columns: ``id``, ``name``, ``topic``, ``tags``.
    Used for the index page, search data, and the context processor.
    """
    with get_db() as conn:
        return conn.execute(
            "SELECT id, name, topic, tags FROM cards ORDER BY topic, name"
        ).fetchall()


def get_all_cards_with_content() -> list[sqlite3.Row]:
    """
    Return every card including ``html_content``, ordered by topic then name.

    Used by the /formulas aggregation page, which needs to extract the
    Key Formula section from the pre-rendered HTML of every card.
    """
    with get_db() as conn:
        return conn.execute(
            "SELECT id, name, topic, tags, html_content FROM cards ORDER BY topic, name"
        ).fetchall()


def get_card(card_id: str) -> sqlite3.Row | None:
    """
    Return all columns for a single card, or ``None`` if not found.

    Parameters
    ----------
    card_id
        Full card ID, e.g. ``stochastic-processes/brownian-motion``.
    """
    with get_db() as conn:
        return conn.execute("SELECT * FROM cards WHERE id = ?", (card_id,)).fetchone()


def get_topic_cards(topic: str) -> list[sqlite3.Row]:
    """
    Return all cards in *topic*, ordered alphabetically by name.

    Columns: ``id``, ``name``.  Used to build prev/next navigation on the
    card detail page.
    """
    with get_db() as conn:
        return conn.execute(
            "SELECT id, name FROM cards WHERE topic = ? ORDER BY name", (topic,)
        ).fetchall()


def get_all_cards_by_date() -> list[sqlite3.Row]:
    """
    Return all cards ordered by ``created_date`` descending, then name ascending.

    Columns: ``id``, ``name``, ``topic``, ``tags``, ``created_date``, ``author``.
    """
    with get_db() as conn:
        return conn.execute(
            "SELECT id, name, topic, tags, created_date, author"
            " FROM cards ORDER BY created_date DESC, name ASC"
        ).fetchall()


def get_cards_by_date_range(
    start_date: str | None = None,
    end_date: str | None = None,
    order: str = "ASC",
) -> list[sqlite3.Row]:
    """
    Return cards whose ``created_date`` falls within an optional date range.

    Parameters
    ----------
    start_date
        Inclusive lower bound as a string (``YYYY-MM-DD`` or ``YYYY-MM-DD HH:MM:SS``).
    end_date
        Inclusive upper bound in the same format.
    order
        ``"ASC"`` or ``"DESC"`` — applied to ``created_date``.

    Columns returned: ``id``, ``name``, ``topic``, ``tags``, ``created_date``, ``author``.
    """
    _ORDER = {"ASC": "ASC", "DESC": "DESC"}
    if order not in _ORDER:
        raise ValueError(
            f"Invalid order direction: {order!r}. Must be 'ASC' or 'DESC'."
        )

    query = "SELECT id, name, topic, tags, created_date, author FROM cards WHERE 1=1"
    params = []

    if start_date:
        query += " AND created_date >= ?"
        params.append(start_date)
    if end_date:
        query += " AND created_date <= ?"
        params.append(end_date)

    query += f" ORDER BY created_date {_ORDER[order]}, name ASC"

    with get_db() as conn:
        return conn.execute(query, params).fetchall()


def find_cards_by_slug(slug: str) -> list[sqlite3.Row]:
    """
    Return every card whose ID ends with ``/<slug>``.

    Used for cross-topic slug resolution when a requested URL is not found
    verbatim in the database.  The caller redirects (1 match) or renders a
    disambiguation page (2+ matches).

    Parameters
    ----------
    slug
        The final path segment of a card ID, e.g. ``sharpe-ratio``.

    Columns returned: ``id``, ``name``, ``topic``.
    """
    # Escape LIKE special characters before building the pattern.
    # SQLite LIKE treats '%', '_', and the escape char itself as special.
    # See https://www.sqlite.org/lang_expr.html#the_like_glob_regexp_match_and_extract_operators
    safe_slug = slug.replace("\\", "\\\\").replace("%", "\\%").replace("_", "\\_")
    with get_db() as conn:
        return conn.execute(
            "SELECT id, name, topic FROM cards WHERE id LIKE ? ESCAPE '\\'",
            (f"%/{safe_slug}",),
        ).fetchall()


def get_random_card() -> sqlite3.Row | None:
    """
    Return a single randomly selected card row, or ``None`` if the table is empty.

    Columns: ``id``.  The caller redirects to the full card URL.
    """
    with get_db() as conn:
        return conn.execute("SELECT id FROM cards ORDER BY RANDOM() LIMIT 1").fetchone()


def get_cards_by_tag(tag: str) -> list[sqlite3.Row]:
    """
    Return all cards that include *tag* in their comma-separated tags field.

    The query pads the tags column with commas on both sides so that a partial
    tag name (e.g. ``"risk"``) cannot accidentally match a longer tag
    (e.g. ``"systematic-risk"``).  LIKE special characters in *tag* are escaped
    so that ``%`` and ``_`` are treated as literals.

    Columns: ``id``, ``name``, ``topic``, ``tags``.
    """
    safe_tag = tag.strip().replace("\\", "\\\\").replace("%", "\\%").replace("_", "\\_")
    with get_db() as conn:
        return conn.execute(
            "SELECT id, name, topic, tags FROM cards"
            " WHERE ',' || tags || ',' LIKE ? ESCAPE '\\' ORDER BY topic, name",
            (f"%,{safe_tag},%",),
        ).fetchall()


# ---------------------------------------------------------------------------
# Edge queries
# ---------------------------------------------------------------------------


def get_outgoing(card_id: str) -> list[sqlite3.Row]:
    """
    Return all edges where *card_id* is the source (i.e. "this card links to…").

    Joins to ``cards`` to include the target card's name and topic, which the
    template uses to colour the link dot correctly.

    Columns: ``id``, ``target_id``, ``label``, ``description``, ``target_name``,
    ``target_topic``.
    """
    with get_db() as conn:
        return conn.execute(
            """SELECT e.id, e.target_id, e.label, e.description,
                      c.name AS target_name, c.topic AS target_topic
               FROM edges e JOIN cards c ON c.id = e.target_id
               WHERE e.source_id = ?""",
            (card_id,),
        ).fetchall()


def get_incoming(card_id: str) -> list[sqlite3.Row]:
    """
    Return all edges where *card_id* is the target (i.e. "linked from…").

    Joins to ``cards`` to include the source card's name and topic.

    Columns: ``id``, ``source_id``, ``label``, ``description``, ``source_name``,
    ``source_topic``.
    """
    with get_db() as conn:
        return conn.execute(
            """SELECT e.id, e.source_id, e.label, e.description,
                      c.name AS source_name, c.topic AS source_topic
               FROM edges e JOIN cards c ON c.id = e.source_id
               WHERE e.target_id = ?""",
            (card_id,),
        ).fetchall()


def delete_edge(edge_id: int, source_id: str) -> None:
    """
    Delete a single edge by its integer primary key, restricted to a given source card.

    The ``source_id`` guard prevents one card's remove-link form from deleting
    edges that belong to a different card (IDOR).  Called by the ``remove_link``
    route; caller is responsible for persisting the change via
    ``save_edges_to_file()``.
    """
    with get_db() as conn:
        conn.execute(
            "DELETE FROM edges WHERE id = ? AND source_id = ?",
            (edge_id, source_id),
        )


def load_edges_from_file() -> bool:
    """
    Replace the entire edges table with the contents of ``edges.json``.

    ``edges.json`` is the committed source of truth for relationships.  This
    function is called on every startup so that any manual edits to the file
    (the primary way of adding new edges) are reflected immediately.

    Skips the reload if the file's mtime matches the value stored in the
    ``edge_file_mtime`` entry of the ``meta`` table, avoiding a full
    DELETE + INSERT on every startup when the file has not changed.

    Returns
    -------
    bool
        ``True`` if the table was reloaded, ``False`` if skipped.
    """
    if not EDGES_PATH.exists():
        return False

    current_mtime = EDGES_PATH.stat().st_mtime

    with get_db() as conn:
        conn.execute(
            "CREATE TABLE IF NOT EXISTS meta (key TEXT PRIMARY KEY, value TEXT)"
        )
        row = conn.execute(
            "SELECT value FROM meta WHERE key = 'edge_file_mtime'"
        ).fetchone()
        stored_mtime = float(row["value"]) if row else None

        if stored_mtime is not None and abs(current_mtime - stored_mtime) < 0.001:
            return False

        data = json.loads(EDGES_PATH.read_text(encoding="utf-8"))
        conn.execute("DELETE FROM edges")
        known = {r[0] for r in conn.execute("SELECT id FROM cards")}
        valid = [e for e in data if e["source"] in known and e["target"] in known]
        if len(valid) != len(data):
            logging.getLogger(__name__).warning(
                "Skipped %d edge(s) referencing unknown cards", len(data) - len(valid)
            )
        conn.executemany(
            "INSERT OR IGNORE INTO edges (source_id, target_id, label, description)"
            " VALUES (?, ?, ?, ?)",
            [
                (e["source"], e["target"], e.get("label", ""), e.get("description", ""))
                for e in valid
            ],
        )
        conn.execute(
            "INSERT INTO meta (key, value) VALUES ('edge_file_mtime', ?)"
            " ON CONFLICT(key) DO UPDATE SET value = excluded.value",
            (str(current_mtime),),
        )
    return True


def save_edges_to_file() -> None:
    """
    Write the current edges table back to ``edges.json``.

    Called after any in-app edge mutation (currently only ``remove_link``) so
    that the committed file stays in sync with the database.  Rows are written
    in ``source_id``, ``target_id`` order to produce a stable diff.
    """
    with get_db() as conn:
        rows = conn.execute(
            "SELECT source_id, target_id, label, description"
            " FROM edges ORDER BY source_id, target_id"
        ).fetchall()
    data = [
        {
            "source": r["source_id"],
            "target": r["target_id"],
            "label": r["label"],
            "description": r["description"],
        }
        for r in rows
    ]
    tmp = EDGES_PATH.with_suffix(".tmp")
    tmp.write_text(
        json.dumps(data, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    os.replace(tmp, EDGES_PATH)


def get_all_edges() -> list[sqlite3.Row]:
    """
    Return every edge row.

    Columns: ``source_id``, ``target_id``, ``label``, ``description``.
    Used by the graph view to build the vis.js edge dataset.
    """
    with get_db() as conn:
        return conn.execute(
            "SELECT source_id, target_id, label, description FROM edges"
        ).fetchall()


def get_site_stats() -> dict[str, int]:
    """
    Return aggregate counts for display in the site header.

    Returns
    -------
    dict
        ``{"card_count": int, "topic_count": int, "edge_count": int}``
    """
    with get_db() as conn:
        card_count = conn.execute("SELECT COUNT(*) FROM cards").fetchone()[0]
        topic_count = conn.execute(
            "SELECT COUNT(DISTINCT topic) FROM cards"
        ).fetchone()[0]
        edge_count = conn.execute("SELECT COUNT(*) FROM edges").fetchone()[0]
    return {
        "card_count": card_count,
        "topic_count": topic_count,
        "edge_count": edge_count,
    }
