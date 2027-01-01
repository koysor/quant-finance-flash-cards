# Architecture

This repo is one *site* for the [flash-cards engine](https://github.com/koysor/flash-cards): content and settings, with no application code.

```
cards/**/*.md  ─┐
edges.json      ├──►  flash-cards engine  ──►  Flask app (local)  ──►  Browser
*.json          │     (pinned dependency)  └──►  static files  ──►  Caddy  ──►  Browser (production)
site.toml      ─┘
```

## What lives where

| Concern | Where |
|---|---|
| Card content and relationships | `cards/`, `edges.json` |
| Learning links and sidebar definitions | `resources.json`, `notation.json`, `key-terms.json` |
| Names, URL prefix, section headings, topics and colours | `site.toml` |
| Engine version | the `tag` under `[tool.uv.sources]` in `pyproject.toml` |
| Loading, database, routes, templates, styling, static build, checks | the engine repo (its `CLAUDE.md` describes the design) |
| How to write cards | `AUTHORING.md` (audience and style), `CONTRIBUTING.md` (format) |
| Deployment | `.github/workflows/deploy-ec2.yml`, which calls the engine's `deploy-site.yml`; Caddy from the `quant-finance` repo serves the files |

A card's ID is its path under `cards/` without `.md`. Moving a card changes its ID and breaks edges and resources that refer to it.

## Deployment

Production is static: on a push to `main`, CI tests the content, then the engine's deploy workflow runs `flash-cards build` and copies the files to the shared EC2 instance. No Python runs on the server. See [`.github/workflows/DEPLOY-EC2.md`](.github/workflows/DEPLOY-EC2.md) for the workflow, Caddy configuration and rollback.
