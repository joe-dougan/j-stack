#!/usr/bin/env python3
"""Tests for j-stack validation, snapshot, and setup dry-run."""
from __future__ import annotations

import os
import stat
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VALIDATE = ROOT / "scripts" / "validate-stack.py"
SNAPSHOT = ROOT / "bin" / "jstack-snapshot"
SETUP = ROOT / "setup"


def run(cmd: list[str], **kwargs) -> subprocess.CompletedProcess:
    return subprocess.run(
        cmd,
        cwd=ROOT,
        text=True,
        capture_output=True,
        **kwargs,
    )


class ValidateStackTests(unittest.TestCase):
    def test_repo_validates(self) -> None:
        proc = run([sys.executable, str(VALIDATE)])
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        self.assertIn("j-stack OK", proc.stdout)

    def test_rejects_skill_without_negative_routing(self) -> None:
        sys.path.insert(0, str(ROOT / "scripts"))
        import importlib.util

        spec = importlib.util.spec_from_file_location("validate_stack", VALIDATE)
        mod = importlib.util.module_from_spec(spec)
        assert spec.loader
        spec.loader.exec_module(mod)

        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / "j-demo"
            folder.mkdir()
            (folder / "SKILL.md").write_text(
                "---\n"
                "name: j-demo\n"
                "description: Use when demoing validation failure paths in unit tests.\n"
                "---\n\n"
                "# Demo\n\nDo the thing.\n",
                encoding="utf-8",
            )
            with self.assertRaises(mod.Error):
                mod.validate_skill(folder)

    def test_description_length_limit(self) -> None:
        sys.path.insert(0, str(ROOT / "scripts"))
        import importlib.util

        spec = importlib.util.spec_from_file_location("validate_stack", VALIDATE)
        mod = importlib.util.module_from_spec(spec)
        assert spec.loader
        spec.loader.exec_module(mod)
        with self.assertRaises(mod.Error):
            mod.check_description("use when " + ("x" * 1020))


class SnapshotTests(unittest.TestCase):
    def test_snapshot_writes_cache(self) -> None:
        proc = run(["bash", str(SNAPSHOT), str(ROOT)])
        self.assertEqual(proc.returncode, 0, proc.stderr)
        cached = ROOT / ".jstack" / "cache" / "snapshot.txt"
        self.assertTrue(cached.is_file())
        text = cached.read_text()
        self.assertIn("j-stack snapshot", text)
        self.assertIn("stack:", text)
        self.assertIn("j-stack", text)


class SetupTests(unittest.TestCase):
    def test_setup_is_executable(self) -> None:
        mode = SETUP.stat().st_mode
        self.assertTrue(mode & stat.S_IXUSR)

    def test_dry_run_mentions_skills(self) -> None:
        proc = run(["bash", str(SETUP), "--host", "cursor", "--dry-run"])
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertIn("j-office-hours", proc.stdout + proc.stderr)
        self.assertIn("DRY:", proc.stdout)

    def test_project_bootstrap_dry_run(self) -> None:
        proc = run(
            ["bash", str(SETUP), "--host", "cursor", "--dry-run", "--project", str(ROOT)]
        )
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertIn("Bootstrapping project routing", proc.stdout)


class CatalogTests(unittest.TestCase):
    def test_catalog_skill_folders_exist(self) -> None:
        import json

        catalog = json.loads((ROOT / "catalog.json").read_text())
        for skill in catalog["skills"]:
            path = ROOT / ".agents" / "skills" / skill["id"] / "SKILL.md"
            self.assertTrue(path.is_file(), skill["id"])
        for agent in catalog["subagents"]:
            path = ROOT / ".cursor" / "agents" / f"{agent['id']}.md"
            self.assertTrue(path.is_file(), agent["id"])
            claude = ROOT / ".claude" / "agents" / f"{agent['id']}.md"
            self.assertTrue(claude.is_file(), f"claude {agent['id']}")


class ClaudePluginTests(unittest.TestCase):
    def test_plugin_manifest(self) -> None:
        import json

        manifest = json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text())
        self.assertEqual(manifest["name"], "j-stack")
        self.assertIn(".agents/skills", manifest["skills"])
        self.assertEqual(len(manifest["agents"]), 6)

    def test_claude_setup_dry_run(self) -> None:
        proc = run(["bash", str(SETUP), "--host", "claude", "--dry-run"])
        self.assertEqual(proc.returncode, 0, proc.stderr)
        combined = proc.stdout + proc.stderr
        self.assertIn("j-office-hours", combined)
        self.assertIn(".claude/skills", combined)

    def test_claude_project_bootstrap(self) -> None:
        with tempfile.TemporaryDirectory() as home, tempfile.TemporaryDirectory() as proj:
            env = {**os.environ, "HOME": home}
            proc = run(
                ["bash", str(SETUP), "--host", "claude", "--project", proj],
                env=env,
            )
            self.assertEqual(proc.returncode, 0, proc.stderr)
            dest = Path(proj)
            self.assertTrue((dest / "CLAUDE.md").is_file())
            self.assertTrue((dest / "AGENTS.md").is_file())
            self.assertTrue((dest / ".claude" / "skills" / "j-office-hours" / "SKILL.md").is_file())
            self.assertTrue((dest / ".claude" / "agents" / "j-reviewer.md").is_file())
            self.assertIn("/j-office-hours", (dest / "CLAUDE.md").read_text())
            self.assertTrue((Path(home) / ".claude" / "skills" / "j-office-hours" / "SKILL.md").is_file())


class DashboardTests(unittest.TestCase):
    def test_catalog_endpoint(self) -> None:
        import threading
        from http.client import HTTPConnection

        sys.path.insert(0, str(ROOT / "ui"))
        import server as ui_server

        httpd = ui_server.ThreadingHTTPServer(("127.0.0.1", 0), ui_server.Handler)
        port = httpd.server_address[1]
        thread = threading.Thread(target=httpd.serve_forever, daemon=True)
        thread.start()
        try:
            conn = HTTPConnection("127.0.0.1", port, timeout=5)
            conn.request("GET", "/api/catalog")
            res = conn.getresponse()
            body = res.read().decode()
            self.assertEqual(res.status, 200, body)
            self.assertIn("j-office-hours", body)
            conn.request("GET", "/")
            home = conn.getresponse()
            html = home.read().decode()
            self.assertEqual(home.status, 200)
            self.assertIn("j-stack", html)
            conn.request("GET", "/api/skill/j-office-hours")
            skill = conn.getresponse()
            self.assertEqual(skill.status, 200)
            self.assertIn("When not to use", skill.read().decode())
        finally:
            httpd.shutdown()
            httpd.server_close()


if __name__ == "__main__":
    unittest.main()
