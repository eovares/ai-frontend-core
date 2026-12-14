import json
import re
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

REPO_ROOT = Path(__file__).resolve().parents[1]


class TestGovernanceT1(unittest.TestCase):
    def test_governance_json_and_schema_exist(self):
        gov_file = REPO_ROOT / ".agents" / "governance.json"
        schema_file = REPO_ROOT / ".agents" / "schemas" / "governance.schema.json"
        self.assertTrue(gov_file.exists(), ".agents/governance.json must exist")
        self.assertTrue(schema_file.exists(), ".agents/schemas/governance.schema.json must exist")
        gov = json.loads(gov_file.read_text(encoding="utf-8"))
        for key in ("folders", "adapters", "tools", "documentTypes"):
            self.assertIn(key, gov)

    def test_agents_md_unique_rule_numbers_and_governance_section(self):
        agents_md = (REPO_ROOT / "AGENTS.md").read_text(encoding="utf-8")
        self.assertIn("## Context & File Governance", agents_md)
        self.assertIn("PROJECT.md", agents_md)
        self.assertIn("docs/adr/README.md", agents_md)
        self.assertIn(".agents/context/", agents_md)
        self.assertIn("SKILL.md", agents_md)

        # Check no two numbered rules in AGENTS.md share a number
        rule_numbers = re.findall(r"^(\d+)\.\s+\*\*", agents_md, flags=re.MULTILINE)
        self.assertEqual(
            len(rule_numbers),
            len(set(rule_numbers)),
            f"Duplicate rule numbers found in AGENTS.md: {rule_numbers}",
        )

    def test_docs_adr_readme_exists(self):
        adr_readme = REPO_ROOT / "docs" / "adr" / "README.md"
        self.assertTrue(adr_readme.exists(), "docs/adr/README.md must exist")
        content = adr_readme.read_text(encoding="utf-8")
        self.assertIn("0001-hybrid-hierarchical-sandbox-orchestration.md", content)
        self.assertIn("0002-skills-for-procedures-few-agents.md", content)

    def test_project_md_allowed_root_file(self):
        import importlib.util

        spec = importlib.util.spec_from_file_location(
            "check_document_locations",
            REPO_ROOT / ".agents" / "scripts" / "check-document-locations.py",
        )
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        self.assertIn("PROJECT.md", mod.ALLOWED_ROOT_FILES)

    def test_adapters_match_template_and_doctor_detects_drift(self):
        import sys

        sys.path.insert(0, str(REPO_ROOT / ".agents" / "scripts"))
        from ai_core.adapters import check_adapters, render_adapter

        gov = json.loads((REPO_ROOT / ".agents" / "governance.json").read_text(encoding="utf-8"))
        for adapter in gov["adapters"]:
            path = REPO_ROOT / adapter["path"]
            self.assertTrue(path.exists(), f"Adapter missing: {adapter['path']}")
            expected = render_adapter(adapter)
            actual = path.read_text(encoding="utf-8")
            self.assertEqual(actual, expected, f"Adapter {adapter['path']} does not match template")

        # Editing an adapter must be reported by check_adapters
        with tempfile.TemporaryDirectory() as tmp:
            tmp_root = Path(tmp)
            for adapter in gov["adapters"]:
                p = tmp_root / adapter["path"]
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_text(render_adapter(adapter), encoding="utf-8")
            # Tamper with CLAUDE.md
            (tmp_root / "CLAUDE.md").write_text("# tampered\n", encoding="utf-8")
            results = check_adapters(tmp_root, gov["adapters"])
            claude_results = [r for r in results if "CLAUDE.md" in r[2]]
            self.assertTrue(any(r[0] in ("WARN", "FAIL") for r in claude_results))

    def test_governance_json_matches_schema(self):
        gov = json.loads((REPO_ROOT / ".agents" / "governance.json").read_text(encoding="utf-8"))
        schema = json.loads(
            (REPO_ROOT / ".agents" / "schemas" / "governance.schema.json").read_text(encoding="utf-8")
        )
        for req in schema.get("required", []):
            self.assertIn(req, gov, f"governance.json missing required key: {req}")
        self.assertIsInstance(gov["folders"], list)
        self.assertIsInstance(gov["adapters"], list)
        self.assertIsInstance(gov["tools"], list)
        self.assertIsInstance(gov["documentTypes"], dict)
        for adapter in gov["adapters"]:
            for req in ("tool", "path", "verified"):
                self.assertIn(req, adapter)
            self.assertIsInstance(adapter["verified"], bool)
        try:
            import jsonschema

            jsonschema.validate(instance=gov, schema=schema)
        except ImportError:
            pass

    def test_attach_includes_governance_json(self):
        import argparse
        import contextlib
        import io
        import sys

        sys.path.insert(0, str(REPO_ROOT / ".agents" / "scripts"))
        import ai_core

        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp) / "repo"
            repo.mkdir()
            with contextlib.redirect_stdout(io.StringIO()):
                ai_core.cmd_attach(
                    argparse.Namespace(
                        target=str(repo),
                        mode="copy",
                        profile="minimal",
                        force=False,
                        allow_non_git=True,
                        no_hook=True,
                    )
                )
            self.assertTrue(
                (repo / ".agents" / "governance.json").exists(),
                "attach output must include .agents/governance.json",
            )


if __name__ == "__main__":
    unittest.main()
