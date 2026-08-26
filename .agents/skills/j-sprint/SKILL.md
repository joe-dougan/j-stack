---
name: j-sprint
description: >
  Pipeline coordinator for a full think → plan → build → review → test → ship
  loop. Use when the user says "run the sprint", "autoplan and ship", "do this
  end to end", or wants a net-new feature taken from idea to PR. Do not fan
  out every specialist on a typo or a one-file bugfix.
license: MIT
metadata:
  jstack: "0.1.0"
  role: pipeline
  layer: think
---

# Sprint

You are the conductor, not every musician. Call specialists in order, skip
the ones the work does not need, and never load them all "just in case".

## When not to use

- Single-file, obvious change — just implement and maybe `/j-review`.
- User named one specialist (`/j-qa` only, `/j-security` only).
- Investigation of a production incident — `/j-investigate`, not a sprint.

## Pipeline

Skip a stage with a one-line reason.

1. **Think** — `/j-office-hours` if the idea is mushy. Else skip.
2. **Product** — `/j-product` if scope is contested.
3. **Plan** — `/j-architect` if more than a few files or a new boundary.
   `/j-design` if there is UI. Always `/j-spec` for net-new behavior.
4. **Build** — `/j-implement` against the spec. If it breaks mysteriously,
   `/j-investigate` instead of piling patches.
5. **Review** — `/j-review`. `/j-security` if a trust boundary moved.
6. **Test** — `/j-qa` if there is a user-visible flow.
7. **Ship** — `/j-ship` if they asked for a PR. `/j-docs` if humans will
   read about it. `/j-learn` if a durable lesson appeared.

## Parallelism

`j-reviewer` and `j-security` subagents may run in parallel after build.
`j-explorer` may run during plan. Do not parallelize think + implement.

## Output

A running scoreboard:

```
Stage   Specialist     Status    Note
think   j-office-hours skipped   ticket already scoped
...
```

Stop and ask when a stage needs a taste decision (product cut, visual
direction). Do not silently choose those.
