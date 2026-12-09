"""Tests for validate_tokens.py. Run with: python3 -m unittest discover -s scripts -p 'test_*.py'"""

import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import validate_tokens as V  # noqa: E402

BLUE = {"colorSpace": "srgb", "components": [0, 0.4, 0.8], "hex": "#0066cc"}
WHITE = {"colorSpace": "srgb", "components": [1, 1, 1], "hex": "#ffffff"}


def run(files: dict) -> list[tuple[str, str, str]]:
    """Write the files to a temp folder, check them, return (level, file, message)."""
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        for name, data in files.items():
            (root / name).write_text(json.dumps(data), encoding="utf-8")
        report = V.Report()
        checker = V.Checker(report)
        checker.check_files([root / name for name in files])
        return [(level, Path(file).name, message) for level, file, _, message in report.items]


def errors(files: dict) -> list[str]:
    return [message for level, _, message in run(files) if level == "error"]


def doc(data) -> dict:
    return {"t.tokens.json": data}


class TokenTests(unittest.TestCase):
    def test_valid_document_has_no_errors(self):
        data = {
            "$schema": "https://www.designtokens.org/schemas/2025.10/format.json",
            "$defs": {"unused": {}},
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

    def test_unknown_reserved_dollar_keys_are_errors(self):
        typo_group = {"token": {"$valeu": 1}}
        typo_token = {"token": {"$type": "number", "$value": 1, "$extra": True}}
        self.assertTrue(any("unknown reserved key '$valeu'" in m for m in errors(doc(typo_group))))
        self.assertTrue(any("unknown reserved key '$extra'" in m for m in errors(doc(typo_token))))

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

    def test_inherited_group_type_must_match_referenced_type(self):
        data = {
            "c": {"$type": "color", "$value": BLUE},
            "spacing": {"$type": "dimension", "bad": {"$value": "{c}"}},
        }
        self.assertTrue(any("inherited group $type 'dimension' does not match" in m
                            for m in errors(doc(data))))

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

    def test_extends_inherits_tokens_and_group_type(self):
        data = {
            "button": {
                "$type": "color",
                "background": {"$value": BLUE},
                "text": {"$value": WHITE},
            },
            "button-primary": {
                "$extends": "{button}",
                "background": {"$value": WHITE},
            },
            "alias": {"$value": "{button-primary.text}"},
        }
        self.assertEqual(errors(doc(data)), [])

    def test_extends_preserves_inherited_type_under_different_local_group_type(self):
        data = {
            "base": {"$type": "color", "primary": {"$value": BLUE}},
            "extended": {
                "$extends": "{base}",
                "$type": "dimension",
                "spacing": {"$value": {"value": 16, "unit": "px"}},
            },
        }
        self.assertEqual(errors(doc(data)), [])

    def test_extends_ancestor_cycle_is_an_error(self):
        data = {
            "button": {
                "color": {"$type": "color", "$value": BLUE},
                "secondary": {"$extends": "{button}"},
            }
        }
        self.assertTrue(any("circular inheritance" in m for m in errors(doc(data))))

    def test_ref_only_token_is_accepted(self):
        data = {"c": {"$type": "color", "$value": BLUE},
                "alias": {"$type": "color", "$ref": "#/c"}}
        self.assertEqual(errors(doc(data)), [])

    def test_property_level_json_pointer_in_base_and_composite_types(self):
        valid = {
            "base": {
                "blue": {"$type": "color", "$value": BLUE},
                "space": {"$type": "dimension", "$value": {"value": 16, "unit": "px"}},
            },
            "derived": {
                "tint": {
                    "$type": "color",
                    "$value": {
                        "colorSpace": "srgb",
                        "components": [{"$ref": "#/base/blue/$value/components/0"}, 0.5, 0.9],
                    },
                },
                "remSpace": {
                    "$type": "dimension",
                    "$value": {"value": {"$ref": "#/base/space/$value/value"}, "unit": "rem"},
                },
            },
        }
        self.assertEqual(errors(doc(valid)), [])

        bad = {
            "base": {"blue": {"$type": "color", "$value": BLUE}},
            "tint": {
                "$type": "color",
                "$value": {
                    "colorSpace": "srgb",
                    "components": [{"$ref": "#/base/blue/$value/hex"}, 0.5, 0.9],
                },
            },
        }
        self.assertTrue(any("must be a number or 'none'" in m for m in errors(doc(bad))))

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

    def test_composite_sub_value_reference_type_mismatch_is_an_error(self):
        bad_border = {
            "c": {"$type": "color", "$value": BLUE},
            "b": {"$type": "border", "$value": {"color": "{c}", "width": "{c}", "style": "solid"}},
        }
        bad_shadow_list = {
            "c": {"$type": "color", "$value": BLUE},
            "s": {"$type": "shadow", "$value": ["{c}"]},
        }
        bad_dash = {
            "c": {"$type": "color", "$value": BLUE},
            "st": {"$type": "strokeStyle", "$value": {"dashArray": ["{c}"], "lineCap": "round"}},
        }
        self.assertTrue(any("width: reference '{c}' has type 'color', expected 'dimension'" in m
                            for m in errors(doc(bad_border))))
        self.assertTrue(any("[0] reference '{c}' has type 'color', expected 'shadow'" in m
                            for m in errors(doc(bad_shadow_list))))
        self.assertTrue(any("dashArray: reference '{c}' has type 'color', expected 'dimension'" in m
                            for m in errors(doc(bad_dash))))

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

    def test_cross_file_aliases_resolve_across_sets_and_modifiers(self):
        files = {
            "a_semantic.tokens.json": {
                "color": {"action": {"primary": {"$value": "{color.palette.blue.500}"}}}
            },
            "b_primitives.tokens.json": {
                "color": {
                    "$type": "color",
                    "palette": {"blue": {"500": {"$value": BLUE}}, "white": {"$value": WHITE}},
                }
            },
            "c_dark.tokens.json": {
                "color": {"action": {"primary": {"$value": "{color.palette.white}"}}}
            },
            "tokens.resolver.json": {
                "$schema": "https://www.designtokens.org/schemas/2025.10/resolver.json",
                "version": "2025.10",
                "sets": {
                    "primitives": {"sources": [{"$ref": "b_primitives.tokens.json"}]},
                    "semantic": {"sources": [{"$ref": "a_semantic.tokens.json"}]},
                },
                "modifiers": {
                    "theme": {
                        "default": "light",
                        "contexts": {
                            "light": [],
                            "dark": [{"$ref": "c_dark.tokens.json"}],
                        },
                    }
                },
                "resolutionOrder": [
                    {"$ref": "#/sets/primitives"},
                    {"$ref": "#/sets/semantic"},
                    {"$ref": "#/modifiers/theme"},
                ],
            },
        }
        self.assertEqual(errors(files), [])

    def test_broken_cross_file_alias_reports_origin_file(self):
        files = {
            "primitives.tokens.json": {"color": {"$type": "color", "blue": {"$value": BLUE}}},
            "dark.tokens.json": {"color": {"primary": {"$value": "{color.missing}"}}},
            "tokens.resolver.json": {
                "version": "2025.10",
                "sets": {"base": {"sources": [{"$ref": "primitives.tokens.json"}]}},
                "modifiers": {"theme": {"contexts": {
                    "light": [{"color": {"primary": {"$value": "{color.blue}"}}}],
                    "dark": [{"$ref": "dark.tokens.json"}],
                }}},
                "resolutionOrder": [{"$ref": "#/sets/base"}, {"$ref": "#/modifiers/theme"}],
            },
        }
        items = run(files)
        self.assertTrue(any(
            level == "error" and fname == "dark.tokens.json" and "reference {color.missing}" in msg
            for level, fname, msg in items
        ), items)

    def test_conflicting_token_types_across_contexts_is_an_error(self):
        bad = self.resolver(modifiers={"theme": {"contexts": {
            "light": [{"c": {"$type": "number", "$value": 1}}],
            "dark": [{"c": {"$type": "color", "$value": BLUE}}],
        }}})
        files = {"x.resolver.json": bad, "base.tokens.json": {"b": {"$type": "number", "$value": 0}}}
        self.assertTrue(any("conflicting with" in m for m in errors(files)))

    def test_circular_set_ref_in_resolver_is_an_error(self):
        bad = {
            "version": "2025.10",
            "sets": {
                "a": {"sources": [{"$ref": "#/sets/b"}]},
                "b": {"sources": [{"$ref": "#/sets/a"}]},
            },
            "resolutionOrder": [{"$ref": "#/sets/a"}],
        }
        self.assertTrue(any("circular reference in resolver" in m
                            for m in errors({"x.resolver.json": bad})))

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

    def test_lifecycle_extension_valid_and_invalid_cases(self):
        valid = {
            "button": {
                "$extensions": {
                    "com.design-system.lifecycle": {
                        "version": "0.1.0",
                        "status": "draft",
                        "updated": "2026-12-09",
                    }
                },
                "bg": {"$type": "color", "$value": BLUE},
            }
        }
        self.assertEqual(errors(doc(valid)), [])

        bad_ver = {
            "button": {
                "$extensions": {"com.design-system.lifecycle": {"version": "v1", "status": "draft"}},
                "bg": {"$type": "color", "$value": BLUE},
            }
        }
        self.assertTrue(any("valid SemVer" in m for m in errors(doc(bad_ver))))

        bad_stable = {
            "button": {
                "$extensions": {"com.design-system.lifecycle": {"version": "0.2.0", "status": "stable"}},
                "bg": {"$type": "color", "$value": BLUE},
            }
        }
        self.assertTrue(any("major version >= 1" in m for m in errors(doc(bad_stable))))

        dep_warn = {
            "button": {
                "$extensions": {"com.design-system.lifecycle": {"version": "1.0.0", "status": "deprecated"}},
                "bg": {"$type": "color", "$value": BLUE},
            }
        }
        items = run(doc(dep_warn))
        self.assertTrue(any(lvl == "warning" and "without native DTCG '$deprecated'" in m for lvl, _, m in items))

    def test_document_root_and_leaf_token_lifecycle(self):
        multi_group_and_leaf = {
            "$extensions": {
                "com.design-system.lifecycle": {
                    "version": "1.0.0",
                    "status": "stable",
                    "updated": "2026-12-09",
                }
            },
            "surface": {
                "$type": "color",
                "default": {"$value": WHITE},
            },
            "text": {
                "$type": "color",
                "subtle": {"$value": BLUE},
                "legacy": {
                    "$value": BLUE,
                    "$deprecated": "Use text.subtle",
                    "$extensions": {
                        "com.design-system.lifecycle": {
                            "status": "deprecated",
                            "since": "1.2.0",
                            "replacement": "text.subtle",
                        }
                    },
                },
            },
        }
        self.assertEqual(errors(doc(multi_group_and_leaf)), [])


if __name__ == "__main__":
    unittest.main()
