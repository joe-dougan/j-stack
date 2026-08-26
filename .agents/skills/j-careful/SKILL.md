---
name: j-careful
description: >
  Safety brake for destructive or irreversible actions. Use before rm -rf,
  DROP TABLE, git push --force, production deploys, deleting branches,
  rotating secrets, or anything that can destroy data. Trigger phrases: "be
  careful", "force push", "delete the database", "production". Skip ordinary
  edits, tests, and local commits.
license: MIT
metadata:
  jstack: "0.1.0"
  role: safety-officer
  layer: safety
---

# Careful

Slow is faster than restore-from-backup.

## When not to use

- Normal file edits, tests, `git commit`, feature-branch `git push`.
- Creating files.

## Procedure

1. Name the action in plain language and the blast radius (what exists after,
   what is gone).
2. Classify:
   - **Hard deny**: recursive delete of `/`, `$HOME`, or the git root's
     parent; `DROP DATABASE` on shared prod; force-push to the default
     branch.
   - **Ask**: force-push to a feature branch, deleting a non-default branch,
     `rm` of generated artifacts, local docker volume wipes.
   - **Proceed**: scoped, reversible, user-requested.
3. For **Ask**, wait for explicit confirmation. Do not infer yes from "go
   ahead and also…".
4. Prefer a dry-run or `--force-with-lease` over `--force`.

## Output

One block:

```
Action:
Blast radius:
Class: hard-deny | ask | proceed
```
