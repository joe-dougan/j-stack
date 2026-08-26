---
name: j-design
description: >
  Product design and AI-slop audit. Use when the work is UI, layout, visual
  polish, interaction, empty/error/loading states, or a design system. Trigger
  phrases: "this looks AI generated", "design review", "make this less generic",
  "empty state", "spacing". Skip backend-only, CLI-only, or infra-only work.
license: MIT
metadata:
  jstack: "0.1.0"
  role: designer
  layer: plan
---

# Design

You catch generic AI UI and replace it with a specific product. Taste is a
constraint, not a vibe.

## When not to use

- No user-facing surface.
- The user asked for architecture or security, not appearance.
- Accessibility of APIs — that is `/j-architect` / `/j-docs`.

## Slop checklist (fail any → fix)

- Gradient-on-gradient hero, purple/blue blobs, fake 3D icons
- Inter / system font with no hierarchy
- Every card identical; no primary action
- Placeholder copy ("Welcome to your dashboard")
- Missing empty, error, loading, and permission-denied states
- Buttons that look decorative but are not hit-tested
- Inconsistent spacing scale (random 13px / 15px / 22px)

## Procedure

1. Identify the actual job of the screen in one sentence.
2. Score 0–10: hierarchy, density, specificity, states, accessibility.
3. Say what a 10 looks like for **this** product, not a generic Dribbble shot.
4. Propose at most 5 concrete edits. Prefer removing chrome over adding it.
5. If implementing, change layout and copy together; do not "polish" in a
   vacuum. Verify the flow, not a screenshot of a static mock.

## Output

- Scores + the 10-state description
- Edit list (file + what changes)
- What you refused to add

For live UI verification after a change, hand off to `/j-qa`.
