# j-stack — AI engineering specialists

j-stack is a **thin harness** plus a set of **fat skills**. The always-on piece is a routing table. Every specialist playbook stays on disk until the current task actually needs that role.

This file is the harness-agnostic map. Cursor also reads `.cursor/rules/j-stack.mdc` (always apply) and discovers skills from `.agents/skills/`.

## How routing works

1. Session start: the agent sees each skill's `name` + `description` (~50–100 tokens each).
2. Match: if the task clearly fits a specialist, load that `SKILL.md` only.
3. Deeper refs: scripts and `references/` files load only when the playbook points at them.
4. Isolated work: launch a `.cursor/agents/` subagent when the parent would drown in grep output or when a second pair of eyes is the point.

Do **not** invoke `/j-sprint` for a one-line fix. Do **not** load `/j-security` for a CSS tweak. Do **not** load `/j-office-hours` when the ticket is already scoped. If the user only wants to talk to one agent, that is `/j-chief`.

## Sprint

Think → Plan → Build → Review → Test → Ship → Reflect

Each stage has one or two specialists. The dispatcher picks the stage from the user request; it does not walk the whole pipeline unless asked (`/j-sprint`).

## Available skills

See [harness/AGENTS.section.md](harness/AGENTS.section.md) or `catalog.json`.

## Shared tools

| Command | Purpose |
|---------|---------|
| `bin/jstack-snapshot` | Repo health summary; caches under `.jstack/cache/` |
| `bin/jstack-diff-summary` | Diff stat + file list, not the patch |
| `bin/jstack-validate` | Check skill/subagent frontmatter and catalog drift |
| `./setup` | Install skills into Cursor / Claude Code / Codex |
| `bin/jstack-ui` | Team dashboard; `--lan` for iPhone Safari / home screen |

## Conventions

- Skill folder name, `SKILL.md` `name:`, and catalog `id` must match.
- Descriptions are the routing key. They must say **what** and **when**.
- Every playbook has a **When not to use** section so the model can skip it.
- Subagents that audit (`j-reviewer`, `j-security`, `j-architect`, `j-explorer`) are `readonly: true`.
