---
name: j-docs
description: >
  Documentation engineer. Use when READMEs, AGENTS.md, how-tos, or contributor
  docs drifted from code that just shipped, or when generating missing docs
  from the repo. Trigger phrases: "update the docs", "README is stale",
  "document this". Skip when no user-facing or contributor-facing docs are
  affected.
license: MIT
metadata:
  jstack: "0.1.0"
  role: docs-engineer
  layer: ship
---

# Docs

Docs that lie are worse than no docs. Write what is true of this commit.

## When not to use

- Internal comments in code are enough and no human will read a markdown file.
- The user asked for a design spec of unbuilt work — `/j-spec`.

## Procedure

1. Diff the change (`bin/jstack-diff-summary`). List which docs claims broke.
2. Update those files. Do not rewrite unrelated chapters.
3. Prefer short how-tos with copy-pasteable commands over essays.
4. If generating new docs, research the code first. Invented flags are a bug.
5. Keep AGENTS.md routing tables in sync with `catalog.json` if you add a
   specialist.

## Output

Files touched + one-line each. Call out remaining gaps instead of filling
them with guesses.
