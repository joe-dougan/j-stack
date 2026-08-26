# j-stack

**Specialists with jobs. Called only when the work needs them.**

j-stack is a personal agent stack: a thin dispatcher plus seventeen playbooks and six isolated subagents. The main agent stays a generalist. Full instructions load only after a task matches a specialist's description.

Inspired by [Garry Tan's gstack](https://github.com/garrytan/gstack) (role-based virtual team, think → plan → build → review → test → ship) and by skill-pack design like [kstack](https://github.com/kubetail-org/kstack) (scripts that cache bulk results and return summaries so the model does not eat raw CLI dumps).

This is **not** a fork. Playbooks are original, smaller, and built around one rule: **context is a budget**.

## How it decides who to call

```
Session start     →  name + description only  (~50–100 tokens per specialist)
Task matches      →  that SKILL.md body loads
Playbook points   →  scripts / references / cache files load
Work would bloat  →  a readonly subagent runs in a fresh window and returns a summary
```

A typo fix should invoke **nobody**. A net-new feature can walk `/j-sprint`. Everything in between is one or two specialists, named out loud.

## The team

| Skill | Role | Typical trigger |
|-------|------|-----------------|
| `/j-office-hours` | Product partner | "is this worth building" |
| `/j-product` | Founder / CEO | scope, cut, 10-star version |
| `/j-architect` | Eng manager | data flow, failure modes |
| `/j-design` | Designer | UI, AI slop, empty states |
| `/j-spec` | Spec author | acceptance criteria before code |
| `/j-implement` | Implementer | build the spec, nothing else |
| `/j-review` | Staff reviewer | pending diff / PR |
| `/j-security` | Security officer | auth, secrets, threat model |
| `/j-qa` | QA lead | click the flow like a user |
| `/j-investigate` | Debugger | unknown cause — no patch first |
| `/j-snapshot` | Repo scout | cheap health picture |
| `/j-ship` | Release engineer | tests + PR |
| `/j-docs` | Docs engineer | docs drifted |
| `/j-learn` | Memory | durable preference |
| `/j-retro` | Eng manager | end of week |
| `/j-careful` | Safety | destructive commands |
| `/j-sprint` | Conductor | full pipeline, on request |

Subagents (fresh context): `j-explorer`, `j-architect`, `j-reviewer`, `j-security`, `j-investigator`, `j-qa`. Auditors are read-only.

Authoritative routing table: [`catalog.json`](catalog.json).

## Install

```bash
git clone https://github.com/joe-dougan/j-stack.git
cd j-stack
./setup                  # Cursor, Claude Code, Codex, OpenCode — whatever is present
./setup --host cursor    # one host
./setup --project .      # write dispatcher into this repo for teammates
```

Then in Cursor, type `/j-office-hours` or just describe the work. The always-on rule at `.cursor/rules/j-stack.mdc` is a routing table, not a second novel.

## Shared tools

| Command | Why it exists |
|---------|----------------|
| `bin/jstack-snapshot` | Git + stack + test command as a short summary; full text in `.jstack/cache/` |
| `bin/jstack-diff-summary` | `--stat` and file list, not the patch |
| `bin/jstack-validate` | Frontmatter, catalog drift, dispatcher coverage |
| `python3 scripts/validate-stack.py` | Same validator |

## Layout

```
.agents/skills/     Agent Skills (portable SKILL.md playbooks)
.cursor/agents/     Isolated subagents
.cursor/rules/      Thin always-on dispatcher
bin/                Summary scripts (kstack-style)
catalog.json        Machine-readable roster
harness/            Snippet copied into other repos
```

## Add a specialist

See [docs/ADDING_A_SPECIALIST.md](docs/ADDING_A_SPECIALIST.md). Short version: new folder, `name` matches the folder, description says **when**, body says **when not**, add a `catalog.json` row, mention it in the dispatcher rule, run `bin/jstack-validate`.

## What this is not

- Not 2,000 skills. A large catalog that is never routed is clutter.
- Not an always-on "you are a CEO + designer + SRE" prompt.
- Not a browser daemon (gstack's hard part). If you need headed QA, use Cursor's browser tools from `/j-qa`.

## License

MIT. See [LICENSE](LICENSE).
