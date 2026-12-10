#!/usr/bin/env python3
"""Unit tests for check_token_sync.py (standard library only)."""

import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import check_token_sync as cts  # noqa: E402


TEMPLATE = """<html><body>
<table class="tokens" aria-label="Tokens">
<thead><tr><th>Token</th><th>Light</th><th>Dark</th><th>Meaning</th></tr></thead>
<tbody>
<tr><td class="code"><code>background.brand</code></td>
<td class="l-cell"><span class="sw-bg" style="background:#285A8D"></span><span class="sw-v">#285A8D</span></td>
<td class="d-cell"><span class="sw-bg" style="background:#84AFDD"></span><span class="sw-v">#84AFDD</span></td>
<td>Main action</td></tr>
<tr><td class="code"><code>typography.body.default</code></td><td>—</td><td>—</td><td>Body (font group)</td></tr>
</tbody></table>
</body></html>
"""


def build(tokens):
    tree = {}
    for name, hex_value in tokens.items():
        node = tree
        for part in name.split("."):
            node = node.setdefault(part, {})
        node["$value"] = {"colorSpace": "srgb", "hex": hex_value}
    return tree


class FlattenTests(unittest.TestCase):
    def test_flatten_returns_dotted_leaves(self):
        tree = {"background": {"brand": {"$root": {"$value": {"hex": "#285A8D"}}, "hover": {"$value": {"hex": "#1A446E"}}}}}
        flat = cts.flatten(tree)
        self.assertEqual(flat["background.brand"], "#285A8D")
        self.assertEqual(flat["background.brand.hover"], "#1A446E")

    def test_flatten_skips_dollar_keys(self):
        flat = cts.flatten({"text": {"$description": "x", "default": {"$value": {"hex": "#1A1E26"}}}})
        self.assertEqual(list(flat), ["text.default"])


class ParseTests(unittest.TestCase):
    def test_parse_reads_hex_and_skips_placeholder_rows(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            (folder / "component-button.html").write_text(TEMPLATE, encoding="utf-8")
            rows = cts.parse_templates(folder)
        self.assertEqual(len(rows), 2)
        brand = rows[0]
        self.assertEqual((brand["component"], brand["token"]), ("button", "background.brand"))
        self.assertEqual((brand["light"], brand["dark"]), ("#285A8D", "#84AFDD"))
        self.assertEqual(rows[1]["light"], "")


class CompareTests(unittest.TestCase):
    def setUp(self):
        self.light = {"background.brand": "#285A8D"}
        self.dark = {"background.brand": "#84AFDD"}

    def test_no_difference_when_values_match(self):
        rows = [{"component": "button", "token": "background.brand", "light": "#285A8D", "dark": "#84AFDD"}]
        src, groups = cts.attach_source(rows, self.light, self.dark)
        diffs = []
        compared, unmatched = cts.compare_rows("template vs source", rows, src, diffs)
        self.assertEqual((compared, unmatched, groups, diffs), (1, 0, 0, []))

    def test_difference_is_reported(self):
        rows = [{"component": "button", "token": "background.brand", "light": "#000000", "dark": "#84AFDD"}]
        src, _ = cts.attach_source(rows, self.light, self.dark)
        diffs = []
        cts.compare_rows("template vs source", rows, src, diffs)
        self.assertEqual(len(diffs), 1)
        self.assertIn("light", diffs[0])

    def test_group_rows_are_counted_not_compared(self):
        rows = [{"component": "button", "token": "typography.body.default", "light": "", "dark": ""}]
        src, groups = cts.attach_source(rows, self.light, self.dark)
        self.assertEqual((src, groups), ([], 1))

    def test_figma_component_names_are_normalised(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "figma.json"
            path.write_text(json.dumps([{"component": "Menu item", "token": "background.brand", "light": "#285A8D", "dark": "#84AFDD"}]), encoding="utf-8")
            rows = cts.load_figma(path)
        self.assertEqual(rows[0]["component"], "menu-item")


class DimensionTests(unittest.TestCase):
    def test_norm_text_reads_dimensions(self):
        self.assertEqual(cts.norm_text("2 px"), "2px")
        self.assertEqual(cts.norm_text("200 ms"), "200ms")

    def test_norm_source_reads_dimension_json(self):
        self.assertEqual(cts.norm_source('{"value": 6, "unit": "px"}'), "6px")

    def test_dimension_difference_is_reported(self):
        light = {"radius.control": '{"value": 6, "unit": "px"}'}
        rows = [{"component": "button", "token": "radius.control", "light": "8px", "dark": ""}]
        src, _ = cts.attach_source(rows, light, {})
        diffs = []
        cts.compare_rows("template vs source", rows, src, diffs)
        self.assertEqual(len(diffs), 1)


class CliTests(unittest.TestCase):
    def _setup(self, tmp, figma_light):
        root = Path(tmp)
        dist = root / "dist"
        dist.mkdir()
        (dist / "light.json").write_text(json.dumps(build({"background.brand": "#285A8D"})), encoding="utf-8")
        (dist / "dark.json").write_text(json.dumps(build({"background.brand": "#84AFDD"})), encoding="utf-8")
        templates = root / "templates"
        templates.mkdir()
        (templates / "component-button.html").write_text(TEMPLATE, encoding="utf-8")
        figma = root / "figma.json"
        figma.write_text(json.dumps([{"component": "Button", "token": "background.brand", "light": figma_light, "dark": "#84AFDD"}]), encoding="utf-8")
        return ["--dist-dir", str(dist), "--light", "light.json", "--dark", "dark.json", "--templates", str(templates), "--figma", str(figma)]

    def test_cli_exit_zero_when_in_sync(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(cts.main(self._setup(tmp, "#285A8D")), 0)

    def test_cli_exit_one_when_figma_differs(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(cts.main(self._setup(tmp, "#FFFFFF")), 1)

    def test_cli_exit_two_when_build_missing(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(cts.main(["--dist-dir", tmp, "--templates", tmp]), 2)


if __name__ == "__main__":
    unittest.main()
