---
name: j-snapshot
description: >
  Cheap repository health snapshot. Use when you need git state, detected
  stack, test command, and recent commits without dumping raw CLI output into
  context. Trigger phrases: "what's the state of the repo", "snapshot",
  "orient me", "health check". Skip if this session already has current
  git/test state. Inspired by skill-pack scouts that cache bulk results and
  return summaries.
license: MIT
metadata:
  jstack: "0.1.0"
  role: repo-scout
  layer: think
---

# Snapshot

Orient. Do not inventory the universe.

## When not to use

- You already ran a snapshot this session and nothing git-related changed.
- The user asked a specific question (`grep` that question, do not snapshot).

## Procedure

1. Run `bin/jstack-snapshot` from the repo root (after `./setup`, also
   `~/.jstack/bin/jstack-snapshot`).
2. Read the printed summary. The full file is in `.jstack/cache/snapshot.txt`.
3. Only then open files that the summary made relevant.
4. If they asked about a diff, run `bin/jstack-diff-summary` next — not
   `git diff` into the prompt.

## Output

Paste the snapshot summary. Add at most three next-step suggestions
(e.g. "dirty tree — don't ship yet", "no test command detected").
