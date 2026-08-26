#!/usr/bin/env python3
"""Validate j-stack skills, subagents, and catalog consistency."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


class Error(Exception):
    pass


def parse_frontmatter(text: str) -> tuple[dict, str]:
    if not text.startswith("---\n"):
        raise Error("missing YAML frontmatter")
    rest = text[4:]
    end = rest.find("\n---\n")
    if end < 0:
        # allow file ending with ---\n
        if rest.endswith("\n---"):
            fm, body = rest[:-4], ""
        else:
            raise Error("unclosed YAML frontmatter")
    else:
        fm, body = rest[:end], rest[end + 5 :]
    data: dict[str, str] = {}
    key = None
    buf: list[str] = []
    for line in fm.splitlines():
        if not line.strip() or line.strip().startswith("#"):
            continue
        if line.startswith("  ") and key:
            buf.append(line.strip())
            continue
        if ":" not in line:
            raise Error(f"invalid frontmatter line: {line!r}")
        if key is not None:
            data[key] = " ".join(buf).strip().strip('"').strip("'")
        key, val = line.split(":", 1)
        key = key.strip()
        val = val.strip()
        buf = [val] if val else []
    if key is not None:
        data[key] = " ".join(buf).strip().strip('"').strip("'")
    return data, body


def check_name(name: str, folder: str) -> None:
    if not NAME_RE.fullmatch(name):
        raise Error(f"invalid name {name!r}")
    if len(name) > 64:
        raise Error(f"name longer than 64 chars: {name}")
    if name != folder:
        raise Error(f"name {name!r} does not match folder {folder!r}")


ROUTING_HINTS = (
    "use when",
    "use for",
    "use after",
    "use before",
    "use at ",
    "use to ",
    "invoke",
    "trigger",
)


def check_description(desc: str) -> None:
    if not desc:
        raise Error("empty description")
    if len(desc) > 1024:
        raise Error(f"description is {len(desc)} chars (max 1024)")
    lowered = desc.lower()
    if not any(hint in lowered for hint in ROUTING_HINTS):
        raise Error("description must say when to use the specialist")


def validate_skill(path: Path) -> dict:
    skill_md = path / "SKILL.md"
    if not skill_md.is_file():
        raise Error(f"missing SKILL.md in {path}")
    text = skill_md.read_text(encoding="utf-8")
    lines = text.splitlines()
    if len(lines) > 500:
        raise Error(f"{path.name} SKILL.md has {len(lines)} lines (max 500)")
    fm, body = parse_frontmatter(text)
    check_name(fm.get("name", ""), path.name)
    check_description(fm.get("description", ""))
    if "When not to use" not in body and "When NOT to use" not in body:
        raise Error(f"{path.name} must include a 'When not to use' section")
    return fm


def validate_agent(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    fm, body = parse_frontmatter(text)
    name = fm.get("name") or path.stem
    check_name(name, path.stem)
    check_description(fm.get("description", ""))
    if "readonly" in fm and fm["readonly"] not in {"true", "false"}:
        raise Error(f"{path.name} readonly must be true or false")
    if len(body.strip()) < 40:
        raise Error(f"{path.name} body is too short")
    return fm


def main() -> int:
    errors: list[str] = []
    catalog = json.loads((ROOT / "catalog.json").read_text())
    skill_ids = {s["id"] for s in catalog["skills"]}
    agent_ids = {s["id"] for s in catalog["subagents"]}

    skills_root = ROOT / ".agents" / "skills"
    found_skills = []
    for folder in sorted(p for p in skills_root.iterdir() if p.is_dir()):
        try:
            fm = validate_skill(folder)
            found_skills.append(fm["name"])
            if fm["name"] not in skill_ids:
                raise Error(f"skill {fm['name']} missing from catalog.json")
        except Error as exc:
            errors.append(f"skill {folder.name}: {exc}")

    missing = skill_ids - set(found_skills)
    if missing:
        errors.append(f"catalog skills with no folder: {sorted(missing)}")

    agents_root = ROOT / ".cursor" / "agents"
    found_agents = []
    for path in sorted(agents_root.glob("*.md")):
        try:
            fm = validate_agent(path)
            found_agents.append(fm["name"])
            if fm["name"] not in agent_ids:
                raise Error(f"subagent {fm['name']} missing from catalog.json")
        except Error as exc:
            errors.append(f"agent {path.name}: {exc}")

    missing_agents = agent_ids - set(found_agents)
    if missing_agents:
        errors.append(f"catalog subagents with no file: {sorted(missing_agents)}")

    claude_root = ROOT / ".claude" / "agents"
    for agent_id in sorted(agent_ids):
        path = claude_root / f"{agent_id}.md"
        if not path.is_file():
            errors.append(f"missing Claude agent {path.relative_to(ROOT)}")
            continue
        try:
            fm = validate_agent(path)
            if "tools" not in fm:
                errors.append(f"Claude agent {agent_id} needs a tools allowlist")
        except Error as exc:
            errors.append(f"claude agent {path.name}: {exc}")

    plugin = ROOT / ".claude-plugin" / "plugin.json"
    marketplace = ROOT / ".claude-plugin" / "marketplace.json"
    if not plugin.is_file():
        errors.append("missing .claude-plugin/plugin.json")
    else:
        try:
            manifest = json.loads(plugin.read_text())
            if manifest.get("name") != "j-stack":
                errors.append("plugin.json name must be j-stack")
            if "./.agents/skills/" not in str(manifest.get("skills", "")):
                errors.append("plugin.json must point skills at ./.agents/skills/")
        except json.JSONDecodeError as exc:
            errors.append(f"plugin.json is invalid JSON: {exc}")
    if not marketplace.is_file():
        errors.append("missing .claude-plugin/marketplace.json")

    ui_index = ROOT / "ui" / "index.html"
    if not ui_index.is_file():
        errors.append("missing ui/index.html")
    else:
        html = ui_index.read_text(encoding="utf-8")
        for needle in (
            "apple-mobile-web-app-capable",
            "manifest.webmanifest",
            "apple-touch-icon",
        ):
            if needle not in html:
                errors.append(f"ui/index.html missing iOS PWA hint {needle!r}")
    if not (ROOT / "ui" / "manifest.webmanifest").is_file():
        errors.append("missing ui/manifest.webmanifest")
    if not (ROOT / "ui" / "apple-touch-icon.png").is_file():
        errors.append("missing ui/apple-touch-icon.png")
    ios_doc = ROOT / "docs" / "IOS.md"
    if not ios_doc.is_file():
        errors.append("missing docs/IOS.md")

    rule = ROOT / ".cursor" / "rules" / "j-stack.mdc"
    if not rule.is_file():
        errors.append("missing .cursor/rules/j-stack.mdc")
    else:
        rule_text = rule.read_text()
        for skill_id in sorted(skill_ids):
            if skill_id not in rule_text:
                errors.append(f"dispatcher rule does not mention {skill_id}")

    if errors:
        print("j-stack validation FAILED:")
        for err in errors:
            print(f"  - {err}")
        return 1

    print(
        f"j-stack OK: {len(found_skills)} skills, {len(found_agents)} subagents, "
        f"catalog v{catalog.get('version', '?')}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
