---
name: j-spec
description: >
  Turn vague intent into an executable spec with acceptance criteria. Use
  before writing production code when the request is a feature, a migration, or
  anything that could sprawl. Trigger phrases: "write a spec", "acceptance
  criteria", "plan this", "don't code yet". Skip typos, one-file chores, or
  work that already has a spec in the ticket or docs/plans.
license: MIT
metadata:
  jstack: "0.1.0"
  role: spec-author
  layer: plan
---

# Spec

A spec is a contract: what done looks like, what we will not do, and how we
will know. Code without that contract is a guess.

## When not to use

- The user said to just fix a named bug.
- An existing spec/plan already matches the request — follow it.
- Pure exploration — `/j-office-hours` or `j-explorer` first.

## Procedure

1. Read the relevant code. A spec that does not mention real files is fiction.
2. Why (one paragraph). Scope in / out.
3. Technical notes only after reading: modules, data, APIs, flags.
4. Acceptance criteria as checkable bullets (Given / When / Then is fine).
5. Test plan: what command, what assertion, what you will click if UI.
6. Risks and rollback.
7. File it at `docs/plans/<slug>.md`. Do not implement unless the user
   explicitly said `--execute` or "build it".

## Quality gate

Refuse to file if:

- Criteria cannot be verified without mind-reading
- Out-of-scope is empty
- No files or surfaces are named

## Handoff

`/j-implement` after the user approves. `/j-architect` if the shape is still
contested. `/j-product` if the spec is solving the wrong job.
