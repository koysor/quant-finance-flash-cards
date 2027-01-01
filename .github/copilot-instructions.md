# Copilot instructions

## Build, test, and lint

Python dependencies are managed with `uv` (Python 3.14).

```bash
uv sync
uv run pytest
uv run ruff check .
uv run flash-cards check
uv run flash-cards serve
```

Startup scans the card library; allow it to finish and treat malformed-card
errors as failures.

In CI, `code-quality.yml` runs Ruff and ty. `deploy-ec2.yml` runs pytest, Ruff
and ty (`test`), then calls the engine's `deploy-site.yml` (`site`): the full
static build with its link check runs on pull requests as well as pushes; the
copy to EC2 does not run on pull requests. The static build needs Linux:
`uv run flash-cards build`.

## Architecture and sources of truth

This repo holds content and settings only. The Flask app, templates, static
build and checks come from the [flash-cards engine](https://github.com/koysor/flash-cards), a dependency
pinned to a tag in `pyproject.toml`. Change behaviour there; do not add
application code here.

- `cards/**/*.md` is the source of card content; `edges.json`,
  `resources.json`, `notation.json`, and `key-terms.json` are other committed
  content sources. `site.toml` holds this site's names, topics and sections.
- `graph.db` is a gitignored, disposable SQLite cache rebuilt from those files
  at startup. Do not treat it as the content source or commit it.
- Card IDs come from the relative path under `cards/`, including the topic
  directory. Moving a card changes its ID and can break edges and resources.
- Production is a static build served by Caddy under `/flashcards/`.

## Content and implementation conventions

- A card lives at `cards/<topic>/<slug>.md`. The loader requires a `# Title`,
  `Topic`, and `Tags`. `Author` (defaults to "Unknown") and `Created` (falls
  back to the file's modification time) are optional to the loader, but include
  both on new cards. Follow them with `Definition`, `Key Formula`, `Example`,
  and `Remember` sections. The loader extracts metadata by exact-format
  patterns; a missing required field or a topic not in
  `site.toml` prevents startup. `uv run flash-cards check` (run by the tests)
  also requires `Author` and the `---` line after the metadata.
- `AUTHORING.md` sets the audience, what each section must do and the preferred
  sources.
- Keep cards concise, use British English, and connect the `Remember` section
  to quantitative finance. Use `$...$` and `$$...$$` for KaTeX.
- In Markdown table cells, avoid raw `|` in LaTeX and avoid multiline LaTeX
  environments; use `\lvert`/`\rvert` or move display maths outside the table.
  Escape currency dollar signs as `\$`.
- Add concept relationships to `edges.json` with valid card IDs, a short label,
  and a plain-English description. Add per-card learning links to
  `resources.json`; `uv run flash-cards check-urls --force` validates
  them. The `[topics]` table in `site.toml` is the single source for each topic's
  UI/graph colour.
