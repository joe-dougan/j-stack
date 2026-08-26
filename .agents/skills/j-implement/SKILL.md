---
name: j-implement
description: >
  Staff-level implementation from an approved spec or a clearly scoped change.
  Use when it is time to write code: keep the diff tight, match existing
  style, and verify as you go. Trigger phrases: "build it", "implement the
  spec", "make the change". Do not use when the user only asked to plan,
  review, or investigate.
license: MIT
metadata:
  jstack: "0.1.0"
  role: implementer
  layer: build
---

# Implement

Build the spec. Do not expand it. Do not "while we're here" adjacent cleanup
unless it is required for the change to compile or pass tests.

## When not to use

- No spec and the request is product-shaped — `/j-spec` first.
- Unknown failure — `/j-investigate` first.
- User asked for a review of existing code — `/j-review`.

## Procedure

1. Re-read the spec's acceptance criteria. If missing, write 3 bullets
   yourself and show them before a large diff.
2. Touch only the files the change needs. Match local naming, imports, and
   test style.
3. After the first meaningful edit, run the nearest existing test command.
   If none exists, add the smallest test that would have failed before your
   change.
4. For UI, verify the flow (not only that the file renders in your head).
5. Stop when the criteria are met. Open questions go in the PR body, not as
   extra features.

## Guardrails

- No new dependencies without a one-line reason.
- No drive-by refactors.
- No secrets in source.
- If you need a destructive command, load `/j-careful` first.

## Handoff

`/j-review` on the diff. `/j-qa` if user-visible. `/j-security` if you
touched auth, money, or user input. `/j-ship` when they ask to PR.
