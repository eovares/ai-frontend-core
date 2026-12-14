import tempfile
import unittest
from pathlib import Path
import importlib.util

SCRIPT_PATH = Path(__file__).resolve().parents[1] / ".agents" / "scripts" / "check-docs-links.py"


def load_module():
    spec = importlib.util.spec_from_file_location("check_docs_links", SCRIPT_PATH)
    module = importlib.util.module_from_spec(spec)
    assert spec and spec.loader
    spec.loader.exec_module(module)
    return module


class TestDocsLinks(unittest.TestCase):
    def test_detects_broken_relative_link_and_plain_path(self):
        mod = load_module()
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "docs" / "guides").mkdir(parents=True)
            (root / "docs" / "guides" / "guide.md").write_text("# Guide\n", encoding="utf-8")
            (root / ".agents" / "instructions").mkdir(parents=True)
            (root / ".agents" / "registry.json").write_text('{"resources": []}', encoding="utf-8")
            (root / "AGENTS.md").write_text(
                "See [Guide](docs/missing.md) and `docs/also-missing.md`.\n",
                encoding="utf-8",
            )
            (root / ".agents" / "instructions" / "inst.md").write_text(
                "Read docs/guides/guide.md and docs/missing-inst.md.\n",
                encoding="utf-8",
            )
            broken = mod.find_broken_links(root)
            paths = {b["target"] for b in broken}
            self.assertIn("docs/missing.md", paths)
            self.assertIn("docs/also-missing.md", paths)
            self.assertIn("docs/missing-inst.md", paths)
            self.assertNotIn("docs/guides/guide.md", paths)

    def test_skips_remote_origin_skills(self):
        mod = load_module()
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / ".agents" / "skills" / "remote-skill").mkdir(parents=True)
            (root / ".agents" / "skills" / "remote-skill" / "SKILL.md").write_text(
                "See [Broken](docs/missing.md).\n", encoding="utf-8"
            )
            (root / ".agents" / "registry.json").write_text(
                '{"resources": [{"origin": "remote", "path": ".agents/skills/remote-skill"}]}',
                encoding="utf-8",
            )
            broken = mod.find_broken_links(root)
            self.assertEqual(broken, [])

    def test_rewrites_links_from_move_map(self):
        mod = load_module()
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "docs" / "guides").mkdir(parents=True)
            (root / "docs" / "guides" / "a.md").write_text("# A\n", encoding="utf-8")
            (root / ".agents" / "instructions").mkdir(parents=True)
            (root / ".agents" / "registry.json").write_text('{"resources": []}', encoding="utf-8")
            (root / "AGENTS.md").write_text(
                "See [A](docs/a.md) and `docs/a.md`.\n", encoding="utf-8"
            )
            move_map = {"docs/a.md": "docs/guides/a.md"}
            changed = mod.rewrite_links(root, move_map)
            self.assertIn(root / "AGENTS.md", changed)
            text = (root / "AGENTS.md").read_text(encoding="utf-8")
            self.assertEqual(text, "See [A](docs/guides/a.md) and `docs/guides/a.md`.\n")


if __name__ == "__main__":
    unittest.main()
