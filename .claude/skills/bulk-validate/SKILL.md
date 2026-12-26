---
name: bulk-validate
description: Run validate-card checks across all cards or a topic directory and report a summary
allowed-tools: Read, Glob, Grep, Bash
---

Validate flash cards in bulk and produce a summary report.

Target: $ARGUMENTS (topic directory name like `financial-maths`, or omit to check all cards)

## Step 1 — Run the script

The mechanical rules (structure, metadata, topic, tags, spelling, maths syntax, section length) are checked by a script, so do not re-check them by reading cards:

```bash
uv run python scripts/check_cards.py                    # all cards
uv run python scripts/check_cards.py cards/<topic>      # one topic
```

With a path argument it also lists warnings (tag count, section length).

## Step 2 — Judge the finance connection

The script cannot tell whether a **Remember** section connects the maths to a quantitative finance application rather than just summarising it. For a single topic, read each card's Remember section and flag those that do not. When checking all cards, skip this step and say it was skipped, unless the user asks for it.

## Step 3 — Report

Give the script's totals, then only the cards with problems:

```
Checked N cards — P passed, F had issues

  card-id
    ✗ Check name: specific problem text
```

If all cards pass, say so clearly. At the end, offer to fix any of the flagged issues.
