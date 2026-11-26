"""Tests for validate_tokens.py. Run with: python3 -m unittest discover -s scripts -p 'test_*.py'"""

import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import validate_tokens as V  # noqa: E402

BLUE = {"colorSpace": "srgb", "components": [0, 0.4, 0.8], "hex": "#0066cc"}


def run(files: dict) -> list[tuple[str, str, str]]:
    """Write the files to a temp folder, check them, return (level, file, message)."""
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        for name, data in files.items():
            (root / name).write_text(json.dumps(data), encoding="utf-8")
        report = V.Report()
        checker = V.Checker(report)
        for name in files:
            checker.check_file(root / name)
        return [(level, Path(file).name, message) for level, file, _, message in report.items]


def errors(files: dict) -> list[str]:
    return [message for level, _, message in run(files) if level == "error"]


def doc(data) -> dict:
    return {"t.tokens.json": data}


class TokenTests(unittest.TestCase):
    def test_valid_document_has_no_errors(self):
        data = {
            "color": {
                "$type": "color",
                "palette": {"blue": {"500": {"$value": BLUE}}},
                "action": {
                    "primary": {
                        "$root": {"$value": "{color.palette.blue.500}", "$description": "Primary."},
                        "hover": {"$value": "{color.palette.blue.500}"},
                    }
                },
            },
            "space": {"md": {"$type": "dimension", "$value": {"value": 16, "unit": "px"}}},
            "weight": {"bold": {"$type": "fontWeight", "$value": "bold"}},
            "motion": {"quick": {"$type": "duration", "$value": {"value": 100, "unit": "ms"}}},
            "ease": {"out": {"$type": "cubicBezier", "$value": [0, 0, 0.5, 1]}},
        }
        self.assertEqual(errors(doc(data)), [])

    def test_missing_type_is_an_error(self):
        self.assertTrue(any("type cannot be determined" in m
                            for m in errors(doc({"a": {"$value": BLUE}}))))

    def test_value_and_children_together_is_an_error(self):
        data = {"a": {"$type": "color", "$value": BLUE, "b": {"$value": BLUE}}}
        self.assertTrue(any("both a value and child" in m for m in errors(doc(data))))

    def test_alias_to_group_is_an_error(self):
        data = {"g": {"$type": "color", "t": {"$value": BLUE}}, "x": {"$value": "{g}"}}
        self.assertTrue(any("points to a group" in m for m in errors(doc(data))))

    def test_circular_alias_is_an_error(self):
        data = {"a": {"$type": "color", "$value": "{b}"}, "b": {"$type": "color", "$value": "{a}"}}
        self.assertTrue(any("circular reference" in m for m in errors(doc(data))))

    def test_explicit_type_must_match_referenced_type(self):
        data = {"c": {"$type": "color", "$value": BLUE},
                "d": {"$type": "dimension", "$value": "{c}"}}
        self.assertTrue(any("does not match" in m for m in errors(doc(data))))

    def test_dimension_as_string_is_an_error(self):
        data = {"s": {"$type": "dimension", "$value": "16px"}}
        self.assertTrue(any("dimension must be an object" in m for m in errors(doc(data))))

    def test_names_cannot_contain_dots(self):
        data = {"a.b": {"$type": "color", "$value": BLUE}}
        self.assertTrue(any("must not be empty or contain" in m for m in errors(doc(data))))

    def test_unknown_type_is_an_error(self):
        data = {"x": {"$type": "sizes", "$value": 1}}
        self.assertTrue(any("unknown $type" in m for m in errors(doc(data))))

    def test_extends_must_target_a_group(self):
        data = {"t": {"$type": "color", "$value": BLUE}, "g": {"$extends": "{t}"}}
        self.assertTrue(any("must reference a group" in m for m in errors(doc(data))))

    def test_ref_only_token_is_accepted(self):
        data = {"c": {"$type": "color", "$value": BLUE},
                "alias": {"$type": "color", "$ref": "#/c"}}
        self.assertEqual(errors(doc(data)), [])

    def test_bezier_x_coordinates_must_be_in_range(self):
        data = {"e": {"$type": "cubicBezier", "$value": [1.5, 0, 0, 1]}}
        self.assertTrue(any("x coordinates" in m for m in errors(doc(data))))

    def test_color_space_and_component_count(self):
        bad_space = {"c": {"$type": "color", "$value": {"colorSpace": "cmyk", "components": [0, 0, 0]}}}
        short = {"c": {"$type": "color", "$value": {"colorSpace": "srgb", "components": [0, 1]}}}
        self.assertTrue(any("unsupported colorSpace" in m for m in errors(doc(bad_space))))
        self.assertTrue(any("needs 3 components" in m for m in errors(doc(short))))

    def test_composite_requires_its_fields(self):
        data = {"b": {"$type": "border", "$value": {"color": "{c}", "width": {"value": 1, "unit": "px"}}},
                "c": {"$type": "color", "$value": BLUE}}
        self.assertTrue(any("missing required 'style'" in m for m in errors(doc(data))))

    def test_composite_sub_value_reference_is_accepted(self):
        data = {"c": {"$type": "color", "$value": BLUE},
                "b": {"$type": "border", "$value": {"color": "{c}",
                                                    "width": {"value": 1, "unit": "px"},
                                                    "style": "solid"}}}
        self.assertEqual(errors(doc(data)), [])

    def test_case_only_difference_is_a_warning(self):
        data = {"Brand": {"$type": "number", "$value": 1}, "brand": {"$type": "number", "$value": 2}}
        levels = [level for level, _, _ in run(doc(data))]
        self.assertIn("warning", levels)
        self.assertNotIn("error", levels)


