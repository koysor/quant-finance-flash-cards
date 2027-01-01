---
name: update-docs
description: Recount cards and edges, then update README.md stats line and per-topic table
allowed-tools: Read, Edit, Bash, Glob
---

Update all documentation statistics to reflect the current state of the card library.

## Step 1 — Run the stats script

```bash
uv run flash-cards update-stats
```

It updates the stats line and the card counts in the Topics table of `README.md`.

## Step 2 — Deal with warnings

If a topic has cards but no table row, add a row with a short description of its scope.

## Step 3 — Report

Print a one-line summary:
```
Updated README.md: <N> cards · <T> topics · <E> edges
Per-topic changes: <list any rows that changed>
```
