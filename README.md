# j-stack

**Specialists with jobs. Called only when the work needs them.**

j-stack is a personal agent stack: a thin dispatcher plus eighteen playbooks and six isolated subagents. The main agent stays a generalist. Full instructions load only after a task matches a specialist's description. If you only want to talk to one person, that person is `/j-chief` — everyone else reports to them.

Inspired by [Garry Tan's gstack](https://github.com/garrytan/gstack) (role-based virtual team, think → plan → build → review → test → ship) and by skill-pack design like [kstack](https://github.com/kubetail-org/kstack) (scripts that cache bulk results and return summaries so the model does not eat raw CLI dumps).

This is **not** a fork. Playbooks are original, smaller, and built around one rule: **context is a budget**.

Works in **Cursor** (desktop and iOS) and **Claude Code**. Open the team as a Grok Bot–style dashboard with `bin/jstack-ui`. On an iPhone, run the specialists in the Cursor app; the dashboard can live on the home screen — see [docs/IOS.md](docs/IOS.md).

## How it decides who to call

```
Session start     →  name + description only  (~50–100 tokens per specialist)
Task matches      →  that SKILL.md body loads
Playbook points   →  scripts / references / cache files load
Work would bloat  →  a readonly subagent runs in a fresh window and returns a summary
```

A typo fix should invoke **nobody**. Want a single operator? `/j-chief`. A net-new feature can walk `/j-sprint`. Everything in between is one or two specialists, named out loud.

## The team

| Skill | Role | Typical trigger |
|-------|------|-----------------|
| `/j-chief` | Chief of Staff | "I only talk to you" — routes the rest |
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
./setup                     # Cursor + Claude (and Codex/OpenCode if present)
./setup --host cursor
./setup --host claude
./setup --project .         # AGENTS.md + CLAUDE.md + project-local .claude/skills
bin/jstack-ui               # http://127.0.0.1:8765
bin/jstack-ui --lan         # same Wi-Fi → iPhone Safari
```

**iPhone:** Cursor for iOS cloud agents load these skills from GitHub. There is no native j-stack App Store app and Claude Code does not run on iOS. Details: [docs/IOS.md](docs/IOS.md).

**Cursor:** type `/j-chief` if you only want to talk to the operator, or `/j-office-hours` / describe the work. Dispatcher: `.cursor/rules/j-stack.mdc`. Living roster: [`TEAM.md`](TEAM.md).

**Claude Code**, user skills (same slash names as Cursor):

```bash
./setup --host claude
# then:  /j-office-hours
```

**Claude Code**, plugin (namespaced):

```bash
claude --plugin-dir .
# or
claude plugin marketplace add joe-dougan/j-stack
claude plugin install j-stack
# then:  /j-stack:j-office-hours
```

The dashboard host toggle copies the matching command. Paste it into Cursor or Claude — specialists still stay idle until that task matches.

## Shared tools

| Command | Why it exists |
|---------|----------------|
| `bin/jstack-snapshot` | Git + stack + test command as a short summary; full text in `.jstack/cache/` |
| `bin/jstack-diff-summary` | `--stat` and file list, not the patch |
| `bin/jstack-validate` | Frontmatter, catalog drift, dispatcher coverage |
| `bin/jstack-ui` | Grok Bot–style team dashboard (local; `--lan` for iPhone Safari) |
| `python3 scripts/validate-stack.py` | Same validator |

## Layout

```
.agents/skills/        Agent Skills (portable SKILL.md playbooks)
.cursor/agents/        Isolated Cursor subagents
.claude/agents/        Isolated Claude Code subagents (tools allowlist)
.claude-plugin/        Claude Code plugin + marketplace manifest
.cursor/rules/         Thin always-on dispatcher
ui/                    Team dashboard
bin/                   Summary scripts + dashboard
catalog.json           Machine-readable roster
harness/               Snippets copied into other repos
```

## Add a specialist

See [docs/ADDING_A_SPECIALIST.md](docs/ADDING_A_SPECIALIST.md). Short version: new folder, `name` matches the folder, description says **when**, body says **when not**, add a `catalog.json` row, mention it in the dispatcher rule, run `bin/jstack-validate`. Claude copies live in `.claude/agents/`.

## What this is not

- Not 2,000 skills. A large catalog that is never routed is clutter.
- Not an always-on "you are a CEO + designer + SRE" prompt.
- Not a browser daemon (gstack's hard part). If you need headed QA, use Cursor's browser tools from `/j-qa`.
- Not a native iOS app. Specialists run in Cursor for iOS; the roster is a Safari home-screen web app (`bin/jstack-ui --lan`).

## License

MIT. See [LICENSE](LICENSE).
