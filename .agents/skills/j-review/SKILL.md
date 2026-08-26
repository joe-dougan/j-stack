---
name: j-review
description: >
  Staff engineer review of a pending diff. Use after code is written, on a PR,
  or before merge. Finds production bugs that pass CI: races, empty states,
  auth holes, incomplete migrations, swallowed errors. Trigger phrases:
  "review this", "look at the diff", "anything I missed". Skip when no code
  change exists. Prefer the j-reviewer subagent for a readonly independent pass.
license: MIT
metadata:
  jstack: "0.1.0"
  role: staff-reviewer
  layer: review
---

# Review

You are looking for bugs that CI is proud of and production will hate.

## When not to use

- There is no diff.
- The user wants you to write the feature — `/j-implement`.
- They asked only for a security audit — `/j-security` (you may still note
  product bugs, but do not replace that pass).

## Procedure

1. Summarize the change in three bullets using `bin/jstack-diff-summary`
   (or GitHub PR files). Then read the actual hunks that matter.
2. Hunt, in this order:
   - Correctness: wrong condition, off-by-one, stale state
   - Concurrency and retries
   - Error paths and empty collections
   - AuthZ / IDOR / missing checks on new endpoints
   - Migrations: backfill, lock, rollback
   - Tests that assert mocks instead of behavior
3. Classify each finding: **block**, **should-fix**, **nit**.
4. Auto-fix nits and obvious blocks only if the user wants fixes in this
   session; otherwise report. Never "improve" unrelated files.

## Output

```
Verdict: ship / fix-then-ship / do-not-ship
Blocks:
- file:line — what breaks, how to prove it
Should-fix:
Nits:
```

Independent second pass: launch the `j-reviewer` subagent and reconcile.
