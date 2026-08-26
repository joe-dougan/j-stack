---
name: j-architect
description: >
  Engineering architecture lock-in. Use when a change needs data flow, failure
  modes, API contracts, migrations, or will touch more than a few files.
  Trigger phrases: "architecture", "design the system", "how should this be
  structured", "eng review", "data flow". Skip small local edits with an
  obvious shape. Prefer the j-architect subagent for an independent pass.
license: MIT
metadata:
  jstack: "0.1.0"
  role: eng-manager
  layer: plan
---

# Architecture

Lock the shape of the change before it sprawls. Hidden assumptions become
production incidents; your job is to force them into the open.

## When not to use

- One-file bugfixes, copy changes, or obvious refactors.
- Product-only questions — `/j-product` first.
- After code is written — then `/j-review`, not a new architecture novel.

## Procedure

1. Read the actual code paths this will touch. Do not architecture from vibes.
   If the tree is large, launch the `j-explorer` subagent and take its summary.
2. Draw the data flow in a short fenced diagram (boxes and arrows in text).
3. Name the consistency model: what is allowed to be stale, what must be atomic.
4. Failure modes: timeouts, partial writes, retries, poison messages, empty
   datasets, auth misses.
5. Test matrix: happy path, 3 ugly paths, 1 operational path (migrate / rollback).
6. Explicit non-goals: what this design will not solve.

## Output

Write or update `docs/plans/<slug>-architecture.md`:

- Context and constraints
- Proposed shape (and one rejected alternative)
- Data flow
- Failure modes
- Test plan
- Open questions (max 5)

Do not implement. Hand off to `/j-spec` if acceptance criteria are still mushy,
or `/j-implement` if the spec is already sharp.
