# TEAM.md

Living roster. `/j-chief` owns this file. The user talks to the chief only.

## Front door

- **Operator:** `/j-chief` — Chief of Staff
- **Rule:** Specialists do not address the user. They report to the chief.
- **Quiet hours:** 12:00–06:00 America/New_York unless the user says **urgent**
- **Irreversible:** ask first (post, email, spend, force-push, production, delete)

## How I work

Sourced 2026-08-26 from this repo and git (not from a conversation yet). Gaps at the bottom.

- **Who:** GitHub owner `joe-dougan` (`gh repo view` → https://github.com/joe-dougan/j-stack). Commits in the last 30 days: `joe-dougan` (3) and `Cursor Agent` (2). `docs/learnings.md` does not exist.
- **What this repo is:** a thin dispatcher + 18 playbooks + 6 subagents. Principle: specialists load only when the task needs them (`catalog.json` `principle`, `docs/ARCHITECTURE.md`). Not a product SaaS; the shippable surface is skills, the dashboard (`ui/`, `bin/jstack-ui`), and harness snippets.
- **Hosts they built for:** Cursor desktop, Cursor for iOS (cloud agents), Claude Code (user skills + plugin), Codex, OpenCode (`README.md`, `docs/ARCHITECTURE.md` Compatibility table). Phone loop is Cursor iOS for specialists + Safari PWA for the roster (`docs/IOS.md`). This session is Cursor Cloud invoking `/j-chief`.
- **Taste, from what they shipped:** context is a budget; do not fan out; a typo invokes nobody; `/j-sprint` is opt-in; prefer `bin/jstack-snapshot` / `bin/jstack-diff-summary` over raw CLI dumps (`AGENTS.md`, `docs/ARCHITECTURE.md`). Deliberately left out gstack’s Chromium daemon, USB iOS bridge, and GBrain (`docs/ARCHITECTURE.md` “What we deliberately left out”).
- **Operator contract they wrote:** one front door (`/j-chief`); specialists report to the chief; quiet hours 12:00–06:00 America/New_York unless **urgent**; nothing reaches them until sourced; ask before post / email / spend / irreversible (`6b3d799`, `.agents/skills/j-chief/SKILL.md`).
- **Done (inferred from CI, not confirmed):** `scripts/validate-stack.py` + `python3 -m unittest discover -s tests -v` (PR #1 body, `.github/workflows/ci.yml`).
- **History is one day old:** `9adaa31` initial README → `79a8990` stack (#1, merged 2026-08-26) → `a0a683c` iOS/PWA → `6b3d799` chief front door. No specialist has a job after its own introduction.

**Still unknown (ask):** actual working hours vs the 12–6 ET default; whether Claude Code and the iPhone dashboard are in daily use or just supported; what “done” means for a change in *this* repo; what a bot must never do (beyond the irreversible list already in Front door).

## Lanes (who does what)

| Lane | Bot | Does | Idle unless |
|------|-----|------|-------------|
| Ops | `/j-chief` | Route, gate, keep this file | — (front door) |
| Think | `/j-office-hours` | Worth building? | Ticket already scoped |
| Plan | `/j-product` | Scope / cut | Implementation-only |
| Plan | `/j-architect` | Data flow, failure modes | Tiny local change |
| Plan | `/j-design` | UI, empty/error states | No user-facing surface |
| Plan | `/j-spec` | Acceptance criteria | Spec already exists |
| Build | `/j-implement` | Build the spec | User asked to plan only |
| Build | `/j-investigate` | Name the cause | Cause already known |
| Review | `/j-review` / `j-reviewer` | Diff / PR | No code yet |
| Review | `/j-security` | Auth, secrets, threat model | Cosmetic / docs |
| Test | `/j-qa` | Click the flow | No runnable surface |
| Think | `/j-snapshot` | Cheap repo picture | State already in session |
| Ship | `/j-ship` | Tests + PR | Work not ready |
| Ship | `/j-docs` | Docs drifted | No docs affected |
| Reflect | `/j-learn` | Durable preference | One-off fact |
| Reflect | `/j-retro` | Who shipped | Mid-task |
| Safety | `/j-careful` | Irreversible | Ordinary edits |
| Pipeline | `/j-sprint` | Full loop, internally | One specialist is enough |

Subagents (fresh context, report to chief): `j-explorer`, `j-architect`, `j-reviewer`, `j-security`, `j-investigator`, `j-qa`.

## Active vs idle

Audit 2026-08-26 against `catalog.json` v0.4.0 and `git log --since='30 days'`. Last useful job = last commit that *used* the lane, not the commit that added the playbook.

| Bot | Role | Last useful job | Overlap | Status |
|-----|------|-----------------|---------|--------|
| `/j-chief` | Chief of Staff | This onboarding (`/j-chief` invoke; `TEAM.md`) | — | **Active** |
| `/j-implement` | Staff implementer | None (playbook landed in `79a8990`) | vs generalist one-file edits | Idle |
| `/j-review` / `j-reviewer` | Staff reviewer | None | `j-reviewer` is the isolated twin | Idle |
| `/j-docs` | Docs engineer | None (docs *are* the product) | vs `/j-ship` PR body | Idle |
| `/j-ship` | Release engineer | None | vs `/j-docs` | Idle |
| `/j-learn` | Memory | None (`docs/learnings.md` missing) | vs this file’s How I work | Idle |
| `/j-careful` | Safety | None | Front door already gates irreversible | Idle |
| `/j-snapshot` | Repo scout | None | — | Idle |
| `/j-office-hours` | Product partner | None | vs `/j-product` (think vs cut) | Idle |
| `/j-product` | Founder / CEO | None | vs `/j-office-hours`, `/j-spec` | Idle |
| `/j-architect` | Eng manager | None | skill + readonly subagent | Idle |
| `/j-design` | Designer | None | vs `/j-qa` on `ui/` | Idle |
| `/j-spec` | Spec author | None | vs `/j-product` | Idle |
| `/j-investigate` | Debugger | None | skill + `j-investigator` | Idle |
| `/j-security` | Security officer | None | skill + readonly subagent | Idle |
| `/j-qa` | QA lead | None | skill + subagent; surface is `bin/jstack-ui` | Idle |
| `/j-retro` | Eng manager | None | vs weekly score in this file | Idle |
| `/j-sprint` | Pipeline | None | wraps the others; opt-in only | Idle |

Subagents: `j-explorer`, `j-architect`, `j-reviewer`, `j-security` (readonly); `j-investigator`, `j-qa`. None used yet.

**Proposed field team (needs approval — not written as Active yet):** `/j-chief` (always), `/j-implement`, `j-reviewer`, `/j-docs`, `/j-ship`, `/j-learn`, `/j-careful`. Call `/j-design` + `/j-qa` only when `ui/` changes. Everyone else stays idle until a task matches.

## Routines

_(empty until you approve 3–5 compounding routines — proposals are in the chief’s onboarding note, not live)_

## Weekly score

_(empty until the first Friday retro)_

Keep:

Kill:

Pending one change (needs approval):
