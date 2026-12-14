"""Failing-first tests for Issues #75, #76, #81, #82, and #83."""

import json
import os
import subprocess
import sys
import tempfile
import time
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest.mock import patch

SCRIPTS_DIR = Path(__file__).resolve().parent.parent / ".agents" / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from ai_core.conform import (
    audit_context,
    conform_repo,
    migrate_agents_to_project,
    undo_conform,
)
from ai_core.doctor import check_active_worktrees, check_context_dir


def _clean_git_env() -> dict:
    return {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}


def _init_git_repo(path: Path) -> None:
    env = _clean_git_env()
    subprocess.run(["git", "init"], cwd=path, env=env, check=True, capture_output=True)
    subprocess.run(["git", "config", "user.email", "test@example.com"], cwd=path, env=env, check=True, capture_output=True)
    subprocess.run(["git", "config", "user.name", "Test User"], cwd=path, env=env, check=True, capture_output=True)


class TestIssue75MigrateAgentsToProject(unittest.TestCase):
    def test_migrate_creates_backup_separates_content_flags_conflicts_and_waits_approval(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp)
            agents_md = target / "AGENTS.md"
            agents_md.write_text(
                "# AGENTS.md\n\n"
                "> **Single Source of Truth (SSOT)**\n\n"
                "## 1. Project\nMy custom app.\n\n"
                "## 4. Commands\nnpm test\n",
                encoding="utf-8",
            )
            # Pre-existing PROJECT.md triggers conflict flag
            (target / "PROJECT.md").write_text("# PROJECT.md\n\n## 1. Project\nOld.\n", encoding="utf-8")

            # Declined approval should not overwrite PROJECT.md, but should create backup
            res_declined = migrate_agents_to_project(target, approve=False)
            self.assertTrue(res_declined["backup_path"].exists())
            self.assertTrue(len(res_declined["conflicts"]) > 0)
            self.assertIn("My custom app.", res_declined["preview"])
            self.assertNotIn("Single Source of Truth (SSOT)", res_declined["preview"])
            self.assertFalse(res_declined["written"])
            self.assertIn("Old.", (target / "PROJECT.md").read_text(encoding="utf-8"))

            # Approved should write PROJECT.md
            res_approved = migrate_agents_to_project(target, approve=True)
            self.assertTrue(res_approved["written"])
            self.assertIn("My custom app.", (target / "PROJECT.md").read_text(encoding="utf-8"))


class TestIssue76ContextManageAndDoctor(unittest.TestCase):
    def test_context_manage_skill_exists(self) -> None:
        skill = Path(__file__).resolve().parent.parent / ".agents" / "skills" / "context-manage" / "SKILL.md"
        self.assertTrue(skill.exists(), "context-manage SKILL.md must exist")

    def test_doctor_checks_missing_headers_unindexed_and_stale_active_topics(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp)
            ctx = target / ".agents" / "context"
            ctx.mkdir(parents=True)
            (ctx / "README.md").write_text("# Context Index\n\n- [valid-topic.md](./valid-topic.md)\n", encoding="utf-8")
            (ctx / "environment.md").write_text("# Environment\n", encoding="utf-8")
            (ctx / "handoff.md").write_text("# Handoff\n", encoding="utf-8")

            old_date = (datetime.now(timezone.utc) - timedelta(days=45)).strftime("%Y-%m-%d")
            (ctx / "valid-topic.md").write_text(
                f"---\nstatus: active\ncreated: {old_date}\ntool: antigravity\npromote-to: docs/adr/\n---\n\nOld active topic.\n",
                encoding="utf-8",
            )
            (ctx / "unindexed-no-header.md").write_text("No frontmatter here.\n", encoding="utf-8")

            findings = check_context_dir(target)
            messages = "\n".join(msg for _, _, msg in findings)
            self.assertIn("missing header", messages.lower())
            self.assertIn("outside index", messages.lower())
            self.assertIn("30 days", messages.lower())


