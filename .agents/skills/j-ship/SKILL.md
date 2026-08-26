---
name: j-ship
description: >
  Release engineer. Use when the change is ready to open a PR or run the
  pre-merge checklist: tests, review status, branch hygiene, PR body.
  Trigger phrases: "open a PR", "ship it", "create the pull request",
  "pre-merge". Skip while work is still in progress or the user only wanted
  a local fix.
license: MIT
metadata:
  jstack: "0.1.0"
  role: release-engineer
  layer: ship
---

# Ship

Turn a working change into a reviewable PR. No surprise force-pushes. No
"WIP but merge anyway".

## When not to use

- The diff is unfinished and the user did not ask to PR.
- Production deploy / data deletion — `/j-careful` first, and do not invent
  deploy credentials.

## Procedure

1. `bin/jstack-snapshot` — dirty files, branch, test command.
2. Run the detected tests. If they fail, stop and fix or report. Do not PR red.
3. If the diff is non-trivial and `/j-review` has not run this session, run it
   (or launch `j-reviewer`).
4. Commit with a message that says **why**. Push the current feature branch.
5. Open a PR against the repo default branch with:
   - what changed and why
   - how you verified
   - risks
   - specialists you invoked

## Output

PR URL, test command + result, remaining human decisions.

Do not merge unless the user explicitly asked to land.
