# Adding a specialist

Specialists are cheap to add and expensive if they are vague. Follow this list so the dispatcher can skip them.

## 1. Pick the kind

| Need | Make a |
|------|--------|
| Repeatable procedure the parent should follow | Skill in `.agents/skills/<id>/SKILL.md` |
| Long search, independent audit, or noisy tool loop | Subagent in `.cursor/agents/<id>.md` |
| Both (playbook + isolated pass) | Skill that names the subagent |

`id` is lowercase-hyphen, matches the folder or filename, max 64 chars, no leading/trailing/double hyphens.

## 2. Write the description like a tripwire

The agent routes on **description**, not the body. Include:

- What the specialist does
- Concrete trigger phrases
- When **not** to fire (at least in the body; better if the description also says skip)

Bad: `Helps with product.`
Good: `Use when the user asks if something is worth building. Skip scoped tickets.`

## 3. Keep SKILL.md short

Under 500 lines. Put deep checklists in `references/` next to the skill.

Required body section: **When not to use**.

## 4. Register

1. Row in `catalog.json` (`skills` or `subagents`).
2. Mention the id in `.cursor/rules/j-stack.mdc` (the validator checks this for skills).
3. One-line row in `harness/AGENTS.section.md` and `README.md`.
4. `python3 scripts/validate-stack.py`

## 5. Readonly by default for auditors

If the job is "look, then report", set `readonly: true` on the subagent. Fixes belong to `/j-implement` after the user asks.

## 6. Scripts belong on disk

If the specialist would dump CLI output, add a `bin/jstack-*` helper that writes `.jstack/cache/` and prints a summary. Point the playbook at the helper.
