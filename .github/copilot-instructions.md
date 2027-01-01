# Copilot instructions

## Build, test, and lint

Python dependencies are managed with `uv` (Python 3.14).

```bash
uv sync
uv run pytest
uv run pytest tests/test_routes.py
uv run pytest tests/test_routes.py::test_name
uv run ruff check .
FLASK_DEBUG=1 uv run python run.py
```

Use the relevant test file or pytest node ID for a focused run. Local startup
requires `FLASK_DEBUG=1` unless `SECRET_KEY` is set; in PowerShell, use
`$env:FLASK_DEBUG=1; uv run python run.py`. Startup scans the card library;
allow it to finish and treat malformed-card errors as failures.

In CI, `code-quality.yml` runs Ruff and ty. `deploy-ec2.yml` runs pytest, Ruff
and ty (`test`) and the full static build with its link check (`static-build`) on pull
requests as well as pushes; `publish-static`, which copies the site to EC2, runs
only on pushes to `main`. The static build needs Linux (some tag names are not
valid Windows file names): `uv run python scripts/build_static.py --prefix
/flashcards --out dist`.

## Architecture and sources of truth

This is a Flask/Jinja application with no frontend build step. `flash_cards/__init__.py`
is the application factory, `flash_cards/routes.py` owns routes, `flash_cards/config.py` reads the site settings (names,
topics, section headings) from `site.toml`,
`flash_cards/loader.py` parses and loads cards, `flash_cards/db.py` contains SQLite access, and
`flash_cards/static_site.py` renders every page to static files for production.
Templates and CSS are under `flash_cards/templates/` and `flash_cards/static/`; KaTeX and
vis-network are loaded from CDNs.

- `cards/**/*.md` is the source of card content; `edges.json`,
  `resources.json`, `notation.json`, and `key-terms.json` are other committed
  content sources.
- `graph.db` is a gitignored, disposable SQLite cache rebuilt from those files
  at startup. Do not treat it as the content source or commit it.
- Card IDs come from the relative path under `cards/`, including the topic
  directory (for example, `derivatives/black-scholes-equation`). Moving a card
  changes its ID and can break edges/resources that refer to it.
- Production is a static build served by Caddy under `/flashcards/`; no Python
  runs on the server. Build template links with Flask's `url_for`, not
  root-relative paths. A query string cannot select a file, so link to path
  routes (`/topic/<slug>`, `/quiz/<slug>`, `/tag/<path:tag>`), and add any new
  page's URLs to `page_urls()` in `flash_cards/static_site.py`. With `STATIC_BUILD`
  set, pages carry small browser scripts in place of the server's redirects
  (`/random`, `/barbie`, old `?tag=`/`?topic=` URLs, `/card/<slug>` on the 404
  page) and the `/recent` date filter. `tests/test_static_build.py` covers it.
- The app has no page cache, caching headers or rate limiting; Caddy handles
  those for the static site. The shared page script is `flash_cards/static/base.js`,
  which gets server URLs from the inline `FC_URLS` object in `base.html`
  through `fcUrl(key, fallbackPath)`; do not write Jinja into it. Header
  buttons use `data-action` attributes, not inline `onclick`. `tests/test_rendering.py` covers rendering.
- Templates are dedented at compile time. Do not put `<pre>` or `<textarea>`
  directly in a template, and do not enable Jinja's `trim_blocks`.

## Content and implementation conventions

- A card lives at `cards/<topic>/<slug>.md`. The loader requires a `# Title`,
  `Topic`, and `Tags`. `Author` (defaults to "Unknown") and `Created` (falls
  back to the file's modification time) are optional to the loader, but include
  both on new cards. Follow them with `Definition`, `Key Formula`, `Example`,
  and `Remember` sections. The loader extracts metadata by exact-format
  patterns; a missing required field or a topic not in
  `site.toml` prevents startup.
- Keep cards concise, use British English, and connect the `Remember` section
  to quantitative finance. Use `$...$` and `$$...$$` for KaTeX.
- In Markdown table cells, avoid raw `|` in LaTeX and avoid multiline LaTeX
  environments; use `\lvert`/`\rvert` or move display maths outside the table.
  Escape currency dollar signs as `\$`.
- Add concept relationships to `edges.json` with valid card IDs, a short label,
  and a plain-English description. Add per-card learning links to
  `resources.json`; `uv run python scripts/validate_urls.py --force` validates
  them. The `[topics]` table in `site.toml` is the single source for each topic's
  UI/graph colour.
- Tests use temporary copies of the database and edge file; preserve that
  isolation when adding fixtures or tests.
