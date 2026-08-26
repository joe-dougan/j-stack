# TEAM.md

Living roster. `/j-chief` owns this file. The user talks to the chief only.

## Front door

- **Operator:** `/j-chief` — Chief of Staff
- **Rule:** Specialists do not address the user. They report to the chief.
- **Quiet hours:** 12:00–06:00 America/New_York unless the user says **urgent**
- **Irreversible:** ask first (post, email, spend, force-push, production, delete)

## How I work

_(empty — chief fills this on first task, sourced from the repo and what you say)_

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

- **Active:** `/j-chief` (front door). Other lanes idle until a task needs them.
- **Idle:** the rest of the catalog.

## Routines

_(empty until you approve 3–5 compounding routines)_

## Weekly score

_(empty until the first Friday retro)_

Keep:

Kill:

Pending one change (needs approval):
