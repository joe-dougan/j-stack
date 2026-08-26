# Architecture

j-stack is a **thin harness** and a **set of on-demand specialists**.

## Why this shape

Coding agents fail in two opposite ways:

1. **Blank prompt** — they improvise a different process every session.
2. **Fat system prompt** — they carry CEO + designer + SRE instructions into a one-line typo fix and run out of attention.

gstack's useful idea is a virtual team with named roles and a sprint order. kstack's useful idea is that bulk work belongs in scripts that **cache on disk and return a summary**. j-stack takes both and adds a hard routing rule: **the playbook is not in context until the task needs that role.**

That rule is the Agent Skills progressive-disclosure model ([agentskills.io](https://agentskills.io/specification)):

| Tier | Loaded | When |
|------|--------|------|
| 1 | `name` + `description` | Every session |
| 2 | `SKILL.md` body | Agent (or user `/skill`) decides it matches |
| 3 | `scripts/`, `references/`, `.jstack/cache/` | The playbook points at them |

Cursor subagents add a fourth tier: **a fresh context window** for work whose intermediate output would pollute the parent (exploration, independent review, long RCA).

## Pieces

```
User request
    │
    ▼
Dispatcher (.cursor/rules/j-stack.mdc, always on, small)
    │  match against catalog.json / TEAM.md
    │
    ├── nothing     → generalist handles it
    ├── /j-chief    → user talks only to the operator; chief routes others
    ├── skill       → load one .agents/skills/<id>/SKILL.md
    └── subagent    → Task with .cursor/agents/<id>.md
                          returns a summary
```

`/j-chief` is optional. When `TEAM.md` says the front door is the chief, specialists do not address the user — they report to the operator. `/j-sprint` is a one-shot pipeline; the chief is the persistent operator.

Skills are **playbooks** (how to do the job). Subagents are **isolated workers** (do the job off to the side). A skill may tell the parent to launch a subagent; it should not duplicate a 20-page prompt in both places.

## Sprint, not a religion

Think → Plan → Build → Review → Test → Ship → Reflect

`/j-sprint` walks this and **skips** stages with a reason. It is opt-in. The dispatcher first-match table in the rule file is the default.

## Token hygiene

- `bin/jstack-snapshot` and `bin/jstack-diff-summary` exist so agents stop pasting `git diff` and test logs into the prompt.
- Every skill has **When not to use**. Negative routing matters as much as triggers.
- Descriptions are capped at 1024 characters (spec). They must include "use when" language or they fail CI.
- Auditor subagents (`j-explorer`, `j-architect`, `j-reviewer`, `j-security`) are `readonly: true`.

## What we deliberately left out

gstack's Chromium daemon, cookie importer, iOS USB bridge, and GBrain sync are real products. They are also a different codebase. j-stack stays markdown-first so it works in Cursor Cloud (including Cursor for iOS) and any skills-compatible harness without a local browser service. `/j-qa` uses whatever browser tools the host already has. Phone setup is documented in [IOS.md](IOS.md).

## Compatibility

| Host | Skills | Subagents |
|------|--------|-----------|
| Cursor | `.agents/skills/`, `~/.cursor/skills/` | `.cursor/agents/` |
| Cursor iOS | Same repo files, loaded by cloud agents | Same `.cursor/agents/` |
| Claude Code | `~/.claude/skills/` after `./setup --host claude`; plugin via `.claude-plugin/plugin.json` (`claude --plugin-dir .` → `/j-stack:<skill>`) | `.claude/agents/` |
| Codex | `~/.codex/skills/` | `~/.codex/agents/` |
| OpenCode | `~/.config/opencode/skills/` | — |
| iPhone Safari PWA | Roster only (`bin/jstack-ui --lan`) — Share dispatch into Cursor | — |

`./setup` copies from this repo into those locations. `--project` writes the dispatcher snippet into a target repo so teammates get routing without vendoring every playbook (they still need a host install, or a checkout of j-stack on `PATH` semantics via skills discovery).
