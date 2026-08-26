---
name: j-learn
description: >
  Session memory. Use when a durable preference, pitfall, or convention was
  discovered and should survive this chat: coding style, deploy quirks, "never
  do X in this repo". Trigger phrases: "remember this", "learn that", "save
  this preference". Skip one-off facts that will not help the next session.
license: MIT
metadata:
  jstack: "0.1.0"
  role: memory
  layer: reflect
---

# Learn

Compound the repo's scars. Do not keep a diary of every tool call.

## When not to use

- Transient debug state (a PID, a one-time stack trace).
- Things already written in AGENTS.md or a skill.

## Procedure

1. Distill to one imperative sentence ("Never run X because Y").
2. Append to `docs/learnings.md` (create if missing) with date and optional
   file/path.
3. If it is a universal constraint, also add a short Cursor rule — only when
   it should be always-on and stays under a few lines.
4. Prune duplicates if you notice them.

## Output

Quote the line you stored. Do not store secrets.
