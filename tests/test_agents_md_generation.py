"""Tests for AGENTS.md generation from shared-rules.md and PROJECT.md."""

from pathlib import Path
import sys
import tempfile
import unittest

HUB_ROOT = Path(__file__).resolve().parent.parent
if str(HUB_ROOT / ".agents" / "scripts") not in sys.path:
    sys.path.insert(0, str(HUB_ROOT / ".agents" / "scripts"))

from ai_core.agents_md import check_agents_md, generate_agents_md


class TestAgentsMdGeneration(unittest.TestCase):
    def test_generate_agents_md_combines_header_shared_rules_and_project_md(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / ".agents" / "instructions").mkdir(parents=True)
            (root / ".agents" / "instructions" / "shared-rules.md").write_text(
                "# Shared Rules\n\nRule A.\n", encoding="utf-8"
            )
            (root / "PROJECT.md").write_text("# PROJECT.md\n\nProject B.\n", encoding="utf-8")

            generated = generate_agents_md(root)
            self.assertIn("<!-- DO NOT EDIT:", generated)
            self.assertIn("# Shared Rules\n\nRule A.\n", generated)
            self.assertIn("# PROJECT.md\n\nProject B.\n", generated)
            self.assertLess(
                generated.index("# Shared Rules"),
                generated.index("# PROJECT.md"),
            )

    def test_check_agents_md_detects_drift(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / ".agents" / "instructions").mkdir(parents=True)
            (root / ".agents" / "instructions" / "shared-rules.md").write_text(
                "# Shared Rules\n\nRule A.\n", encoding="utf-8"
            )
            (root / "PROJECT.md").write_text("# PROJECT.md\n\nProject B.\n", encoding="utf-8")

            (root / "AGENTS.md").write_text("stale content\n", encoding="utf-8")
            self.assertFalse(check_agents_md(root))

            (root / "AGENTS.md").write_text(generate_agents_md(root), encoding="utf-8")
            self.assertTrue(check_agents_md(root))

    def test_hub_agents_md_matches_sources(self) -> None:
        self.assertTrue(
            check_agents_md(HUB_ROOT),
            "Hub AGENTS.md differs from .agents/instructions/shared-rules.md + PROJECT.md",
        )

    def test_shared_rules_has_no_hub_only_or_vendor_specific_content(self) -> None:
        shared = (HUB_ROOT / ".agents" / "instructions" / "shared-rules.md").read_text(
            encoding="utf-8"
        )
        for forbidden in ("ai-frontend-core", "agent-resources-catalog.md", "ai-core install-cli"):
            self.assertNotIn(forbidden, shared)


if __name__ == "__main__":
    unittest.main()
