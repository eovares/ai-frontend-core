#!/usr/bin/env python3
"""Unit tests for auto_commit.py."""

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

# Git exports GIT_DIR / GIT_INDEX_FILE to hooks; fixtures must not inherit them.
for _name in subprocess.run(["git", "rev-parse", "--local-env-vars"], capture_output=True, text=True, check=True).stdout.split():
    os.environ.pop(_name, None)

sys.path.insert(0, str(Path(__file__).resolve().parent))
import auto_commit as ac  # noqa: E402


def _git(cwd: Path, *args: str) -> str:
    r = subprocess.run(["git", *args], cwd=str(cwd), capture_output=True, text=True, check=True)
    return r.stdout.strip()


class AutoCommitTests(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        _git(self.tmp, "init", "-b", "main")
        _git(self.tmp, "config", "user.name", "Test User")
        _git(self.tmp, "config", "user.email", "test@example.com")
        (self.tmp / "README.md").write_text("# Test\n", encoding="utf-8")
        _git(self.tmp, "add", "README.md")
        _git(self.tmp, "commit", "-m", "chore: init")

    def test_clean_repo_returns_zero(self):
        self.assertEqual(ac.main(["--repo", str(self.tmp), "--check"]), 0)

    def test_infer_commit_message_scopes(self):
        self.assertEqual(ac.infer_commit_message(["docs/guide.md"]), "docs(docs): update docs/guide.md")
        self.assertEqual(ac.infer_commit_message(["src/button/a.ts", "src/button/b.ts"]), "chore(button): update 2 files")

    def test_dry_run_and_commit(self):
        (self.tmp / "docs").mkdir()
        (self.tmp / "docs" / "notes.md").write_text("hi\n", encoding="utf-8")
        self.assertEqual(ac.main(["--repo", str(self.tmp), "--check"]), 1)
        self.assertEqual(ac.main(["--repo", str(self.tmp), "--dry-run"]), 0)
        self.assertEqual(ac.main(["--repo", str(self.tmp), "--skip-checks"]), 0)
        self.assertEqual(ac.main(["--repo", str(self.tmp), "--check"]), 0)
        self.assertIn("docs(docs): update docs/notes.md", _git(self.tmp, "log", "-1", "--oneline"))


if __name__ == "__main__":
    unittest.main()