class DuplicateKeyTests(unittest.TestCase):
    def check_text(self, text):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "t.tokens.json"
            path.write_text(text, encoding="utf-8")
            report = V.Report()
            V.Checker(report).check_file(path)
            return [message for level, _, _, message in report.items if level == "error"]

    def test_repeated_key_in_same_group_is_an_error(self):
        text = ('{"color": {"$type": "color", '
                '"primary": {"$value": {"colorSpace": "srgb", "components": [0, 0, 0]}}, '
                '"primary": {"$value": {"colorSpace": "srgb", "components": [1, 1, 1]}}}}')
        messages = self.check_text(text)
        self.assertTrue(any("duplicate key 'primary'" in m for m in messages), messages)

    def test_unique_keys_are_not_reported(self):
        text = '{"a": {"$type": "number", "$value": 1}, "b": {"$type": "number", "$value": 2}}'
        self.assertEqual(self.check_text(text), [])


class ResolverTests(unittest.TestCase):
    def resolver(self, **overrides):
        base = {
            "version": "2025.10",
            "sets": {"base": {"sources": [{"$ref": "base.tokens.json"}]}},
            "modifiers": {"theme": {"contexts": {
                "light": [{"c": {"$type": "number", "$value": 1}}],
                "dark": [{"c": {"$type": "number", "$value": 2}}],
            }}},
            "resolutionOrder": [{"$ref": "#/sets/base"}, {"$ref": "#/modifiers/theme"}],
        }
        base.update(overrides)
        return base

    def test_valid_resolver_has_no_errors(self):
        files = {"x.resolver.json": self.resolver(),
                 "base.tokens.json": {"b": {"$type": "number", "$value": 0}}}
        self.assertEqual(errors(files), [])

    def test_wrong_version_is_an_error(self):
        files = {"x.resolver.json": self.resolver(version="2024.01")}
        self.assertTrue(any('version must be "2025.10"' in m for m in errors(files)))

    def test_modifier_cannot_reference_modifier(self):
        bad = self.resolver()
        bad["modifiers"]["theme"]["contexts"]["light"] = [{"$ref": "#/modifiers/theme"}]
        files = {"x.resolver.json": bad, "base.tokens.json": {"b": {"$type": "number", "$value": 0}}}
        self.assertTrue(any("must not reference modifiers" in m for m in errors(files)))

    def test_resolution_order_must_point_at_sets_or_modifiers(self):
        bad = self.resolver(resolutionOrder=[{"$ref": "#/resolutionOrder/0"}])
        files = {"x.resolver.json": bad, "base.tokens.json": {"b": {"$type": "number", "$value": 0}}}
        self.assertTrue(any("must not reference itself" in m or "must reference a set" in m
                            for m in errors(files)))

    def test_missing_source_file_is_an_error(self):
        files = {"x.resolver.json": self.resolver()}
        self.assertTrue(any("does not exist" in m for m in errors(files)))

    def test_default_must_be_a_context(self):
        bad = self.resolver()
        bad["modifiers"]["theme"]["default"] = "sepia"
        files = {"x.resolver.json": bad, "base.tokens.json": {"b": {"$type": "number", "$value": 0}}}
        self.assertTrue(any("default must be one of the contexts" in m for m in errors(files)))


if __name__ == "__main__":
    unittest.main()
