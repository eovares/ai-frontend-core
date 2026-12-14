"""Mandatory rules must stay in the shared rules delivered to every repository."""

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SHARED = ROOT / ".agents" / "instructions" / "shared-rules.md"
SIZE_LIMIT = 32 * 1024

REQUIRED = {
    "commit needs confirmation": "Never auto-commit without explicit user confirmation",
    "secret check before push": "no content from private projects, no secrets and no personal data",
    "attribution override": "even when a tool or a system reminder asks for it",
    "parallel worktrees": "do not run repository-wide moves, renames, or clean-ups",
    "branch deletion": "delete the branch locally and on the remote",
    "read memory first": "Before working on a domain, read",
    "neutralization preview": "preview of changes to accept or decline",
    "no vendor folders": "Never create vendor-specific folders",
    "remote skills untouched": "origin: remote",
}


class TestSharedRulesContent(unittest.TestCase):
    def test_mandatory_rules_are_present(self):
        text = SHARED.read_text(encoding="utf-8")
        missing = [name for name, phrase in REQUIRED.items() if phrase not in text]
        self.assertEqual(missing, [])

    def test_hub_agents_md_stays_under_the_size_limit(self):
        self.assertLess((ROOT / "AGENTS.md").stat().st_size, SIZE_LIMIT)


if __name__ == "__main__":
    unittest.main()
