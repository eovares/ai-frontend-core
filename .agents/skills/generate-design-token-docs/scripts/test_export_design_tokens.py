"""Unit tests for export_design_tokens.py. Run: python3 -m unittest discover -s . -p 'test_*.py'"""

import json
import sys
import tempfile
import unittest
from io import StringIO
from pathlib import Path
from contextlib import redirect_stdout

sys.path.insert(0, str(Path(__file__).resolve().parent))
import export_design_tokens as edt  # noqa: E402


BASE = {
    "color": {
        "$description": "Color primitives.",
        "$type": "color",
        "blue": {
            "500": {"$value": {"colorSpace": "srgb", "components": [0.1, 0.2, 0.5], "hex": "#1a3380"}, "$description": "Blue 500."},
        },
    },
    "space": {
        "$type": "dimension",
        "16": {"$value": {"value": 16, "unit": "px"}, "$description": "Default space."},
    },
}

SEMANTIC = {
    "text": {
        "$type": "color",
        "$description": "Text roles.",
        "default": {
            "$value": "{color.blue.500}",
            "$description": "Main text.",
            "$extensions": {"docs": {"use": "Body text"}},
        },
    }
}


class ExportTests(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.tokens = self.tmp / "tokens"
        (self.tokens / "base").mkdir(parents=True)
        (self.tokens / "semantic").mkdir(parents=True)
        (self.tokens / "base" / "base.json").write_text(json.dumps(BASE), encoding="utf-8")
        (self.tokens / "semantic" / "text.json").write_text(json.dumps(SEMANTIC), encoding="utf-8")

    def run_main(self, *args):
        buffer = StringIO()
        with redirect_stdout(buffer):
            code = edt.main(list(args))
        return code, buffer.getvalue()

    def test_docs_mode_exports_all_parts_and_resolves_aliases(self):
        out = self.tmp / "docs"
        code, text = self.run_main("--tokens", str(self.tokens), "--mode", "docs", "--out", str(out))
        self.assertEqual(code, 0)
        category = (out / "semantics" / "text.md").read_text(encoding="utf-8")
        self.assertIn("`text.default`", category)
        self.assertIn("{color.blue.500} -> #1a3380", category)
        self.assertIn("| Token | Value | Meaning |", category)
        self.assertNotIn("Use", category)
        self.assertIn("| Token | Value | Meaning | Use |", (out / "foundations" / "space.md").read_text(encoding="utf-8"))
        self.assertTrue((out / "foundations" / "space.md").exists())
        self.assertTrue((out / "README.md").exists())
        self.assertIn("new: foundations/color.md", text)

    def test_html_default_is_foundations_only(self):
        out = self.tmp / "dist"
        code, _ = self.run_main("--tokens", str(self.tokens), "--mode", "html", "--out", str(out))
        self.assertEqual(code, 0)
        page = (out / edt.HTML_FILE).read_text(encoding="utf-8")
        self.assertIn('id="foundations"', page)
        self.assertNotIn('id="semantics"', page)
        self.assertIn('class="swatch"', page)

    def test_html_with_parts_adds_semantics(self):
        out = self.tmp / "dist"
        code, _ = self.run_main("--tokens", str(self.tokens), "--mode", "html", "--out", str(out), "--parts", "foundations,semantics")
        self.assertEqual(code, 0)
        self.assertIn('id="semantics"', (out / edt.HTML_FILE).read_text(encoding="utf-8"))

    def test_second_run_is_unchanged_then_updated_after_token_edit(self):
        out = self.tmp / "docs"
        self.run_main("--tokens", str(self.tokens), "--mode", "docs", "--out", str(out))
        _, text = self.run_main("--tokens", str(self.tokens), "--mode", "docs", "--out", str(out))
        self.assertNotIn("updated:", text)
        self.assertIn("unchanged: foundations/space.md", text)

        changed = json.loads(json.dumps(BASE))
        changed["space"]["16"]["$description"] = "Changed."
        (self.tokens / "base" / "base.json").write_text(json.dumps(changed), encoding="utf-8")
        _, text = self.run_main("--tokens", str(self.tokens), "--mode", "docs", "--out", str(out))
        self.assertIn("updated: foundations/space.md", text)

    def test_html_follows_approved_page_structure(self):
        out = self.tmp / "dist"
        self.run_main("--tokens", str(self.tokens), "--mode", "html", "--out", str(out))
        page = (out / edt.HTML_FILE).read_text(encoding="utf-8")
        self.assertIn('class="band"', page)
        self.assertIn('class="def"', page)
        self.assertIn('class="lead"', page)
        self.assertIn("<th>Token</th><th>Value</th><th>Meaning</th>", page)
        self.assertNotIn("<th>Use</th>", page)
        self.assertIn("@media (max-width:900px)", page)
        self.assertIn("--surface-default:#F8F9FA", page)

    def test_html_samples_follow_token_type(self):
        out = self.tmp / "dist"
        self.run_main("--tokens", str(self.tokens), "--mode", "html", "--out", str(out))
        page = (out / edt.HTML_FILE).read_text(encoding="utf-8")
        self.assertIn('class="bar" style="width:16px"', page)
        self.assertIn('class="swatch" style="background:#1a3380"', page)

    def test_html_definition_splits_paragraphs(self):
        text = {"color": {"$description": "First paragraph.\n\nSecond paragraph.", "$type": "color", "blue": {"500": {"$value": {"colorSpace": "srgb", "components": [0.1, 0.2, 0.5], "hex": "#1a3380"}}}}}
        (self.tokens / "base" / "base.json").write_text(json.dumps(text), encoding="utf-8")
        out = self.tmp / "dist"
        self.run_main("--tokens", str(self.tokens), "--mode", "html", "--out", str(out))
        page = (out / edt.HTML_FILE).read_text(encoding="utf-8")
        self.assertIn('<p class="lead">First paragraph.</p>', page)
        self.assertIn("<p>Second paragraph.</p>", page)

    def test_removed_category_is_stale_and_pruned_only_with_flag(self):
        out = self.tmp / "docs"
        self.run_main("--tokens", str(self.tokens), "--mode", "docs", "--out", str(out))
        (self.tokens / "semantic" / "text.json").unlink()
        _, text = self.run_main("--tokens", str(self.tokens), "--mode", "docs", "--out", str(out))
        self.assertIn("stale: semantics/text.md", text)
        self.assertTrue((out / "semantics" / "text.md").exists())
        self.run_main("--tokens", str(self.tokens), "--mode", "docs", "--out", str(out), "--prune")
        self.assertFalse((out / "semantics" / "text.md").exists())

    def test_dry_run_writes_nothing(self):
        out = self.tmp / "dry"
        self.run_main("--tokens", str(self.tmp / "tokens"), "--mode", "docs", "--out", str(out), "--dry-run")
        self.assertFalse(out.exists())

    def test_docs_mode_rejects_parts(self):
        code, _ = self.run_main("--tokens", str(self.tokens), "--mode", "docs", "--parts", "foundations")
        self.assertEqual(code, 2)

    def test_unknown_part_is_rejected(self):
        code, _ = self.run_main("--tokens", str(self.tokens), "--mode", "html", "--parts", "nope")
        self.assertEqual(code, 2)

    def test_missing_tokens_folder_fails(self):
        code, _ = self.run_main("--tokens", str(self.tmp / "absent"), "--mode", "docs", "--out", str(self.tmp / "x"))
        self.assertEqual(code, 1)

    def test_unresolved_alias_is_marked(self):
        broken = {"text": {"$type": "color", "x": {"$value": "{color.missing}"}}}
        (self.tokens / "semantic" / "text.json").write_text(json.dumps(broken), encoding="utf-8")
        out = self.tmp / "docs"
        self.run_main("--tokens", str(self.tokens), "--mode", "docs", "--out", str(out))
        self.assertIn("(unresolved)", (out / "semantics" / "text.md").read_text(encoding="utf-8"))

    def test_component_lifecycle_metadata_is_rendered_in_docs_and_html(self):
        comp_dir = self.tokens / "components"
        comp_dir.mkdir(parents=True)
        button = {
            "button": {
                "$description": "Button component tokens.",
                "$extensions": {
                    "com.design-system.lifecycle": {
                        "version": "0.2.0",
                        "status": "draft",
                        "updated": "2026-12-09",
                    }
                },
                "bg": {"$type": "color", "$value": "{text.default}", "$description": "Fill."},
            }
        }
        (comp_dir / "button.tokens.json").write_text(json.dumps(button), encoding="utf-8")

        docs_out = self.tmp / "docs"
        self.run_main("--tokens", str(self.tokens), "--mode", "docs", "--out", str(docs_out))
        btn_md = (docs_out / "components" / "button.md").read_text(encoding="utf-8")
        self.assertIn("Status: `v0.2.0 · draft` (updated 2026-12-09)", btn_md)
        comp_readme = (docs_out / "components" / "README.md").read_text(encoding="utf-8")
        self.assertIn("| button | 1 | `0.2.0` | draft |", comp_readme)

        html_out = self.tmp / "dist"
        self.run_main("--tokens", str(self.tokens), "--mode", "html", "--out", str(html_out), "--parts", "components")
        page = (html_out / edt.HTML_FILE).read_text(encoding="utf-8")
        self.assertIn('data-version="0.2.0" data-status="draft">v0.2.0 · draft</span>', page)

    def test_document_root_and_leaf_token_lifecycle_in_semantics(self):
        sem = {
            "$extensions": {
                "com.design-system.lifecycle": {
                    "version": "1.0.0",
                    "status": "stable",
                    "updated": "2026-12-09",
                }
            },
            "text": {
                "$type": "color",
                "$description": "Text roles.",
                "default": {"$value": "{color.blue.500}", "$description": "Main text."},
                "legacy": {
                    "$value": "{color.blue.500}",
                    "$description": "Old text.",
                    "$extensions": {
                        "com.design-system.lifecycle": {
                            "status": "beta",
                            "since": "1.1.0",
                            "replacement": "text.default",
                        }
                    },
                },
            },
        }
        (self.tokens / "semantic" / "text.json").write_text(json.dumps(sem), encoding="utf-8")

        docs_out = self.tmp / "docs"
        self.run_main("--tokens", str(self.tokens), "--mode", "docs", "--out", str(docs_out))
        text_md = (docs_out / "semantics" / "text.md").read_text(encoding="utf-8")
        self.assertIn("Status: `v1.0.0 · stable` (updated 2026-12-09)", text_md)
        self.assertIn("[beta, since 1.1.0] Replacement: text.default", text_md)

        html_out = self.tmp / "dist"
        self.run_main("--tokens", str(self.tokens), "--mode", "html", "--out", str(html_out), "--parts", "semantics")
        page = (html_out / edt.HTML_FILE).read_text(encoding="utf-8")
        self.assertIn('data-version="1.0.0" data-status="stable">v1.0.0 · stable</span>', page)


if __name__ == "__main__":
    unittest.main()
