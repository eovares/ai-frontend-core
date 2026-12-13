#!/usr/bin/env python3
"""
Tests for the anti-leak hook installer in ai_core.attach when the target uses a hook manager.

husky sets core.hooksPath to '.husky/_' and runs the user's hook file '.husky/pre-commit'.
The installer must not warn when that user hook already calls the guard.
"""

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

# Git exports GIT_DIR / GIT_INDEX_FILE to hooks; fixtures must not inherit them.
for _name in subprocess.run(["git", "rev-parse", "--local-env-vars"], capture_output=True, text=True, check=True).stdout.split():
    os.environ.pop(_name, None)

HUB_SCRIPTS = Path(__file__).resolve().parent.parent / ".agents" / "scripts"
sys.path.insert(0, str(HUB_SCRIPTS))

from ai_core.attach import _install_ip_guard_hook  # noqa: E402


def _git(repo: Path, *args: str) -> None:
    subprocess.run(["git", *args], cwd=repo, check=True, capture_output=True)


class HuskyHookInstallerTests(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.repo = Path(self._tmp.name)
        _git(self.repo, "init", "-q")
        _git(self.repo, "config", "core.hooksPath", ".husky/_")
        (self.repo / ".husky" / "_").mkdir(parents=True)

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def _write_user_hook(self, body: str) -> None:
        (self.repo / ".husky" / "pre-commit").write_text(body, encoding="utf-8")

    def test_reports_ok_when_user_hook_calls_guard(self) -> None:
        self._write_user_hook(
            '#!/bin/sh\nAI_CORE_GUARD="$(git rev-parse --show-toplevel)/.agents/hooks/prevent-ai-ip-leak"\n'
            'if [ -x "$AI_CORE_GUARD" ]; then "$AI_CORE_GUARD" || exit 1; fi\n'
        )
        ok, msg = _install_ip_guard_hook(self.repo, self.repo / ".git")
        self.assertTrue(ok)
        self.assertIn("already runs", msg)

    def test_warns_when_user_hook_lacks_guard(self) -> None:
        self._write_user_hook("#!/bin/sh\nnpx --no -- lint-staged\n")
        ok, msg = _install_ip_guard_hook(self.repo, self.repo / ".git")
        self.assertFalse(ok)
        self.assertIn("custom core.hooksPath", msg)

    def test_warns_when_no_user_hook_exists(self) -> None:
        ok, msg = _install_ip_guard_hook(self.repo, self.repo / ".git")
        self.assertFalse(ok)
        self.assertIn("custom core.hooksPath", msg)


if __name__ == "__main__":
    unittest.main()
