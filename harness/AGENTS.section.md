<!-- j-stack:begin -->
# j-stack

Specialists with tailored roles. The main agent loads a playbook **only when the task needs that role**.

Do not dump every skill into context. Match the request to one row, invoke that skill or subagent, then continue.

| Skill | Role | Use when |
|-------|------|----------|
| `/j-chief` | Chief of Staff | Single operator — user only talks to the chief |
| `/j-office-hours` | Product partner | New idea, "is this worth building" |
| `/j-product` | Founder / CEO | Scope, cut, find the 10-star version |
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
| `/j-docs` | Docs engineer | Docs drifted from what shipped |
| `/j-learn` | Memory | Durable preference / pitfall |
| `/j-retro` | Eng manager | End of sprint lookback |
| `/j-careful` | Safety | Destructive or irreversible actions |
| `/j-sprint` | Pipeline | Full think → plan → build → review → test → ship |

Subagents (isolated context): `j-explorer`, `j-architect`, `j-reviewer`, `j-security`, `j-investigator`, `j-qa`.

Prefer `bin/jstack-snapshot` and `bin/jstack-diff-summary` over pasting raw command output into the conversation.
<!-- j-stack:end -->