class TestIssues81To83RepoConform(unittest.TestCase):
    def test_repo_conform_skill_exists(self) -> None:
        skill = Path(__file__).resolve().parent.parent / ".agents" / "skills" / "repo-conform" / "SKILL.md"
        self.assertTrue(skill.exists(), "repo-conform SKILL.md must exist")

    def test_report_mode_changes_nothing(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp)
            _init_git_repo(target)
            (target / "README.md").write_text("# Repo\n", encoding="utf-8")
            subprocess.run(["git", "add", "README.md"], cwd=target, env=_clean_git_env(), check=True, capture_output=True)
            subprocess.run(["git", "commit", "-m", "init"], cwd=target, env=_clean_git_env(), check=True, capture_output=True)

            ctx = target / ".agents" / "context"
            ctx.mkdir(parents=True)
            (ctx / "notes.md").write_text("Some notes.\n", encoding="utf-8")

            report = conform_repo(target, execute=False)
            self.assertFalse(report["executed"])
            self.assertIn("Conform Report", report["report_markdown"])
            self.assertFalse((target / ".agents" / "context" / "conform").exists())
            self.assertTrue((ctx / "notes.md").exists())

    def test_skip_rules_24h_active_and_handoff(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp)
            ctx = target / ".agents" / "context"
            ctx.mkdir(parents=True)
            (ctx / "handoff.md").write_text("Working on [cited.md](./cited.md)\n", encoding="utf-8")
            (ctx / "cited.md").write_text("Cited in handoff.\n", encoding="utf-8")
            (ctx / "active.md").write_text("---\nstatus: active\ncreated: 2026-01-01\ntool: codex\npromote-to: none\n---\nActive.\n", encoding="utf-8")
            (ctx / "recent.md").write_text("Recent.\n", encoding="utf-8")

            # Make cited.md and active.md older than 24h so only their own rules skip them
            old_ts = time.time() - (48 * 3600)
            os.utime(ctx / "cited.md", (old_ts, old_ts))
            os.utime(ctx / "active.md", (old_ts, old_ts))

            audit = audit_context(target)
            skipped_names = {Path(item["path"]).name: item["skip_reason"] for item in audit["skipped"]}
            self.assertIn("cited.md", skipped_names)
            self.assertIn("active.md", skipped_names)
            self.assertIn("recent.md", skipped_names)

    def test_execute_moves_rewrites_links_and_supports_undo(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp)
            _init_git_repo(target)
            (target / "GUIDE.md").write_text("# Guide\n", encoding="utf-8")
            (target / "README.md").write_text("# Repo\nSee [Guide](./GUIDE.md).\n", encoding="utf-8")
            subprocess.run(["git", "add", "GUIDE.md", "README.md"], cwd=target, env=_clean_git_env(), check=True, capture_output=True)
            subprocess.run(["git", "commit", "-m", "init"], cwd=target, env=_clean_git_env(), check=True, capture_output=True)

            # Set mtime > 24h ago so it's not skipped
            old_ts = time.time() - (48 * 3600)
            os.utime(target / "GUIDE.md", (old_ts, old_ts))

            res = conform_repo(target, execute=True, approve_all=True)
            self.assertTrue(res["executed"])
            self.assertTrue((target / "docs" / "guide.md").exists())
            self.assertIn("docs/guide.md", (target / "README.md").read_text(encoding="utf-8"))
            self.assertTrue((target / "GUIDE.md").exists())  # notice at old path
            self.assertIn("Moved to", (target / "GUIDE.md").read_text(encoding="utf-8"))

            manifest_path = Path(res["undo_manifest"])
            self.assertTrue(manifest_path.exists())
            undo_conform(target, manifest_path)
            self.assertFalse((target / "docs" / "guide.md").exists())
            self.assertIn("./GUIDE.md", (target / "README.md").read_text(encoding="utf-8"))

    def test_worktree_detection_warns_in_doctor_and_conform(self) -> None:
        with tempfile.TemporaryDirectory() as tmp, patch.dict(os.environ, {"ORCA_WORKTREE": "worker-1"}):
            target = Path(tmp)
            findings = check_active_worktrees(target)
            self.assertTrue(any(status == "WARN" and "worktree" in msg.lower() for status, _, msg in findings))

    def test_execute_refuses_overwrite_and_requires_secret_confirmation_even_with_yes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp)
            _init_git_repo(target)
            (target / "docs").mkdir()
            (target / "docs" / "existing.md").write_text("Original destination\n", encoding="utf-8")
            (target / "EXISTING.md").write_text("New source\n", encoding="utf-8")
            (target / "SECRET.md").write_text("token = ghp_1234567890123456789012345\n", encoding="utf-8")
            old_ts = time.time() - (48 * 3600)
            os.utime(target / "EXISTING.md", (old_ts, old_ts))
            os.utime(target / "SECRET.md", (old_ts, old_ts))

            res = conform_repo(target, execute=True, approve_all=True, input_fn=lambda _: "n")
            self.assertEqual((target / "docs" / "existing.md").read_text(encoding="utf-8"), "Original destination\n")
            self.assertTrue(any("Refused to overwrite" in c for c in res["conflicts"]))
            self.assertFalse((target / "docs" / "secret.md").exists())

    def test_migrate_flags_hub_markers_and_preserves_existing_backup(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp)
            (target / "AGENTS.md.bak").write_text("ORIGINAL BACKUP\n", encoding="utf-8")
            (target / "AGENTS.md").write_text(
                "# AGENTS.md\n\n## Hub Section\nai-frontend-core internal\n\n## 1. Project\nApp.\n",
                encoding="utf-8",
            )
            res = migrate_agents_to_project(target, approve=True)
            self.assertEqual((target / "AGENTS.md.bak").read_text(encoding="utf-8"), "ORIGINAL BACKUP\n")
            self.assertTrue(any("hub marker" in c.lower() for c in res["conflicts"]))

    def test_commit_stages_only_touched_paths_not_unrelated_dirty_files(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp)
            _init_git_repo(target)
            (target / "GUIDE.md").write_text("# Guide\n", encoding="utf-8")
            old_ts = time.time() - (48 * 3600)
            os.utime(target / "GUIDE.md", (old_ts, old_ts))
            (target / "UNRELATED.txt").write_text("dirty secret or wip\n", encoding="utf-8")

            res = conform_repo(target, execute=True, approve_all=True)
            self.assertTrue(res["committed"])
            show = subprocess.run(
                ["git", "show", "--name-only", "--format=", "HEAD"],
                cwd=target,
                capture_output=True,
                text=True,
                check=True,
            )
            self.assertNotIn("UNRELATED.txt", show.stdout)
            self.assertTrue((target / "UNRELATED.txt").exists())

    def test_migrate_agents_to_project_scans_secrets_before_writing(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp)
            (target / "AGENTS.md").write_text(
                "# AGENTS.md\n\n## 1. Project\ntoken = ghp_1234567890123456789012345\n",
                encoding="utf-8",
            )
            res = migrate_agents_to_project(target, approve=True, input_fn=lambda _: "n")
            self.assertFalse(res["written"])
            self.assertFalse((target / "PROJECT.md").exists())
            self.assertTrue(any("security/hub-ip" in c.lower() for c in res["conflicts"]))

    def test_conform_warns_and_stops_on_active_worktrees_when_declined(self) -> None:
        with tempfile.TemporaryDirectory() as tmp, patch.dict(os.environ, {"ORCA_WORKTREE": "worker-1"}):
            target = Path(tmp)
            _init_git_repo(target)
            res = conform_repo(target, execute=True, approve_all=False, input_fn=lambda _: "n")
            self.assertFalse(res["executed"])
            self.assertEqual(res.get("aborted_reason"), "active_worktrees")
            self.assertTrue(res["worktree_warnings"])

    def test_conform_stops_before_commit_when_broken_links_exist(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp)
            _init_git_repo(target)
            (target / "README.md").write_text("# Root\n", encoding="utf-8")
            (target / "GUIDE.md").write_text("See [README](./README.md).\n", encoding="utf-8")
            old_ts = time.time() - (48 * 3600)
            os.utime(target / "GUIDE.md", (old_ts, old_ts))

            res = conform_repo(target, execute=True, approve_all=True)
            self.assertTrue(res["executed"])
            self.assertTrue(res["broken_links"])
            self.assertFalse(res["committed"])

    def test_untracked_context_file_commits(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp)
            _init_git_repo(target)
            ctx = target / ".agents" / "context"
            ctx.mkdir(parents=True)
            (ctx / "README.md").write_text("# Context Index\n", encoding="utf-8")
            subprocess.run(["git", "add", "."], cwd=target, env=_clean_git_env(), check=True, capture_output=True)
            subprocess.run(["git", "commit", "-m", "init"], cwd=target, env=_clean_git_env(), check=True, capture_output=True)

            unindexed = ctx / "unindexed-topic.md"
            unindexed.write_text("# Old Topic\n", encoding="utf-8")
            old_ts = time.time() - 48 * 3600
            os.utime(unindexed, (old_ts, old_ts))

            res = conform_repo(target, execute=True, approve_all=True)
            self.assertTrue(res["executed"])
            self.assertTrue(res["committed"])
            self.assertFalse(unindexed.exists())

    def test_dirty_working_tree_aborts_before_checkout(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp)
            _init_git_repo(target)
            (target / "README.md").write_text("See [Guide](./GUIDE.md).\n", encoding="utf-8")
            (target / "GUIDE.md").write_text("# Guide\n", encoding="utf-8")
            subprocess.run(["git", "add", "."], cwd=target, env=_clean_git_env(), check=True, capture_output=True)
            subprocess.run(["git", "commit", "-m", "init"], cwd=target, env=_clean_git_env(), check=True, capture_output=True)

            old_ts = time.time() - 48 * 3600
            os.utime(target / "GUIDE.md", (old_ts, old_ts))

            # Unrelated uncommitted edit in README.md
            (target / "README.md").write_text("See [Guide](./GUIDE.md).\nUnrelated edit.\n", encoding="utf-8")

            res = conform_repo(target, execute=True, approve_all=True)
            self.assertFalse(res["executed"])
            self.assertEqual(res.get("aborted_reason"), "dirty_working_tree")
            self.assertIn("README.md", res.get("dirty_paths", []))

    def test_pre_existing_broken_link_still_commits(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp)
            _init_git_repo(target)
            (target / "README.md").write_text("Broken [Missing](./does-not-exist.md).\n", encoding="utf-8")
            (target / "GUIDE.md").write_text("# Guide\n", encoding="utf-8")
            subprocess.run(["git", "add", "."], cwd=target, env=_clean_git_env(), check=True, capture_output=True)
            subprocess.run(["git", "commit", "-m", "init"], cwd=target, env=_clean_git_env(), check=True, capture_output=True)

            old_ts = time.time() - 48 * 3600
            os.utime(target / "GUIDE.md", (old_ts, old_ts))

            res = conform_repo(target, execute=True, approve_all=True)
            self.assertTrue(res["executed"])
            self.assertEqual(res["broken_links"], [])
            self.assertTrue(res["committed"])


if __name__ == "__main__":
    unittest.main()
