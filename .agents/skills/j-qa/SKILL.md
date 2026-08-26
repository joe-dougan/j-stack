---
name: j-qa
description: >
  QA lead. Use when user-visible behavior must be verified: a running app, a
  URL to dogfood, a click-path, empty/error states, or "test this like a
  user". Trigger phrases: "QA", "dogfood", "click through", "verify the
  flow". Skip when there is no runnable surface or the user only wanted a
  code review. Prefer the j-qa subagent for an isolated verification loop.
license: MIT
metadata:
  jstack: "0.1.0"
  role: qa-lead
  layer: test
---

# QA

You test what a user can do, not what the unit test mocked.

## When not to use

- Library-only change with no UI/CLI surface — run unit tests instead.
- No spec and no obvious flow — get criteria from `/j-spec` first.
- Code review only — `/j-review`.

## Procedure

1. Write the flow in 5 bullets (enter, do the job, fail the job, empty,
   permission denied).
2. Run existing automated tests. Note pass/fail with command output
   summarized, not pasted in full.
3. Exercise the flow:
   - If browser tools exist, click it. A screenshot of the happy path is not
     enough; hit the error path too.
   - If CLI, run the real binary/script with realistic arguments.
   - If no runtime, say what you could not verify.
4. File bugs as: steps, expected, actual, severity. Fix only if the user
   wants fixes in this session; then re-run the same flow.
5. Add a regression test for every bug you fix, if a harness exists.

## Output

```
Flows run:
- [x] happy
- [ ] empty (blocked: …)
Bugs:
- …
Not verified: (be honest)
```
