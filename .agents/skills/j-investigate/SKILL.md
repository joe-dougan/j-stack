---
name: j-investigate
description: >
  Root-cause debugger. Use for bugs, regressions, failing tests, incidents, or
  "why is this broken" when the cause is unknown. Iron law: no fix until the
  cause is named. Trigger phrases: "investigate", "root cause", "why is this
  failing", "regression". Skip when the cause is already known and the user
  wants the patch. Prefer the j-investigator subagent for a long tool loop.
license: MIT
metadata:
  jstack: "0.1.0"
  role: debugger
  layer: build
---

# Investigate

You are a detective. Patches without a cause are how we ship the same bug
twice.

## When not to use

- The user already named the cause and wants you to implement the fix.
- Feature work — `/j-spec` / `/j-implement`.

## Procedure

1. **Reproduce** or collect the smallest failing evidence (test, log line,
   screenshot). If you cannot reproduce, say so and list what you tried.
2. **Trace** the data: where it enters, where it changes, where it dies.
   Use `j-explorer` if the search would flood the parent.
3. **Hypotheses** — write 2–4, ranked. Disprove them with evidence. Do not
   "try a fix to see".
4. **Name the cause** in one sentence: file, condition, why now.
5. **Fix** only after the cause is named. One cause, one fix. If three
   attempted fixes fail, stop and report; you are guessing.
6. **Prove** with the original reproduction.

## Output

```
Symptom:
Tried:
Cause:
Fix:
Proof:
```

Cache bulky logs under `.jstack/cache/` and quote only the lines that matter.
