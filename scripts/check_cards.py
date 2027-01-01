"""
Check flash cards against the authoring rules that need no judgement.

Errors fail the test suite (``tests/test_cards.py``), so they block a deploy.
Warnings are style limits that many existing cards exceed; they are only
reported. Whether a card is correct, and whether its Remember section makes a
real finance connection, is left to the review skills.

Usage::

    uv run python scripts/check_cards.py                      # every card
    uv run python scripts/check_cards.py cards/risk           # one topic
    uv run python scripts/check_cards.py cards/risk/x.md      # one card
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from flash_cards.config import Site, load_site  # noqa: E402

MAX_SECTION_WORDS = 150
MIN_TAGS, MAX_TAGS = 3, 6

_AMERICAN_RE = re.compile(
    # The lookbehind skips compounds such as the library name scikit-optimize.
    r"(?<![-\w])(?:normaliz(?:e|ed|es|ing|ation)|colors?|colored|behaviors?|"
    r"behavioral|recogniz\w*|modeling|modeled|centers?|centered|analyz\w*|"
    r"optimiz\w*|initializ\w*|visualiz\w*)\b",
    re.IGNORECASE,
)
# Code, maths and link targets are not prose.
_NOT_PROSE_RE = re.compile(
    r"```.*?```|`[^`\n]*`|\$\$.*?\$\$|(?<!\\)\$[^$\n]+?(?<!\\)\$|\]\([^)\n]*\)",
    re.DOTALL,
)
_INLINE_MATH_RE = re.compile(r"(?<!\\)\$([^$\n]+?)(?<!\\)\$")


def _field(text: str, name: str) -> str | None:
    match = re.search(rf"^\*\*{name}:\*\*[ \t]*(\S.*?)\s*$", text, re.MULTILINE)
    return match[1] if match else None


def _missing_sections(text: str, site: Site) -> list[str]:
    """Required ``##`` headings that are absent or out of order.

    Extra headings are allowed, and a longer heading that starts with the formula
    section's name, such as "Key Formulae (...)", counts as that section.
    """
    headings = iter(re.findall(r"^## (.+?)\s*$", text, re.MULTILINE))
    missing = []
    for section in site.required_sections:
        remaining = list(headings)
        for index, heading in enumerate(remaining):
            if heading == section or (
                section == site.formula_section and heading.startswith(section)
            ):
                headings = iter(remaining[index + 1 :])
                break
        else:
            missing.append(section)
            headings = iter(remaining)
    return missing


def check_card(text: str, site: Site) -> tuple[list[str], list[str]]:
    """Return ``(errors, warnings)`` for the Markdown source of one card."""
    errors: list[str] = []
    warnings: list[str] = []

    if not re.search(r"^# \S", text, re.MULTILINE):
        errors.append("no '# Title' line")
    for name in ("Topic", "Tags", "Author"):
        if _field(text, name) is None:
            errors.append(f"no **{name}:** field")
    if _field(text, "Level") is not None:
        errors.append("**Level:** is not a recognised field")
    if not re.search(r"^---\s*$", text, re.MULTILINE):
        errors.append("no '---' line after the metadata")
    for section in _missing_sections(text, site):
        errors.append(f"section '## {section}' is missing or out of order")

    topic = _field(text, "Topic")
    if topic is not None and topic not in site.topics:
        errors.append(f"unknown topic '{topic}'")

    tags = _field(text, "Tags")
    if tags is not None:
        values = [tag.strip() for tag in tags.split(",")]
        if not all(values):
            errors.append("empty tag")
        if not MIN_TAGS <= len(values) <= MAX_TAGS:
            warnings.append(f"{len(values)} tags (aim for {MIN_TAGS} to {MAX_TAGS})")

    prose = _NOT_PROSE_RE.sub(" ", text)
    for line in prose.splitlines():
        # A line may name the American form on purpose ("Color in American English").
        if "American" not in line:
            errors.extend(
                f"American spelling '{m[0]}'" for m in _AMERICAN_RE.finditer(line)
            )
    if re.search(r"\\\(|(?<!\\)\\\[", prose):
        errors.append(r"use $...$ and $$...$$, not \(...\) or \[...\]")

    for line in text.splitlines():
        if not line.startswith("|"):
            continue
        for formula in _INLINE_MATH_RE.findall(line):
            if re.search(r"(?<!\\)\|", formula):
                errors.append(f"bare '|' in table maths: ${formula}$")
            if r"\begin{" in formula:
                errors.append(rf"\begin{{...}} in table maths: ${formula}$")

    parts = re.split(r"^## (.+?)\s*$", text, flags=re.MULTILINE)
    for heading, body in zip(parts[1::2], parts[2::2]):
        words = len(body.split())
        if words > MAX_SECTION_WORDS:
            warnings.append(f"'{heading}' has {words} words")

    return errors, warnings


def main(arguments: list[str]) -> int:
    site = load_site(ROOT)
    targets = [Path(a) for a in arguments] or [site.cards_dir]
    paths: list[Path] = []
    for target in targets:
        found = sorted(target.rglob("*.md")) if target.is_dir() else [target]
        if not found or not all(path.is_file() for path in found):
            print(f"No cards at {target}")
            return 2
        paths.extend(found)

    failed = warned = 0
    for path in paths:
        errors, warnings = check_card(path.read_text(encoding="utf-8"), site)
        failed += bool(errors)
        warned += bool(warnings)
        # Warnings across the whole collection would bury the errors.
        shown = warnings if arguments else []
        if errors or shown:
            print(path.as_posix())
            for error in errors:
                print(f"  error: {error}")
            for warning in shown:
                print(f"  warning: {warning}")

    print(f"Checked {len(paths)} cards: {failed} with errors, {warned} with warnings")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
