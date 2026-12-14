"""Tests for generating local AGENTS.md from hub rules + PROJECT.md (Issue #74 / T3)."""

import argparse
import hashlib
import json
import os
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import sys

SCRIPTS_DIR = Path(__file__).resolve().parent.parent / ".agents" / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from ai_core.attach import cmd_attach, _build_project_agents_md, _compute_fingerprint
from ai_core.sync import cmd_pull
from ai_core.doctor import check_agents_md_fingerprint


def _clean_git_env() -> dict:
    return {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}


def _init_git_repo(path: Path) -> None:
    env = _clean_git_env()
    subprocess.run(["git", "init"], cwd=path, env=env, check=True, capture_output=True)
    subprocess.run(["git", "config", "user.email", "test@example.com"], cwd=path, env=env, check=True, capture_output=True)
    subprocess.run(["git", "config", "user.name", "Test User"], cwd=path, env=env, check=True, capture_output=True)


class TestProjectAgentsGeneration(unittest.TestCase):
    def test_attach_with_project_md_combines_hub_and_project_and_records_fingerprint(self) -> None:
        with tempfile.TemporaryDirectory() as tmp, patch.dict(os.environ, _clean_git_env(), clear=True):
            target = Path(tmp)
            _init_git_repo(target)
            project_md = target / "PROJECT.md"
            project_content = "# PROJECT.md\n\n## 1. Project\nMy sample project.\n"
            project_md.write_text(project_content, encoding="utf-8")
            subprocess.run(["git", "add", "PROJECT.md"], cwd=target, env=_clean_git_env(), check=True, capture_output=True)
            subprocess.run(["git", "commit", "-m", "init"], cwd=target, env=_clean_git_env(), check=True, capture_output=True)

            args = argparse.Namespace(
                target=str(target),
                mode="copy",
                profile="minimal",
                force=False,
                allow_non_git=False,
                no_hook=False,
            )
            cmd_attach(args)

            agents_md = target / "AGENTS.md"
            self.assertTrue(agents_md.exists())
            content = agents_md.read_text(encoding="utf-8")
            self.assertIn("My sample project.", content)
            self.assertIn("Absolute SSOT & Immutable Assistant Adapters", content)

            # No .claude/ path created (AC7)
            self.assertFalse((target / ".claude").exists())

            # Fingerprint recorded in .agents/.core-state.json (R3)
            state = json.loads((target / ".agents" / ".core-state.json").read_text(encoding="utf-8"))
            self.assertEqual(state.get("agents_md_fingerprint"), _compute_fingerprint(content))

            # git status stays clean (AC1)
            status = subprocess.run(
                ["git", "status", "--porcelain"], cwd=target, env=_clean_git_env(), check=True, capture_output=True, text=True
            )
            self.assertEqual(status.stdout.strip(), "")

    def test_sync_preserves_hand_edited_agents_md(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp)
            _init_git_repo(target)
            (target / "PROJECT.md").write_text("# PROJECT.md\n\nInitial\n", encoding="utf-8")

            cmd_attach(
                argparse.Namespace(
                    target=str(target),
                    mode="copy",
                    profile="minimal",
                    force=False,
                    allow_non_git=False,
                    no_hook=True,
                )
            )

            agents_md = target / "AGENTS.md"
            hand_edited = "# Hand-edited AGENTS.md\nCustom local rule.\n"
            agents_md.write_text(hand_edited, encoding="utf-8")

            # Update PROJECT.md and run sync (cmd_pull)
            (target / "PROJECT.md").write_text("# PROJECT.md\n\nUpdated\n", encoding="utf-8")
            cmd_pull(
                argparse.Namespace(
                    target=str(target),
                    mode="copy",
                    profile="minimal",
                    git_pull=False,
                    all=False,
                )
            )

            # Hand-edited AGENTS.md must remain untouched (AC2)
            self.assertEqual(agents_md.read_text(encoding="utf-8"), hand_edited)
            self.assertFalse((target / ".claude").exists())

            # Doctor should warn about fingerprint mismatch (R3)
            warnings = check_agents_md_fingerprint(target)
            self.assertTrue(any(level == "WARN" and "hand-edited" in msg.lower() for level, _, msg in warnings))

    def test_attach_and_sync_are_idempotent(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp)
            _init_git_repo(target)
            (target / "PROJECT.md").write_text("# PROJECT.md\n\nStable\n", encoding="utf-8")

            args = argparse.Namespace(
                target=str(target),
                mode="copy",
                profile="minimal",
                force=False,
                allow_non_git=False,
                no_hook=True,
            )
            cmd_attach(args)
            first_content = (target / "AGENTS.md").read_text(encoding="utf-8")

            cmd_pull(
                argparse.Namespace(
                    target=str(target),
                    mode="copy",
                    profile="minimal",
                    git_pull=False,
                    all=False,
                )
            )
            second_content = (target / "AGENTS.md").read_text(encoding="utf-8")
            self.assertEqual(first_content, second_content)

    def test_pre_commit_regenerates_agents_md_when_project_md_staged(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp)
            _init_git_repo(target)
            (target / "PROJECT.md").write_text("# PROJECT.md\n\nInitial\n", encoding="utf-8")

            cmd_attach(
                argparse.Namespace(
                    target=str(target),
                    mode="copy",
                    profile="minimal",
                    force=False,
                    allow_non_git=False,
                    no_hook=False,
                )
            )

            (target / "PROJECT.md").write_text("# PROJECT.md\n\nUpdated via commit\n", encoding="utf-8")
            clean_env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
            subprocess.run(["git", "add", "PROJECT.md"], cwd=target, env=clean_env, check=True, capture_output=True)
            hook_res = subprocess.run([str(target / ".agents/hooks/prevent-ai-ip-leak")], cwd=target, env=clean_env, capture_output=True, text=True)
            self.assertEqual(hook_res.returncode, 0, msg=hook_res.stderr or hook_res.stdout)

            agents_text = (target / "AGENTS.md").read_text(encoding="utf-8")
            self.assertIn("Updated via commit", agents_text)
            state = json.loads((target / ".agents/.core-state.json").read_text(encoding="utf-8"))
            self.assertEqual(
                state.get("agents_md_fingerprint"),
                hashlib.sha256(agents_text.encode("utf-8")).hexdigest(),
            )

    def test_pre_commit_preserves_hand_edited_agents_md(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp)
            _init_git_repo(target)
            (target / "PROJECT.md").write_text("# PROJECT.md\n\nInitial\n", encoding="utf-8")

            cmd_attach(
                argparse.Namespace(
                    target=str(target),
                    mode="copy",
                    profile="minimal",
                    force=False,
                    allow_non_git=False,
                    no_hook=False,
                )
            )

            hand_edited = "# Hand-edited AGENTS.md\nCustom local rule.\n"
            (target / "AGENTS.md").write_text(hand_edited, encoding="utf-8")
            (target / "PROJECT.md").write_text("# PROJECT.md\n\nUpdated\n", encoding="utf-8")
            clean_env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
            subprocess.run(["git", "add", "PROJECT.md"], cwd=target, env=clean_env, check=True, capture_output=True)
            hook_res = subprocess.run([str(target / ".agents/hooks/prevent-ai-ip-leak")], cwd=target, env=clean_env, capture_output=True, text=True)
            self.assertEqual(hook_res.returncode, 0, msg=hook_res.stderr or hook_res.stdout)
            self.assertEqual((target / "AGENTS.md").read_text(encoding="utf-8"), hand_edited)

    def test_pre_commit_preserves_agents_md_when_fingerprint_missing(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp)
            _init_git_repo(target)
            (target / "PROJECT.md").write_text("# PROJECT.md\n\nInitial\n", encoding="utf-8")

            cmd_attach(
                argparse.Namespace(
                    target=str(target),
                    mode="copy",
                    profile="minimal",
                    force=False,
                    allow_non_git=False,
                    no_hook=False,
                )
            )

            existing = "# Existing AGENTS.md without fingerprint\n"
            (target / "AGENTS.md").write_text(existing, encoding="utf-8")
            state_path = target / ".agents/.core-state.json"
            state = json.loads(state_path.read_text(encoding="utf-8"))
            state.pop("agents_md_fingerprint", None)
            state_path.write_text(json.dumps(state, indent=2) + "\n", encoding="utf-8")

            (target / "PROJECT.md").write_text("# PROJECT.md\n\nUpdated\n", encoding="utf-8")
            clean_env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
            subprocess.run(["git", "add", "PROJECT.md"], cwd=target, env=clean_env, check=True, capture_output=True)
            hook_res = subprocess.run([str(target / ".agents/hooks/prevent-ai-ip-leak")], cwd=target, env=clean_env, capture_output=True, text=True)
            self.assertEqual(hook_res.returncode, 0, msg=hook_res.stderr or hook_res.stdout)
            self.assertEqual((target / "AGENTS.md").read_text(encoding="utf-8"), existing)


if __name__ == "__main__":
    unittest.main()
