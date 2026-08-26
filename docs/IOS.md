# iOS

**Yes — on an iPhone you run the specialists through Cursor for iOS.** There is no native App Store j-stack app, and Claude Code’s CLI does not run on iPhone.

The local dashboard can sit on the home screen as a Safari web app so you can pick a teammate and Share the dispatch into Cursor.

## 1. Specialists: Cursor for iOS (this is the real product)

Cursor’s iPhone/iPad app launches **cloud agents** against a GitHub repo. Skills, slash commands, and the dispatcher in this repo work the same as on desktop.

1. Install [Cursor](https://apps.apple.com/app/cursor/id6767085653) (iOS / iPadOS 26+; paid Cursor plan).
2. Open this repo, or any project where you ran `./setup --project`.
3. Start a cloud agent.
4. Type `/j-chief` if you only want to talk to one operator, or `/j-office-hours` (or describe the work — the thin dispatcher still routes).

Cloud agents read `.agents/skills/`, `.cursor/rules/j-stack.mdc`, and `.cursor/agents/` from the repo. You do not install Python or `bin/jstack-ui` on the phone.

**Claude on iPhone** is the Claude chat app, not Claude Code. It will not load `.claude-plugin/` or `~/.claude/skills/`. Use Cursor iOS, or [cursor.com/agents](https://cursor.com/agents) in Safari.

## 2. Team roster: Safari / home screen

The Grok Bot–style dashboard is a local web app. On a Mac or Linux box on the same Wi-Fi:

```bash
bin/jstack-ui --lan
```

That binds `0.0.0.0` (not just localhost) and prints a LAN URL such as `http://192.168.1.20:8765/`. Open it in **Safari** (Chrome on iOS cannot Add to Home Screen the same way).

Then:

- **Share dispatch** — iOS uses the Share sheet so you can hand the prompt to Cursor.
- **Add to Home Screen** — Share → Add to Home Screen. The roster opens full-screen like an app.
- If Share and clipboard both fail (plain HTTP on a LAN IP is not a “secure context”), long-press the fallback sheet and Copy.

`--lan` serves the playbooks and catalog on your network. It does not expose git internals or credentials. Still: only use it on a network you trust, and stop the server when you are done.

Loopback only (default, not reachable from the phone):

```bash
bin/jstack-ui
# http://127.0.0.1:8765/
```

## 3. What will not run on iOS

| Thing | Why |
|-------|-----|
| Native j-stack App Store app | Not a product. Cursor already hosts the agents. |
| `./setup`, `bin/jstack-validate`, Claude Code CLI | Need a shell on Mac/Linux. |
| Claude iOS as a plugin host | Chat app, not Claude Code. |
| USB iOS simulator / device bridge | gstack-style tooling; out of scope here. |
| Clipboard on `http://192.168.x.x` | Safari requires HTTPS or localhost. Use Share or the fallback sheet. |

## 4. Typical phone loop

1. Think on the phone: pick Partner / Reviewer / QA in the dashboard PWA.
2. Share the dispatch into **Cursor**.
3. The cloud agent loads **one** `SKILL.md`. Everyone else stays idle.
