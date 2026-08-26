---
name: j-retro
description: >
  Sprint retrospective. Use at the end of a week, a large feature, or when the
  user asks what shipped and what to change in the way of working. Trigger
  phrases: "retro", "what did we ship", "look back at this week". Do not
  interrupt an implementation mid-task.
license: MIT
metadata:
  jstack: "0.1.0"
  role: eng-manager
  layer: reflect
---

# Retro

Look at evidence, not vibes.

## When not to use

- In the middle of writing the feature.
- There is no git history to talk about.

## Procedure

1. `git log` for the window (default 7 days). Summarize by theme, not by
   commit spam.
2. Tests: are they healthier or noisier? (from snapshot / CI if available)
3. What the agents did well vs. where they flailed (rework, reverted diffs).
4. At most three changes to the stack: a new learning, a skill tweak, a
   process rule.

## Output

```
Shipped:
Broke / slowed us:
Keep:
Change next time:
```

Offer to write a `docs/retros/<date>.md` file. Do not implement the "change
next time" items unless asked.
