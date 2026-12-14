import importlib.util
import tempfile
import unittest
from pathlib import Path
from unittest import mock

SCRIPT_PATH = Path(__file__).resolve().parents[1] / ".agents" / "scripts" / "check-document-locations.py"


def load_module():
    spec = importlib.util.spec_from_file_location("check_document_locations", SCRIPT_PATH)
    module = importlib.util.module_from_spec(spec)
    assert spec and spec.loader
    spec.loader.exec_module(module)
    return module


class TestCheckDocumentLocations(unittest.TestCase):
    def _setup_repo(self, root: Path, files: list[str]) -> None:
        for rel in files:
            p = root / rel
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text("# Doc\n", encoding="utf-8")

    def test_fails_for_unindexed_doc_and_unexpected_folder(self):
        mod = load_module()
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            tracked = [
                "docs/README.md",
                "docs/guides/README.md",
                "docs/guides/indexed.md",
                "docs/guides/unindexed.md",
                "docs/misc/stray.md",
                "docs/flat.md",
            ]
            self._setup_repo(root, tracked)
            (root / "docs" / "guides" / "README.md").write_text(
                "# Guides\n\n- [indexed.md](./indexed.md) — Indexed guide.\n",
                encoding="utf-8",
            )
            with mock.patch.object(mod, "tracked_files", return_value=tracked):
                issues = mod.problems(root)
            joined = "\n".join(issues)
            self.assertIn("docs/guides/unindexed.md", joined)
            self.assertIn("docs/misc/", joined)
            self.assertIn("docs/flat.md", joined)
            self.assertNotIn("docs/guides/indexed.md", joined)


if __name__ == "__main__":
    unittest.main()
