# CLAUDE.md

> This file contains Claude Code–specific instructions. An equivalent file for Gemini exists as `GEMINI.md`. Both cover the same project but are tailored to their respective AI assistants.

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## The engine is a separate repository

This repo holds **content and settings only**. The Flask app, templates, styling, static build, card checks and link checker come from [`flash-cards`](https://github.com/koysor/flash-cards), installed as a dependency pinned to a tag. Never copy engine code back here.

- **To change behaviour or appearance**, work in the engine repo (a sibling clone, `../flash-cards`) and follow its `CLAUDE.md`. Try it against these cards with `uv run --with-editable ../flash-cards flash-cards serve`.
- **To take a new engine version**, change the `tag` under `[tool.uv.sources]` in `pyproject.toml` and the matching `@tag` in `.github/workflows/deploy-ec2.yml`, run `uv lock`, and open a pull request; CI builds the whole site with it.
- **Settings** specific to this site (names, URL prefix, browser storage prefix, section headings, topics and colours, unchecked link domains) are in `site.toml`. Keep `storage_prefix` empty: readers' progress is saved under unprefixed keys.

## Environment

Uses [uv](https://docs.astral.sh/uv/) for dependency management. Python 3.14.

```bash
uv sync                              # create/update the virtual environment
uv run flash-cards serve             # dev server at http://127.0.0.1:5000
uv run flash-cards check             # every card and edge
uv run flash-cards check . cards/risk  # one topic or card
```

To restart the server, stop the old one **by port**, not with `pkill -f` — a pattern matching the launch line also matches the shell running the command, killing the caller before the server starts:

```bash
lsof -ti tcp:5000 | xargs -r kill 2>/dev/null
rm -f graph.db app.log
uv run flash-cards serve > app.log 2>&1 &
```

Startup after `rm -f graph.db` reparses every card, which takes a few seconds for ~1,700 cards. Poll for a response instead of waiting a fixed time, and treat a non-200 as a real failure, since the loader rejects malformed cards and unknown topics at this point:

```bash
for i in $(seq 1 30); do
  code=$(curl -s -o /dev/null -w "%{http_code}" "http://127.0.0.1:5000/card/<card-id>")
  [ "$code" = "200" ] && break
  sleep 2
done
if [ "$code" != "200" ]; then echo "FAILED ($code)"; tail -30 app.log; fi
```

## Testing

`uv run pytest` checks this site's content and settings: every card and edge must pass `flash-cards check`, so an error blocks the deploy (tag count and section length only warn). The engine has its own tests. CI's `site / build` job renders every page and fails on a broken internal link.

After changing cards, also start the server and check:
1. The card appears on the index page under the correct topic
2. The card detail page renders correctly, including maths
3. `/graph` shows the card as a node

## Content files

- `cards/**/*.md` — card content
- `edges.json` — relationships between cards: a JSON array of `source`, `target` (card IDs), `label` (short relationship type like "foundation of") and `description` (plain-English explanation)
- `resources.json` — learning resources keyed by card ID, each with `websites` and/or `videos` arrays of `{title, url}`
- `notation.json` / `key-terms.json` — LaTeX symbol and plain variable meanings for the card sidebar
- `graph.db` — derived cache; gitignored; delete it and restart to rebuild

**Card ID scheme:** strip the `cards/` prefix and `.md` suffix, keep the `/` separator: `cards/derivatives/black-scholes-equation.md` → `derivatives/black-scholes-equation`.

Topic names and colours are the `[topics]` table of `site.toml`; add a new topic there first.

## Deployment

Production is a static build, not a running app. On a push to `main`, CI renders the site, copies it to a shared AWS EC2 instance as `~/flashcards-site/releases/<sha>`, and repoints the `current` symlink. Caddy (quant-finance repo) serves it at `/flashcards/`. See `.github/workflows/DEPLOY-EC2.md` for the workflow, the Caddy configuration and rollback. To build locally (Linux or WSL): `uv run flash-cards build`.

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

[AUTHORING.md](AUTHORING.md) says who the cards are for, what each section must do and which sources to use. The card skills (`generate-card`, `validate-card` and others) come from the `koysor-skills` plugin in the `repo-tools` repo, not from this one.

**Content rules:**
- British English throughout (e.g. "normalised", "behaviour", "recognise")
- `$$...$$` for display maths, `$...$` for inline — passed through to KaTeX by the browser
- The **Remember** section must connect the maths to a quantitative finance application
- One concept per card, no padding
- Do **not** add a `**Level:**` field — it is not a recognised metadata field
- **LaTeX inside Markdown tables:** bare `|` inside `$...$` in a table cell is misread as a column separator. Always use `\lvert` and `\rvert` for absolute value (e.g. `$\lvert x\rvert$`), and `\middle\vert` for conditional-expectation bars. Never place any `\begin{...}` environment (cases, aligned, align, matrix, …) inside an inline `$...$` in a table cell — the `\\` line-break is processed as an escaped backslash by Markdown; move such formulas to a `$$...$$` display block outside the table instead.
- **Currency symbols in prose:** bare `$` in prose text (e.g. `$6 bn`, `$4.58`) can be misread by KaTeX as the start of inline maths, especially when other `$...$` LaTeX appears later in the same card. Always escape currency dollar signs with `\$` (e.g. `\$6 bn`).

## URL Validation Hook

`flash-cards check-urls` checks the URLs in `resources.json`. YouTube videos and playlists are looked up through YouTube's oEmbed endpoint, since the page of a removed video still returns 200. Hosts listed under `unchecked_domains` in `site.toml` block automated requests and are not checked.

The git pre-commit hook (not committed — run `uv run flash-cards install-hooks` after cloning) checks the cards whose entries changed in the staged `resources.json` and stops the commit if a link is broken. It also updates the README statistics.

Run manually: `uv run flash-cards check-urls --force` checks every URL, which takes many minutes; `--card <card-id>` checks one card's in seconds.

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
