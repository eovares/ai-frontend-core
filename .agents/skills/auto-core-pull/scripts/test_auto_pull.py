#!/usr/bin/env python3
"""Unit tests for auto_pull.py pure helpers."""

import os
import subprocess
import sys
import unittest
from pathlib import Path

# Git exports GIT_DIR / GIT_INDEX_FILE to hooks; fixtures must not inherit them.
for _name in subprocess.run(["git", "rev-parse", "--local-env-vars"], capture_output=True, text=True, check=True).stdout.split():
    os.environ.pop(_name, None)

sys.path.insert(0, str(Path(__file__).resolve().parent))
import auto_pull as ap  # noqa: E402


class AutoPullTests(unittest.TestCase):
    def test_find_drift_reports_only_repos_behind_hub(self):
        head = "a" * 40
        states = {
            "/r/current": {"hub_commit": head},
            "/r/behind": {"hub_commit": "b" * 40},
            "/r/unknown": {},
            "/r/detached": None,
        }
        drift = ap.find_drift(head, states)
        self.assertEqual(set(drift), {"/r/behind", "/r/unknown"})
        self.assertIn("bbbbbbbb", drift["/r/behind"])

    def test_find_drift_is_empty_without_hub_head(self):
        self.assertEqual(ap.find_drift(None, {"/r": {"hub_commit": "x"}}), {})

    def test_launchd_and_cron_embed_interval_and_flags(self):
        plist = ap.launchd_plist(900)
        self.assertIn("<integer>900</integer>", plist)
        self.assertIn("--git-pull", plist)
        self.assertTrue(ap.cron_line(15).startswith("*/15 * * * *"))

    def test_lock_is_exclusive(self):
        with ap.Lock() as first:
            self.assertTrue(first.held)
            with ap.Lock() as second:
                self.assertFalse(second.held)


if __name__ == "__main__":
    unittest.main()
