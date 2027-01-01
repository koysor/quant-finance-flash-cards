# GEMINI.md

> This file contains Gemini-specific instructions. An equivalent file for Claude Code exists as `CLAUDE.md`. Both cover the same project but are tailored to their respective AI assistants.

This file provides context and instructions for the **Quantitative Finance Flash Cards** project.

## Project Overview

Revision flash cards for Quantitative Finance, published as a static site. This repo is the *site*: card content and relationships in Markdown and JSON files, plus settings in `site.toml`. The application that renders them is the [flash-cards engine](https://github.com/koysor/flash-cards). [AUTHORING.md](AUTHORING.md) says who the cards are for and how to write them.

### Agent Skills
The project includes specialized Gemini skills to automate workflows:
- **`quant-card-generator`**: Creates new cards, edges, and resources (equivalent to `generate-card`).
- **`quant-card-validator`**: Validates card structure, metadata, British English, and finance relevance.
- **`quant-graph-architect`**: Manages concept dependencies and link descriptions in `edges.json`.
- **`quant-katex-specialist`**: Ensures consistent LaTeX formatting using `notation.json`.
- **`quant-resource-manager`**: Manages external links in `resources.json` and updates project statistics.

### Core Technologies (in the engine)
- **Backend:** Python 3.14, Flask 3, SQLite (standard library)
- **Frontend:** Jinja2 templates, Vanilla CSS (CSS custom properties), KaTeX (maths rendering), vis-network (graph visualisation)
- **Package Management:** [uv](https://docs.astral.sh/uv/)
- **Parsing:** `markdown-it-py` for content, regex for metadata.

### Architecture
- **Content:** `cards/**/*.md` (Card body and metadata)
- **Relationships:** `edges.json` (Directed edges between cards)
- **Resources:** `resources.json` (External links per card)
- **Notation:** `notation.json` (LaTeX symbol definitions)
- **Key Terms:** `key-terms.json` (Plain-text equation variable definitions, e.g. `dW`, `S`)
- **Cache:** `graph.db` (Gitignored SQLite database, rebuilt on startup)

### The engine
This repo holds content and settings only. The app, templates, static build and checks come from the [flash-cards engine](https://github.com/koysor/flash-cards), pinned to a tag under `[tool.uv.sources]` in `pyproject.toml`. Change behaviour or appearance in that repo, never by copying code here.

## Building and Running

The project uses `uv` for dependency management.

```bash
uv sync                               # Create/update virtual environment
uv run flash-cards serve              # Server at http://127.0.0.1:5000
uv run flash-cards check              # Check every card and edge
uv run flash-cards check-urls --force # Check the links in resources.json
uv run flash-cards update-stats       # Card and edge counts in README.md
uv run flash-cards install-hooks      # Pre-commit hook; run after cloning
uv run flash-cards build              # Static site in dist/ (Linux or WSL)
```

Card changes are picked up on server restart. Delete `graph.db` first to force a full rebuild. To stop a running instance, kill it **by port** (`lsof -ti tcp:5000 | xargs -r kill`) rather than with `pkill -f`, which also matches the shell issuing the command when the same command line contains the launch string. After starting it, poll for a response rather than waiting a fixed time:

```bash
for i in $(seq 1 30); do
  code=$(curl -s -o /dev/null -w "%{http_code}" "http://127.0.0.1:5000/card/<card-id>")
  [ "$code" = "200" ] && break
  sleep 2
done
```

URL validation runs automatically on `git commit` when `resources.json` is staged, and **blocks the commit** if any link fails. Some hosts reject automated requests outright while others rate-limit intermittently — a failure on retry-friendly hosts such as Wikipedia or BIS is usually transient, but a hard 403 means the link must be replaced.

**Deployment:** production is the static build. On a push to `main`, CI renders the site and copies it to a shared AWS EC2 instance, where Caddy (quant-finance repo) serves it at `/flashcards/`. See `.github/workflows/DEPLOY-EC2.md`.

## Testing

`uv run pytest` checks this site's content and settings; the engine has its own tests. CI also renders every page and fails on a broken internal link.

## Development Conventions

### Card Authoring
Cards are stored in `cards/<topic>/<slug>.md`. They MUST follow a strict format for metadata parsing (regex-based):

```markdown
# Concept Name

**Topic:** <Topic Name>
**Tags:** tag1, tag2
**Created:** YYYY-MM-DD
**Author:** <Name/Model>

---

## Definition
...
## Key Formula
...
## Example
...
## Remember (Finance application)
...
```

- **Required fields:** the title, `**Topic:**` and `**Tags:**` are extracted by regex; a card missing any of them raises `ValueError` at startup. `uv run flash-cards check` also requires `**Author:**` and the `---` line. `**Created:**` is optional to both: it orders `/recent`, which otherwise falls back to the file's modification time, so set it on new cards.
- **British English:** Use British spelling (e.g., "normalised", "behaviour").
- **Maths:** Use `$...$` for inline and `$$...$$` for display maths (KaTeX).
- **Topic Identity:** Topics must match keys in the `[topics]` table of `site.toml`.
- **Do not** add a `**Level:**` field — it is not a recognised metadata field.

### LaTeX Pitfalls
- **Inside Markdown tables:** a bare `|` within `$...$` is misread as a column separator. Use `\lvert` and `\rvert` for absolute value (e.g. `$\lvert x\rvert$`) and `\middle\vert` for conditional-expectation bars. Never place a `\begin{...}` environment (cases, aligned, matrix, …) inside inline `$...$` in a table cell — Markdown treats the `\\` line break as an escaped backslash. Move such formulas into a `$$...$$` block outside the table.
- **Currency in prose:** escape dollar signs as `\$` (e.g. `\$6 bn`). A bare `$` can be read by KaTeX as the opening of inline maths, especially when other `$...$` appears later in the same card.

### Topics and Directories

Topics (16):

| Directory | Topic name |
|---|---|
| `cards/banking-regulation/` | `Banking Regulation` |
| `cards/calculus/` | `Calculus` |
| `cards/computational-finance/` | `Computational Finance` |
| `cards/derivatives/` | `Derivatives` |
| `cards/financial-maths/` | `Financial Mathematics` |
| `cards/fixed-income/` | `Fixed Income` |
| `cards/linear-algebra/` | `Linear Algebra` |
| `cards/machine-learning/` | `Machine Learning` |
| `cards/mathematical-notation/` | `Mathematical Notation` |
| `cards/portfolio-theory/` | `Portfolio Theory & Asset Pricing` |
| `cards/probability/` | `Probability` |
| `cards/risk/` | `Risk` |
| `cards/short-selling/` | `Short Selling` |
| `cards/statistics/` | `Statistics` |
| `cards/stochastic-processes/` | `Stochastic Processes` |
| `cards/volatility/` | `Volatility` |

Adding a topic requires a new entry under `[topics]` in `site.toml`; the colour cascades to card tiles, content headings, graph nodes and badges through the CSS custom property `--tc`.

### Loading
- **Card IDs:** Derived from file paths (e.g., `derivatives/black-scholes-equation`).
- **Edge integrity:** Both `source` and `target` must be existing card IDs, and no pair may repeat. `uv run flash-cards check` and the tests fail otherwise — never commit `edges.json` without the cards it references.
