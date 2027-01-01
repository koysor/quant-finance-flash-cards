# CLAUDE.md

> This file contains Claude Code–specific instructions. An equivalent file for Gemini exists as `GEMINI.md`. Both cover the same project but are tailored to their respective AI assistants.

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Environment

Uses [uv](https://docs.astral.sh/uv/) for dependency management. Python 3.14.

```bash
uv sync                             # create/update the virtual environment
uv add <pkg>                        # add a runtime dependency
uv add --dev <pkg>                  # add a dev dependency
FLASK_DEBUG=1 uv run python run.py  # start the dev server at http://127.0.0.1:5000
```

**`FLASK_DEBUG=1` is required locally.** `create_app()` raises `RuntimeError` unless `SECRET_KEY` is set in the environment or debug mode is on. Backgrounded without it, the process dies immediately and the traceback goes to wherever stdout was redirected — a stale `app.log` or an already-running instance then makes the restart look successful.

To restart cleanly, stop the old server **by port**, not with `pkill -f "run.py"` — that pattern also matches the shell running the command whenever the launch string appears in the same command line, killing the caller before the server ever starts:

```bash
lsof -ti tcp:5000 | xargs -r kill 2>/dev/null
rm -f graph.db app.log
FLASK_DEBUG=1 uv run python run.py > app.log 2>&1 &
```

Startup after `rm -f graph.db` reparses every card to rebuild it, which takes about 3 seconds for the current ~1,700 cards on a desktop (longer on slower machines). With an existing `graph.db`, unchanged cards are skipped and startup takes well under a second. Either way, poll for a response instead of waiting a fixed couple of seconds — and treat a non-200 as a real failure, since the loader rejects malformed cards and unknown topics at this point:

```bash
for i in $(seq 1 30); do
  code=$(curl -s -o /dev/null -w "%{http_code}" "http://127.0.0.1:5000/card/<card-id>")
  [ "$code" = "200" ] && break
  sleep 2
done
if [ "$code" != "200" ]; then echo "FAILED ($code)"; tail -30 app.log; fi
```

## Testing

Run `uv run pytest`. Tests copy the database and `edges.json` into a temp directory, so they never modify the real ones. Rendering behaviour (URL prefix, static asset hashes, `base.js`, no cookies, read-only connections, dedented templates) is covered by `tests/test_rendering.py`. The static build (URL→file mapping, link check, browser stand-ins, path routes) is covered by `tests/test_static_build.py`, which builds a subset of pages; CI's `static-build` job runs the full build. A malformed card or unknown topic raises `ValueError` at startup.

`uv run python scripts/check_cards.py [path]` checks the mechanical authoring rules (structure, metadata, topic, spelling, maths syntax). `tests/test_cards.py` runs its error checks over every card, so an error blocks the deploy; tag count and section length only warn.

Also verify changes by starting the server and checking:
1. The card appears on the index page under the correct topic
2. The card detail page renders correctly, including maths
3. `/graph` shows the card as a node

## Architecture

Flask web application that reads Markdown flash cards from `cards/` and stores them in a SQLite graph database (`graph.db`, gitignored). Cards are nodes; user-defined relationships are directed edges.

**Sources of truth:**
- `cards/**/*.md` — card content (committed)
- `edges.json` — relationships between cards: label + plain-English description (committed)
- `resources.json` — per-card learning resources (websites, videos), keyed by card ID (committed)
- `notation.json` / `key-terms.json` — LaTeX symbol and plain variable meanings for the card sidebar (committed)
- `graph.db` — derived cache of cards+edges; gitignored; fully regenerable by deleting and restarting

**Engine and site:** `flash_cards/` is the engine and knows nothing about quantitative finance. Everything specific to this site is in the repo root: `site.toml` (names, URL prefix, browser storage prefix, section headings, topics and colours), `cards/` and the JSON files. The engine is going to become a package that other sites share, so never write a site name, topic or section heading into `flash_cards/`; add a `site.toml` setting (read in `flash_cards/config.py`) instead. `tests/test_second_site.py` builds an unrelated site to check this.

**Startup sequence** (`flash_cards/__init__.py` → `create_app(site_folder)`):
1. `init_db()` — idempotent DDL (creates `cards` and `edges` tables if absent; `load_edges_from_file()` adds a `meta` table)
2. Load `notation.json` → `app.config["NOTATION"]` (LaTeX symbol definitions)
3. Load `key-terms.json` → `app.config["KEY_TERMS"]` (plain variable definitions, e.g. `dW`, `S`)
4. `load_all_cards(site, app, notation_dict, key_terms_dict)` — scans `cards/**/*.md`, skips unchanged files (mtime check), upserts changed ones, removes stale cards whose files no longer exist
5. `load_edges_from_file()` — if `edges.json` changed since the last load (mtime in `meta`), clears the `edges` table and repopulates it; entries naming unknown cards are skipped with a warning
6. Load `resources.json` → `app.config["RESOURCES"]` (per-card website/video links)
7. Blueprint registered, context processor attached (topic colours, stats; CSRF token only when `ALLOW_EDGE_EDIT=1`)
8. Static URL versioning attached (`?v=` content hash)

**Edge mutations** (only when `ALLOW_EDGE_EDIT=1`): removing a link via the card detail sidebar writes to `graph.db` first, then calls `save_edges_to_file()` to keep `edges.json` in sync. Commit `edges.json` after changes. Adding edges is done by editing `edges.json` directly and restarting.

**`edges.json` format:** a JSON array of objects with `source`, `target` (card IDs), `label` (short relationship type like "foundation of"), and `description` (plain-English explanation of the relationship).

**`resources.json` format:** a JSON object keyed by card ID, each value containing `websites` and/or `videos` arrays of `{title, url}` objects. Loaded into `app.config["RESOURCES"]` at startup and displayed on card detail pages.

**Card ID scheme:** strip `cards/` prefix and `.md` suffix, keep the `/` separator.
`cards/derivatives/black-scholes-equation.md` → `derivatives/black-scholes-equation`
Flask routes use `<path:card_id>` to allow the `/` in URLs.

**Topic colour identity** is the single source of truth in the `[topics]` table of `site.toml`. Adding a new topic requires adding an entry there; the colour cascades to card tiles, card content headings, graph nodes, and badges — all via the CSS custom property `--tc` set inline.

**Context processor** (`flash_cards/__init__.py`) injects into every template:
- `topic_colour(topic)` — returns the hex colour from `site.toml`
- `site` — the `Site` settings (`site.name`, `site.short_name`, section headings)
- `edge_edit_enabled` — true when `ALLOW_EDGE_EDIT=1`; shows the remove-link button
- `site_stats` — `card_count`, `topic_count`, `edge_count`
- `csrf_token` — session-based token for POST form protection; created only when `ALLOW_EDGE_EDIT=1`, so normal pages set no cookie

**Caching:** the app has no page cache, HTTP caching headers or rate limiting. Production is static, and Caddy handles compression, `Cache-Control` and ETags. `url_for('static', ...)` adds a content-hash `?v=`, because Caddy caches `/static/*` for a year. The shared page script is `flash_cards/static/base.js`; `base.html` passes it server URLs in an inline `FC_URLS` object, so add any new URL it needs there rather than writing Jinja into the JS file, and read it in `base.js` through `fcUrl(key, fallbackPath)` (Caddy ignores `?v=`, so a stale cached page can run a newer `base.js`). Header buttons use `data-action` attributes handled in `base.js`, not inline `onclick`, so an early click cannot throw. Outside edit mode, request database connections are read-only.

**Templates are dedented:** a Jinja extension in `flash_cards/__init__.py` strips each template line's leading indentation at compile time (a third of the large pages was indentation). Never put whitespace-sensitive markup (`<pre>`, `<textarea>`) directly in a template, and do not turn on `trim_blocks`: with dedent it can join tokens across a line break. Card HTML inserted through variables is not affected.

**Frontend:** no build step. KaTeX (maths) and vis.js (graph) loaded from CDN. Theme (dark/light) and wide mode in `localStorage`, applied via `data-theme` / `data-wide` on `<html>` before paint. Visited cards tracked client-side in `localStorage`.

**Static build:** `uv run python scripts/build_static.py --prefix /flashcards --out dist` renders every page to files (`flash_cards/static_site.py`) and fails if a page links to a file it did not write. It needs Linux (tags such as `P(A|B)` are not valid Windows file names), so run it in WSL or leave it to CI. Query strings cannot select a file, so templates link to path routes (`/topic/<slug>`, `/quiz/<slug>`), and with `STATIC_BUILD` set in the app config the pages carry small scripts that stand in for the server: old `?tag=`/`?topic=` links, `/recent?start=&end=`, `/random`, `/barbie` and the `/card/<slug>` lookup on the 404 page. Every new page must be reachable from `page_urls()` in `flash_cards/static_site.py`, and must not depend on a query string.

**Deployment:** production is the static build, not a running app. On a push to `main`, CI renders the site, copies it to a shared AWS EC2 instance as `~/flashcards-site/releases/<sha>`, and repoints the `current` symlink. Caddy (quant-finance repo) serves it at `/flashcards/` with `file_server`. Build templates' URLs with `url_for` (never root-relative strings) so the prefix works. See `.github/workflows/DEPLOY-EC2.md` for the workflow, the Caddy configuration and rollback.

## Routes

| Method | URL | Handler |
|---|---|---|
| GET | `/` | Card grid, tag filter strip, `?tag=` / `?topic=` filtering |
| GET | `/tag/<path:tag>` | Dedicated tag page showing all cards with that tag (`path:` because tags such as `30/360` contain a slash) |
| GET | `/topic/<slug>` | Card grid for one topic (same page as `/?topic=`) |
| GET | `/card/<path:card_id>` | Card content + prerequisites + see-also + sidebar |
| POST | `/card/<path:card_id>/remove-link` | Delete edge (CSRF-protected), redirect back; 404 unless `ALLOW_EDGE_EDIT=1` |
| GET | `/path/<path:card_id>` | Study path: nearest prerequisites in learning order |
| GET | `/graph` | vis.js network — path finding, topic filtering, edge weights |
| GET | `/formulas` | All Key Formula sections aggregated by topic |
| GET | `/quiz` | Quiz topic list; `?topic=` shows one topic's quiz |
| GET | `/quiz/<slug>` | One topic's quiz (same page as `/quiz?topic=`) |
| GET | `/recent` | Reverse-chronological card list, grouped by date (unlisted); `?start=` / `?end=`, JSON with `?format=json` (static site: `recent.json`) |
| GET | `/search-data.json` | Card index for the search overlay |
| GET | `/barbie` | Sets a cookie (undocumented easter egg); a JS page in the static build |
| GET | `/random` | Redirect to a random card (JS version prefers unvisited); a JS page in the static build |

## Card Authoring

Each card is a single `.md` file in `cards/<topic>/`. The loader uses regex (not a Markdown parser) to extract metadata, so the exact format is required:

```markdown
# Concept Name

**Topic:** <must match a topic in site.toml exactly>
**Tags:** tag1, tag2, tag3
**Created:** YYYY-MM-DD   (optional; drives /recent, falls back to file mtime)
**Author:** <model name or "Unknown">

---

## Definition

## Key Formula

## Example

## Remember
```

**Content rules:**
- British English throughout (e.g. "normalised", "behaviour", "recognise")
- `$$...$$` for display maths, `$...$` for inline — passed through to KaTeX by the browser
- The **Remember** section must connect the maths to a quantitative finance application
- One concept per card, no padding
- Do **not** add a `**Level:**` field — it is not a recognised metadata field
- **LaTeX inside Markdown tables:** bare `|` inside `$...$` in a table cell is misread as a column separator. Always use `\lvert` and `\rvert` for absolute value (e.g. `$\lvert x\rvert$`), and `\middle\vert` for conditional-expectation bars. Never place any `\begin{...}` environment (cases, aligned, align, matrix, …) inside an inline `$...$` in a table cell — the `\\` line-break is processed as an escaped backslash by Markdown; move such formulas to a `$$...$$` display block outside the table instead.
- **Currency symbols in prose:** bare `$` in prose text (e.g. `$6 bn`, `$4.58`) can be misread by KaTeX as the start of inline maths, especially when other `$...$` LaTeX appears later in the same card. Always escape currency dollar signs with `\$` (e.g. `\$6 bn`).

## URL Validation Hook

`scripts/validate_urls.py` checks URLs in `resources.json` using async HEAD requests (GET fallback on 405). YouTube videos and playlists are looked up through YouTube's oEmbed endpoint, since the page of a removed video still returns 200. Investopedia and Springer (`link.springer.com`) links are not checked, because they block automated requests.

The git pre-commit hook in `.git/hooks/` (not committed — run `bash scripts/install_hooks.sh` after cloning) checks the cards whose entries changed in the staged `resources.json`, and stops the commit if a link is broken.

Run manually: `uv run python scripts/validate_urls.py --force` checks every URL, which takes many minutes; `--card <card-id>` checks one card's in seconds.

## Topic Directories

| Directory | Topic name | Scope |
|---|---|---|
| `cards/banking-regulation/` | `Banking Regulation` | FRTB, IRRBB, LCR, NSFR, Basel capital rules |
| `cards/calculus/` | `Calculus` | Differentiation, integration, Taylor series |
| `cards/computational-finance/` | `Computational Finance` | Python finance libraries (QuantLib, PyFolio, vectorbt), numerical methods for finance (finite difference, quasi-Monte Carlo), RL applied to derivative pricing, finance-specific ML methodology (triple barrier, purged CV) |
| `cards/derivatives/` | `Derivatives` | Options, futures, Greeks, pricing |
| `cards/financial-maths/` | `Financial Mathematics` | TVM, compounding, NPV, leverage, execution |
| `cards/fixed-income/` | `Fixed Income` | Bonds, yield curves, duration, DV01, credit spreads |
| `cards/linear-algebra/` | `Linear Algebra` | Matrices, vectors, eigenvalues |
| `cards/machine-learning/` | `Machine Learning` | ML algorithms (SVM, trees, neural networks), deep learning architectures, training techniques, RL algorithms, NLP, generative models, MLOps |
| `cards/mathematical-notation/` | `Mathematical Notation` | Sigma, pi, set, and logical notation conventions |
| `cards/portfolio-theory/` | `Portfolio Theory & Asset Pricing` | CAPM, factor models, performance ratios |
| `cards/probability/` | `Probability` | Distributions, expectation, Bayes |
| `cards/risk/` | `Risk` | VaR, CVaR, Monte Carlo, stress testing |
| `cards/short-selling/` | `Short Selling` | Short mechanics, securities lending, regulation |
| `cards/statistics/` | `Statistics` | Descriptive stats, regression, hypothesis testing |
| `cards/stochastic-processes/` | `Stochastic Processes` | Brownian motion, GBM, Itô's lemma |
| `cards/volatility/` | `Volatility` | Implied/realised vol, VIX, vol surface, smile |
