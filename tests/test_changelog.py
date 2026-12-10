#!/usr/bin/env python3
"""Regression tests for the changelog add path (ai_core/changelog.py)."""

import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / ".agents" / "scripts"))

from ai_core.changelog import add_changelog_entry  # noqa: E402

SAMPLE = (
    "# Changelog\n\n"
    "## [Unreleased]\n\n"
    "### Changed\n"
    "- **x**: first line of an entry\n"
    "  continues on a second line\n"
    "- **y**: second entry\n\n"
    "### Added\n"
    "- **a**: added one\n\n"
    "## [1.0.0] - 2026-01-01\n"
    "- old\n"
)


class AddChangelogEntryTests(unittest.TestCase):
    def _run(self, section, message, text=SAMPLE):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "CHANGELOG.md"
            path.write_text(text, encoding="utf-8")
            added = add_changelog_entry(path, section, message)
            return added, path.read_text(encoding="utf-8")

    def test_keeps_wrapped_lines(self):
        _, out = self._run("added", "new entry")
        self.assertIn("  continues on a second line", out)

    def test_keeps_existing_section_order(self):
        _, out = self._run("added", "new entry")
        self.assertLess(out.index("### Changed"), out.index("### Added"))

    def test_inserts_at_end_of_target_section(self):
        _, out = self._run("added", "new entry")
        self.assertIn("- **a**: added one\n- new entry\n", out)

    def test_keeps_released_sections_untouched(self):
        _, out = self._run("added", "new entry")
        self.assertTrue(out.endswith("## [1.0.0] - 2026-01-01\n- old\n"))

    def test_duplicate_is_not_added(self):
        added, out = self._run("changed", "**y**: second entry")
        self.assertFalse(added)
        self.assertEqual(out, SAMPLE)

    def test_missing_section_is_created_in_canonical_position(self):
        text = SAMPLE.replace("### Added\n- **a**: added one\n\n", "")
        _, out = self._run("fixed", "a fix", text=text)
        self.assertIn("### Fixed\n- a fix", out)
        self.assertLess(out.index("### Changed"), out.index("### Fixed"))


if __name__ == "__main__":
    unittest.main()
