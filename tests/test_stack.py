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


if __name__ == "__main__":
    unittest.main()
