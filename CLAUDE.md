# j-stack — Claude Code

j-stack is a virtual engineering team. Specialists load **only when the task needs that role.** Do not pull every skill into context.

## Install

From this repo:

```bash
./setup --host claude
# or, as a Claude Code plugin (namespaced skills):
claude --plugin-dir .
```

From another repo, paste this into Claude Code:

> Install j-stack for Claude Code: clone or point at the j-stack checkout, run `./setup --host claude`, then add a **j-stack** section to CLAUDE.md that says to use these skills only when the task matches: /j-chief, /j-office-hours, /j-product, /j-architect, /j-design, /j-spec, /j-implement, /j-review, /j-security, /j-qa, /j-investigate, /j-snapshot, /j-ship, /j-docs, /j-learn, /j-retro, /j-careful, /j-sprint. Prefer `bin/jstack-snapshot` over dumping git/test output. Never load all specialists at once. If the user only talks to one agent, that is /j-chief.

Plugin install (namespaced as `/j-stack:<skill>`):

```bash
claude plugin marketplace add joe-dougan/j-stack
claude plugin install j-stack
```

Or run this checkout in place:

```bash
claude --plugin-dir /path/to/j-stack
```

After a plugin install, invoke `/j-stack:j-chief`. After `./setup --host claude` (user skills dir), invoke `/j-chief`.

## Dispatcher

1. Match the request to **one** specialist. Name + description are enough to decide.
2. Load that `SKILL.md` only. Skip everyone else.
3. A typo fix is you — no specialist.
4. `/j-sprint` (or `/j-stack:j-sprint`) is the full pipeline, opt-in only.
5. Isolated subagents: `j-explorer`, `j-architect`, `j-reviewer`, `j-security`, `j-investigator`, `j-qa`.
6. `/j-chief` is the single front door: the user talks only to the chief; other specialists report back.

## Skills

| Skill | Role | Use when |
|-------|------|----------|
| `/j-chief` | Chief of Staff | Single operator — route the rest of the team |
| `/j-office-hours` | Product partner | New idea, "is this worth building" |
| `/j-product` | Founder / CEO | Scope, cut, 10-star version |
| `/j-architect` | Eng manager | Architecture, data flow, failure modes |
| `/j-design` | Designer | UI, AI slop, empty/error states |
| `/j-spec` | Spec author | Executable spec before code |
| `/j-implement` | Implementer | Build from an approved spec |
| `/j-review` | Staff reviewer | Pending diff, production bugs |
| `/j-security` | Security officer | Auth, secrets, threat model |
| `/j-qa` | QA lead | User-visible flow, running app |
| `/j-investigate` | Debugger | Unknown root cause — no fix first |
| `/j-snapshot` | Repo scout | Cheap health picture, not a CLI dump |
| `/j-ship` | Release engineer | Tests + PR |
| `/j-docs` | Docs engineer | Docs drifted |
| `/j-learn` | Memory | Durable preference / pitfall |
| `/j-retro` | Eng manager | End of sprint lookback |
| `/j-careful` | Safety | Destructive or irreversible actions |
| `/j-sprint` | Pipeline | Full think → plan → build → review → test → ship |

## Tools

| Command | Why |
|---------|-----|
| `bin/jstack-snapshot` | Repo health summary |
| `bin/jstack-diff-summary` | Diff stat, not the patch |
| `bin/jstack-ui` | Grok Bot–style team dashboard (`--lan` for iPhone Safari) |

See [AGENTS.md](AGENTS.md) and [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).
