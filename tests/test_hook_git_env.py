#!/usr/bin/env python3
"""
Regression tests: nothing run from a Git hook may touch the repository being committed.

Git exports GIT_DIR (commits from a linked worktree) or GIT_INDEX_FILE (`git commit -a`)
to hooks. Test fixtures that inherit them write to the real repository instead of their
temporary folders.
"""

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / ".agents" / "scripts"))
sys.path.insert(0, str(REPO_ROOT / ".agents" / "skills" / "local-ci" / "scripts"))

import local_ci  # noqa: E402
from ai_core.config import env_without_git_repo_vars  # noqa: E402

CLEAN_ENV = env_without_git_repo_vars()


def _git(repo: Path, *args: str) -> str:
    return subprocess.run(
        ["git", *args], cwd=repo, env=CLEAN_ENV, check=True, capture_output=True, text=True
    ).stdout


def _test_modules() -> list:
    modules = list((REPO_ROOT / "tests").glob("test_*.py"))
    modules += (REPO_ROOT / ".agents" / "skills").glob("*/scripts/test_*.py")
    return sorted(m for m in modules if m.resolve() != Path(__file__).resolve())


class HookGitEnvTests(unittest.TestCase):
    def setUp(self) -> None:
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.victim = Path(tmp.name)
        _git(self.victim, "init", "-q")
        _git(self.victim, "-c", "user.name=v", "-c", "user.email=v@example.invalid",
             "commit", "-q", "--allow-empty", "-m", "init")
        git_dir = self.victim / ".git"
        self.hook_env = {"GIT_DIR": str(git_dir), "GIT_INDEX_FILE": str(git_dir / "index")}

    def _snapshot(self) -> tuple:
        git_dir = self.victim / ".git"
        return (
            (git_dir / "config").read_text(),
            (git_dir / "HEAD").read_text(),
            _git(self.victim, "for-each-ref"),
            _git(self.victim, "ls-files", "--stage"),
        )

    def test_test_modules_leave_the_hook_repository_alone(self) -> None:
        before = self._snapshot()
        for module in _test_modules():
            with self.subTest(module=str(module.relative_to(REPO_ROOT))):
                result = subprocess.run(
                    [sys.executable, "-m", "unittest", "discover",
                     "-s", str(module.parent), "-p", module.name],
                    cwd=REPO_ROOT, env={**CLEAN_ENV, **self.hook_env},
                    capture_output=True, text=True,
                )
                self.assertEqual(result.returncode, 0, result.stderr[-3000:])
                self.assertEqual(self._snapshot(), before)

    def test_runners_drop_repository_variables(self) -> None:
        with mock.patch.dict(os.environ, self.hook_env):
            env = env_without_git_repo_vars()
            self.assertFalse(set(self.hook_env) & set(env))
            code = local_ci.execute('test -z "${GIT_DIR:-}${GIT_INDEX_FILE:-}"', str(self.victim))
            self.assertEqual(code, 0)

    def test_hooks_drop_repository_variables(self) -> None:
        for name in ("pre-commit", "post-commit", "post-merge"):
            with self.subTest(hook=name):
                text = (REPO_ROOT / ".husky" / name).read_text()
                self.assertIn("unset $(git rev-parse --local-env-vars)", text)


if __name__ == "__main__":
    unittest.main()
