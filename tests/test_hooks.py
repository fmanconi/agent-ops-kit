"""Unit tests for agent-ops-kit hooks and bootstrap CLI."""
from __future__ import annotations

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "hooks"))
sys.path.insert(0, str(ROOT / "scripts"))

import bootstrap  # noqa: E402
import check_secrets  # noqa: E402
import guard_pretool  # noqa: E402
import sync_stato  # noqa: E402


class GuardPretoolTests(unittest.TestCase):
    def setUp(self) -> None:
        self._old_env = os.environ.get("AGENT_OPS_PROTECTED_PATHS")
        os.environ["AGENT_OPS_PROTECTED_PATHS"] = "shared-drive,secrets"

    def tearDown(self) -> None:
        if self._old_env is None:
            os.environ.pop("AGENT_OPS_PROTECTED_PATHS", None)
        else:
            os.environ["AGENT_OPS_PROTECTED_PATHS"] = self._old_env

    def test_blocks_write_to_protected_dir(self) -> None:
        payload = {"tool_name": "Write", "tool_input": {"file_path": "/work/shared-drive/note.txt"}, "cwd": "/work"}
        self.assertIsNotNone(guard_pretool.evaluate_payload(payload))

    def test_blocks_shell_delete_in_protected_dir(self) -> None:
        payload = {"tool_name": "Bash", "tool_input": {"command": "rm /work/shared-drive/report.pdf"}, "cwd": "/work"}
        self.assertIsNotNone(guard_pretool.evaluate_payload(payload))

    def test_allows_read_in_protected_dir(self) -> None:
        payload = {"tool_name": "Bash", "tool_input": {"command": "cat /work/shared-drive/readme.txt"}, "cwd": "/work"}
        self.assertIsNone(guard_pretool.evaluate_payload(payload))

    def test_blocks_no_verify_commit(self) -> None:
        for cmd in (
            "git commit --no-verify -m 'skip'",
            "git commit -am 'skip' -n",
            "git -c core.hooksPath=/dev/null commit -m 'x'",
        ):
            payload = {"tool_name": "Bash", "tool_input": {"command": cmd}, "cwd": "/work"}
            self.assertIsNotNone(guard_pretool.evaluate_payload(payload), msg=cmd)

    def test_blocks_editing_existing_linter_config_but_allows_new(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            cfg = Path(tmp) / ".eslintrc.json"
            # New file allowed
            p_new = {"tool_name": "Write", "tool_input": {"file_path": str(cfg)}, "cwd": tmp}
            self.assertIsNone(guard_pretool.evaluate_payload(p_new))
            # Existing file blocked
            cfg.write_text("{}", encoding="utf-8")
            p_edit = {"tool_name": "Edit", "tool_input": {"file_path": str(cfg)}, "cwd": tmp}
            self.assertIsNotNone(guard_pretool.evaluate_payload(p_edit))


class SecretScannerTests(unittest.TestCase):
    def test_flags_env_and_key_patterns(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            (t / ".env").write_text("TOKEN=123\n", encoding="utf-8")
            (t / ".env.example").write_text("TOKEN=replace-me\n", encoding="utf-8")
            fake_key = "sk-" + "ant-api03-" + "1234567890abcdefghij"
            (t / "leak.py").write_text(f"KEY = '{fake_key}'\n", encoding="utf-8")
            findings = check_secrets.scan_workspace(t)
            self.assertTrue(any(".env" in f and ".env.example" not in f for f in findings))
            self.assertTrue(any("leak.py" in f for f in findings))


class SyncStatusAndBootstrapTests(unittest.TestCase):
    def test_bootstrap_creates_templates_and_skills_non_destructively(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            ws = Path(tmp)
            (ws / "AGENTS.md").write_text("CUSTOM AGENTS\n", encoding="utf-8")
            bootstrap.install_kit(ws, harnesses=["claude", "codex"], mode="copy")
            self.assertEqual((ws / "AGENTS.md").read_text(encoding="utf-8"), "CUSTOM AGENTS\n")
            self.assertTrue((ws / "OBJECTIVES.md").exists())
            self.assertTrue((ws / ".claude" / "skills" / "verification-loop" / "SKILL.md").exists())
            self.assertTrue((ws / ".codex" / "skills" / "grill-me" / "SKILL.md").exists())

    def test_sync_stato_detects_git_repo_and_missing_cards(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            ws = Path(tmp)
            repo = ws / "sample-repo"
            repo.mkdir()
            (ws / "no-card-dir").mkdir()
            subprocess.run(["git", "init", "-b", "main", str(repo)], check=True, capture_output=True)
            subprocess.run(["git", "-C", str(repo), "config", "user.email", "test@example.com"], check=True)
            subprocess.run(["git", "-C", str(repo), "config", "user.name", "Tester"], check=True)
            (repo / "README.md").write_text("# Sample\n", encoding="utf-8")
            subprocess.run(["git", "-C", str(repo), "add", "README.md"], check=True)
            subprocess.run(["git", "-C", str(repo), "commit", "-m", "init"], check=True, capture_output=True)

            repos = [sync_stato.inspect_repo(r, ws) for r in sync_stato.find_git_repos(ws)]
            missing = sync_stato.find_missing_cards(ws)
            md = sync_stato.render_status_md(ws, repos, missing)
            self.assertIn("`sample-repo`", md)
            self.assertIn("`no-card-dir/`", md)

            cli = subprocess.run(
                [sys.executable, str(ROOT / "hooks" / "sync_stato.py"), str(ws), "--out", "-"],
                capture_output=True,
                text=True,
                check=True,
            )
            self.assertIn("`sample-repo`", cli.stdout)


if __name__ == "__main__":
    unittest.main()
