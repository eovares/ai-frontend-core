import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
_spec = importlib.util.spec_from_file_location("check_docs_links", ROOT / ".agents" / "scripts" / "check-docs-links.py")
check_docs_links = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(check_docs_links)


class WithoutCodeTests(unittest.TestCase):
    def test_inline_code_span_is_ignored(self) -> None:
        self.assertNotIn("](relative/path)", check_docs_links._without_code("see `- [T](relative/path)` here"))

    def test_fenced_block_is_ignored(self) -> None:
        text = "```bash\n[t](./missing.png)\n```\nreal [k](z.md)"
        out = check_docs_links._without_code(text)
        self.assertNotIn("missing.png", out)
        self.assertIn("[k](z.md)", out)


if __name__ == "__main__":
    unittest.main()
