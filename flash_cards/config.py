"""
Per-site settings, read from a site folder's ``site.toml``.

A *site folder* holds everything specific to one flash card site::

    site.toml                         names, URL prefix, sections and topics
    cards/<topic>/*.md                card content
    edges.json  resources.json        relationships and learning links
    notation.json  key-terms.json     sidebar definitions
    graph.db                          derived cache, written at startup

The engine takes all of these from the ``Site`` it is given and never checks
which site it is running.
"""

import html
import re
import tomllib
from dataclasses import dataclass
from functools import cached_property
from os import PathLike
from pathlib import Path
from typing import Any

CONFIG_NAME = "site.toml"

#: Colour for a topic that is not listed in ``site.toml``.
DEFAULT_COLOUR = "#4f9ef8"

_ID_RE = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
# The prefix is written into JavaScript strings, so keep it to safe characters.
_STORAGE_PREFIX_RE = re.compile(r"[a-z0-9_:-]*")


def topic_slug(topic: str) -> str:
    """URL slug for a topic name: ``Portfolio Theory & Asset Pricing`` → ``portfolio-theory-asset-pricing``."""
    return re.sub(r"[^a-z0-9]+", "-", topic.lower()).strip("-")


def _heading_pattern(heading: str) -> str:
    """Regex for a ``##`` heading's text as it appears in rendered card HTML."""
    return r"\s+".join(re.escape(html.escape(w)) for w in heading.split())


@dataclass(frozen=True)
class Site:
    """The settings and file locations of one site."""

    root: Path
    #: Permanent short name of the site.
    id: str
    name: str
    short_name: str
    description: str
    #: Used for a card page whose summary section is empty.
    card_description: str
    #: Path the static build is served under, such as ``/flashcards``.
    url_prefix: str
    #: Prepended to the browser storage keys that record a reader's progress, so
    #: that sites sharing a domain do not share it.
    storage_prefix: str
    required_sections: tuple[str, ...]
    #: Section revealed by the quiz and quoted in page descriptions.
    summary_section: str
    #: Section collected on the formulas page.
    formula_section: str
    #: Topic name → hex colour, in the order the graph legend lists them.
    topics: dict[str, str]
    db_path: Path
    edges_path: Path

    @property
    def cards_dir(self) -> Path:
        return self.root / "cards"

    @property
    def notation_path(self) -> Path:
        return self.root / "notation.json"

    @property
    def key_terms_path(self) -> Path:
        return self.root / "key-terms.json"

    @property
    def resources_path(self) -> Path:
        return self.root / "resources.json"

    def topic_colour(self, topic: str) -> str:
        return self.topics.get(topic, DEFAULT_COLOUR)

    @cached_property
    def topic_by_slug(self) -> dict[str, str]:
        """Slug → topic name, for the ``/topic/<slug>`` and ``/quiz/<slug>`` routes."""
        return {topic_slug(t): t for t in self.topics}

    @cached_property
    def summary_re(self) -> re.Pattern[str]:
        """Matches the summary section of a card's HTML; group 1 is its body."""
        return re.compile(
            rf"<h2[^>]*>\s*{_heading_pattern(self.summary_section)}\s*</h2>(.*?)(?=<h2|$)",
            re.IGNORECASE | re.DOTALL,
        )

    @cached_property
    def formula_re(self) -> re.Pattern[str]:
        """Matches the formula section, plural heading included; groups: heading, body."""
        return re.compile(
            rf"(<h2[^>]*>\s*{_heading_pattern(self.formula_section)}(?:e|s)?\s*</h2>)(.*?)(?=<h2|$)",
            re.IGNORECASE | re.DOTALL,
        )


def load_site(root: str | PathLike[str]) -> Site:
    """Read ``site.toml`` in *root*; raise ``ValueError`` if a setting is wrong."""
    root = Path(root).resolve()
    path = root / CONFIG_NAME
    if not path.is_file():
        raise ValueError(f"No {CONFIG_NAME} in {root}")
    try:
        data = tomllib.loads(path.read_text(encoding="utf-8"))
    except tomllib.TOMLDecodeError as e:
        raise ValueError(f"Malformed TOML in {path}: {e}") from e

    def require(table: dict[str, Any], key: str) -> str:
        value = table.get(key)
        if not isinstance(value, str) or not value:
            raise ValueError(f"{path}: '{key}' must be a non-empty string")
        return value

    site_id = require(data, "id")
    if not _ID_RE.fullmatch(site_id):
        raise ValueError(
            f"{path}: 'id' must be lower-case words joined by '-': {site_id!r}"
        )

    storage_prefix = data.get("storage_prefix", f"{site_id}:")
    if not isinstance(storage_prefix, str) or not _STORAGE_PREFIX_RE.fullmatch(
        storage_prefix
    ):
        raise ValueError(
            f"{path}: 'storage_prefix' may only use a-z, 0-9, '_', ':' and '-'"
        )

    sections = data.get("sections", {})
    required = sections.get("required")
    if not isinstance(required, list) or not all(isinstance(s, str) for s in required):
        raise ValueError(f"{path}: '[sections] required' must be a list of headings")

    topics = data.get("topics")
    if not isinstance(topics, dict) or not topics:
        raise ValueError(f"{path}: '[topics]' must list at least one topic and colour")
    slugs: dict[str, str] = {}
    for topic in topics:
        require(topics, topic)
        other = slugs.setdefault(topic_slug(topic), topic)
        if other != topic:
            raise ValueError(f"{path}: topics '{other}' and '{topic}' share a URL slug")

    return Site(
        root=root,
        id=site_id,
        name=require(data, "name"),
        short_name=require(data, "short_name"),
        description=require(data, "description"),
        card_description=require(data, "card_description"),
        url_prefix=data.get("url_prefix", ""),
        storage_prefix=storage_prefix,
        required_sections=tuple(required),
        summary_section=require(sections, "summary"),
        formula_section=require(sections, "formula"),
        topics=dict(topics),
        db_path=root / "graph.db",
        edges_path=root / "edges.json",
    )
