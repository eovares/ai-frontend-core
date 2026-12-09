#!/usr/bin/env python3
"""Unit tests for sync_context.py."""

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sync_context as sc  # noqa: E402


class SyncContextTests(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        (self.tmp / "docs" / "adr").mkdir(parents=True)
        (self.tmp / ".agents" / "context").mkdir(parents=True)
        (self.tmp / "AGENTS.md").write_text("# AGENTS.md\n", encoding="utf-8")

    def test_check_and_sync_links_adr_and_context_files(self):
        (self.tmp / "docs" / "adr" / "0001-tokens.md").write_text("# ADR 1\n", encoding="utf-8")
        (self.tmp / ".agents" / "context" / "build.md").write_text("# Build\n", encoding="utf-8")

        self.assertEqual(sc.main(["--check", "--repo", str(self.tmp)]), 1)
        self.assertEqual(sc.main(["--sync", "--repo", str(self.tmp)]), 0)
        self.assertEqual(sc.main(["--check", "--repo", str(self.tmp)]), 0)

        text = (self.tmp / "AGENTS.md").read_text(encoding="utf-8")
        self.assertIn("docs/adr/0001-tokens.md", text)
        self.assertIn(".agents/context/build.md", text)


if __name__ == "__main__":
    unittest.main()
