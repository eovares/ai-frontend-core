"""Failing-first tests for Issues #75, #76, #81, #82, and #83."""

import contextlib
import io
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

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = ROOT / ".agents" / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from ai_core.conform import (
    PROJECT_SECTIONS,
    audit_context,
    conform_repo,
    migrate_agents_to_project,
    undo_conform,
)
from ai_core.doctor import check_active_worktrees, check_context_dir


def _clean_git_env() -> dict:
    return {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}


def _approve(_prompt: str) -> str:
    return "y"


def _commit_all(path: Path) -> None:
    env = _clean_git_env()
    subprocess.run(["git", "add", "."], cwd=path, env=env, check=True, capture_output=True)
    subprocess.run(["git", "commit", "-m", "init"], cwd=path, env=env, check=True, capture_output=True)


def _age(path: Path, hours: int = 48) -> None:
    old_ts = time.time() - hours * 3600
    os.utime(path, (old_ts, old_ts))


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

            # Declined approval writes nothing: no backup and no PROJECT.md change
            res_declined = migrate_agents_to_project(target, approve=False)
            self.assertFalse((target / "AGENTS.md.bak").exists())
            self.assertTrue(len(res_declined["conflicts"]) > 0)
            self.assertIn("My custom app.", res_declined["preview"])
            self.assertNotIn("Single Source of Truth (SSOT)", res_declined["preview"])
            self.assertFalse(res_declined["written"])
            self.assertIn("Old.", (target / "PROJECT.md").read_text(encoding="utf-8"))

            # Approved should write PROJECT.md and keep the backup of the original AGENTS.md
            res_approved = migrate_agents_to_project(target, approve=True)
            self.assertTrue(res_approved["written"])
            self.assertTrue((target / "AGENTS.md.bak").exists())
            self.assertIn("My custom app.", (target / "PROJECT.md").read_text(encoding="utf-8"))

    def test_migrate_preview_has_all_eight_project_sections_in_order(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp)
            (target / "AGENTS.md").write_text(
                "# AGENTS.md\n\n## Commands\nnpm test\n\n## Tests\nvitest\n\n## Something unusual\nKeep me.\n",
                encoding="utf-8",
            )
            preview = migrate_agents_to_project(target, approve=False)["preview"]
            positions = [preview.index(f"## {section}") for section in PROJECT_SECTIONS]
            self.assertEqual(positions, sorted(positions))
            self.assertIn("npm test", preview.split("## 5. Tests")[0].split("## 4. Commands")[1])
            self.assertIn("vitest", preview.split("## 5. Tests")[1].split("## 6. Own rules")[0])
            self.assertIn("Keep me.", preview.split("## 6. Own rules")[1].split("## 7. Boundaries")[0])

    def test_migrate_prompt_declined_writes_no_backup_and_no_project_md(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp)
            (target / "AGENTS.md").write_text("# AGENTS.md\n\n## 1. Project\nApp.\n", encoding="utf-8")
            res = migrate_agents_to_project(target, input_fn=lambda _: "n")
            self.assertFalse(res["written"])
            self.assertFalse((target / "AGENTS.md.bak").exists())
            self.assertFalse((target / "PROJECT.md").exists())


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
    def setUp(self) -> None:
        orca_free_env = {k: v for k, v in os.environ.items() if not k.startswith("ORCA_")}
        patcher = patch.dict(os.environ, orca_free_env, clear=True)
        patcher.start()
        self.addCleanup(patcher.stop)

    def test_repo_conform_skill_exists(self) -> None:
        skill = Path(__file__).resolve().parent.parent / ".agents" / "skills" / "repo-conform" / "SKILL.md"
        self.assertTrue(skill.exists(), "repo-conform SKILL.md must exist")

    def test_report_mode_writes_only_the_report_file(self) -> None:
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
            today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
            self.assertFalse(report["executed"])
            self.assertIn("Conform Report", report["report_markdown"])
            self.assertTrue((ctx / "conform" / f"report-{today}.md").exists())
            self.assertEqual((ctx / "notes.md").read_text(encoding="utf-8"), "Some notes.\n")
            self.assertEqual(subprocess.run(["git", "branch", "--list", "chore/conform-*"], cwd=target, env=_clean_git_env(), capture_output=True, text=True).stdout.strip(), "")

    def test_cli_conform_has_no_yes_bypass(self) -> None:
        out = subprocess.run(
            [sys.executable, str(SCRIPTS_DIR / "agents-manager.py"), "conform", "--help"],
            capture_output=True,
            text=True,
        )
        self.assertEqual(out.returncode, 0)
        self.assertNotIn("--yes", out.stdout)

    def test_agents_migration_shows_preview_before_asking_approval(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp)
            _init_git_repo(target)
            (target / "AGENTS.md").write_text("# AGENTS.md\n\n## 1. Project\nMy custom app.\n", encoding="utf-8")
            _commit_all(target)
            buf = io.StringIO()
            seen: dict = {}

            def answer(prompt: str) -> str:
                if "PROJECT.md" in prompt:
                    seen["preview_shown"] = "My custom app." in buf.getvalue()
                    return "n"
                return "y"

            with contextlib.redirect_stdout(buf):
                conform_repo(target, execute=True, migrate_agents=True, input_fn=answer)
            self.assertTrue(seen.get("preview_shown"), "preview must be printed before the PROJECT.md approval")
            self.assertFalse((target / "PROJECT.md").exists())

    def test_declined_execute_writes_nothing(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp)
            _init_git_repo(target)
            (target / "GUIDE.md").write_text("# Guide\n", encoding="utf-8")
            _commit_all(target)
            _age(target / "GUIDE.md")
            branch_before = subprocess.run(["git", "rev-parse", "--abbrev-ref", "HEAD"], cwd=target, env=_clean_git_env(), capture_output=True, text=True).stdout.strip()

            res = conform_repo(target, execute=True, input_fn=lambda _: "n")
            self.assertFalse(res["executed"])
            self.assertFalse((target / ".agents" / "context" / "conform").exists())
            self.assertTrue((target / "GUIDE.md").exists())
            current = subprocess.run(["git", "rev-parse", "--abbrev-ref", "HEAD"], cwd=target, env=_clean_git_env(), capture_output=True, text=True).stdout.strip()
            self.assertEqual(current, branch_before)
            self.assertEqual(subprocess.run(["git", "branch", "--list", "chore/conform-*"], cwd=target, env=_clean_git_env(), capture_output=True, text=True).stdout.strip(), "")

    def test_conform_never_overwrites_existing_project_md(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp)
            _init_git_repo(target)
            (target / "AGENTS.md").write_text("# AGENTS.md\n\n## 1. Project\nNew.\n", encoding="utf-8")
            (target / "PROJECT.md").write_text("# PROJECT.md\n\nHand-written.\n", encoding="utf-8")
            _commit_all(target)

            conform_repo(target, execute=True, migrate_agents=True, input_fn=_approve)
            self.assertIn("Hand-written.", (target / "PROJECT.md").read_text(encoding="utf-8"))

    def test_rewritten_link_is_relative_to_the_linking_file(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp)
            _init_git_repo(target)
            (target / "notes").mkdir()
            (target / "notes" / "a.md").write_text("See [g](../GUIDE.md).\n", encoding="utf-8")
            (target / "GUIDE.md").write_text("# Guide\n", encoding="utf-8")
            _commit_all(target)
            _age(target / "GUIDE.md")

            res = conform_repo(target, execute=True, input_fn=_approve)
            self.assertTrue(res["executed"])
            self.assertEqual(res["broken_links"], [])
            self.assertIn("](../docs/guide.md)", (target / "notes" / "a.md").read_text(encoding="utf-8"))
            self.assertTrue(res["committed"])

    def test_moved_file_keeps_its_own_relative_links_working(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp)
            _init_git_repo(target)
            (target / "README.md").write_text("# Repo\n", encoding="utf-8")
            (target / "GUIDE.md").write_text("# Guide\nSee [Root](./README.md).\n", encoding="utf-8")
            _commit_all(target)
            _age(target / "GUIDE.md")

            res = conform_repo(target, execute=True, input_fn=_approve)
            self.assertEqual(res["broken_links"], [])
            self.assertIn("](../README.md)", (target / "docs" / "guide.md").read_text(encoding="utf-8"))
            self.assertTrue(res["committed"])

    def test_undo_restores_links_in_files_that_were_also_moved(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp)
            _init_git_repo(target)
            (target / "A.md").write_text("# A\n", encoding="utf-8")
            (target / "B.md").write_text("See [A](./A.md).\n", encoding="utf-8")
            _commit_all(target)
            _age(target / "A.md")
            _age(target / "B.md")
            original_b = (target / "B.md").read_text(encoding="utf-8")

            res = conform_repo(target, execute=True, input_fn=_approve)
            self.assertTrue(res["executed"])
            undo_conform(target, Path(res["undo_manifest"]))
            self.assertEqual((target / "B.md").read_text(encoding="utf-8"), original_b)
            self.assertEqual((target / "A.md").read_text(encoding="utf-8"), "# A\n")
            self.assertFalse((target / "docs" / "a.md").exists())
            self.assertFalse((target / "docs" / "b.md").exists())

    def test_execute_runs_doctor_checks_after_moves(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp)
            _init_git_repo(target)
            (target / "GUIDE.md").write_text("# Guide\n", encoding="utf-8")
            ctx = target / ".agents" / "context"
            ctx.mkdir(parents=True)
            (ctx / "recent.md").write_text("Recent, outside the index.\n", encoding="utf-8")
            _commit_all(target)
            _age(target / "GUIDE.md")

            res = conform_repo(target, execute=True, input_fn=_approve)
            self.assertTrue(any("recent.md" in finding for finding in res["doctor_findings"]))

    def test_outside_index_matches_exact_file_names(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp)
            ctx = target / ".agents" / "context"
            ctx.mkdir(parents=True)
            (ctx / "README.md").write_text("# Index\n\n- [my-notes.md](./my-notes.md)\n", encoding="utf-8")
            (ctx / "my-notes.md").write_text("Indexed.\n", encoding="utf-8")
            (ctx / "notes.md").write_text("Not indexed.\n", encoding="utf-8")

            audit = audit_context(target)
            self.assertIn(str(ctx / "notes.md"), audit["outside_index"])
            self.assertNotIn(str(ctx / "my-notes.md"), audit["outside_index"])

    def test_context_audit_inspects_agents_md_and_docs(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp)
            (target / "AGENTS.md").write_text("# AGENTS.md\n\ntoken = ghp_1234567890123456789012345\n", encoding="utf-8")
            (target / "docs").mkdir()
            (target / "docs" / "leak.md").write_text("token = ghp_1234567890123456789012345\n", encoding="utf-8")

            audit = audit_context(target)
            flagged = {Path(item["path"]).relative_to(target).as_posix() for item in audit["secrets_or_hub_ip"]}
            self.assertIn("AGENTS.md", flagged)
            self.assertIn("docs/leak.md", flagged)

    def test_files_inside_another_worktree_are_not_rewritten(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp)
            _init_git_repo(target)
            (target / "README.md").write_text("See [Guide](./GUIDE.md).\n", encoding="utf-8")
            (target / "GUIDE.md").write_text("# Guide\n", encoding="utf-8")
            _commit_all(target)
            subprocess.run(["git", "worktree", "add", "-b", "other-branch", "wt"], cwd=target, env=_clean_git_env(), check=True, capture_output=True)
            other_readme = target / "wt" / "README.md"
            before = other_readme.read_text(encoding="utf-8")
            _age(target / "GUIDE.md")

            conform_repo(target, execute=True, input_fn=_approve)
            self.assertEqual(other_readme.read_text(encoding="utf-8"), before)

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

            res = conform_repo(target, execute=True, input_fn=_approve)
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

            res = conform_repo(target, execute=True, input_fn=lambda _: "n")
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

            res = conform_repo(target, execute=True, input_fn=_approve)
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
            res = conform_repo(target, execute=True, input_fn=lambda _: "n")
            self.assertFalse(res["executed"])
            self.assertEqual(res.get("aborted_reason"), "active_worktrees")
            self.assertTrue(res["worktree_warnings"])

    def test_conform_stops_before_commit_when_broken_links_exist(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp)
            _init_git_repo(target)
            (target / "README.md").write_text("# Root\n", encoding="utf-8")
            (target / "GUIDE.md").write_text("See [README](./README.md).\n", encoding="utf-8")
            _commit_all(target)
            _age(target / "GUIDE.md")

            # Simulate a failed link rewrite: the guard must refuse to commit broken links
            with patch("ai_core.conform._rewrite_markdown_links", return_value=[]):
                res = conform_repo(target, execute=True, input_fn=_approve)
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

            res = conform_repo(target, execute=True, input_fn=_approve)
            self.assertTrue(res["executed"])
            self.assertTrue(res["committed"])
            self.assertIn("Moved to", unindexed.read_text(encoding="utf-8"))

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

            res = conform_repo(target, execute=True, input_fn=_approve)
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

            res = conform_repo(target, execute=True, input_fn=_approve)
            self.assertTrue(res["executed"])
            self.assertEqual(res["broken_links"], [])
            self.assertTrue(res["committed"])


class TestIssue76RegisteredSkills(unittest.TestCase):
    def test_minimal_profile_registers_context_manage_and_repo_conform(self) -> None:
        profiles = json.loads((ROOT / ".agents" / "profiles.json").read_text(encoding="utf-8"))
        minimal_skills = profiles["profiles"]["minimal"]["skills"]
        self.assertIn("context-manage", minimal_skills)
        self.assertIn("repo-conform", minimal_skills)


if __name__ == "__main__":
    unittest.main()
