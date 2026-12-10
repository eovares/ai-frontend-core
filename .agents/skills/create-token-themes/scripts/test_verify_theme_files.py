import json
import tempfile
import unittest
from pathlib import Path

from verify_theme_files import check_tree

PROFILE = {
    "modes": ["light", "dark"],
    "brand_slots": ["fill.$root", "fill.hover", "fill.pressed", "text", "icon", "focus", "selected"],
    "step_directions": {"light": 1, "dark": -1},
}


def tok(value, type_="color"):
    return {"$type": type_, "$value": value}


def brand(family="blue", light=(700, 800, 900), dark=(400, 300, 200)):
    def mode(steps, fam):
        a, b, c = steps
        return {
            "fill": {"$root": tok(f"{{color.{fam}.{a}}}"), "hover": tok(f"{{color.{fam}.{b}}}"),
                     "pressed": tok(f"{{color.{fam}.{c}}}")},
            "text": tok(f"{{color.{fam}.{a}}}"), "icon": tok(f"{{color.{fam}.{a}}}"),
            "focus": tok(f"{{color.{fam}.{a}}}"), "selected": tok(f"{{color.{fam}.{a}}}"),
        }
    return {"brand": {"light": mode(light, family), "dark": mode(dark, family)}}


BASE = {"color": {fam: {str(s): tok({"hex": "#000000"}) for s in (200, 300, 400, 700, 800, 900)}
                  for fam in ("blue", "lime")}}
SEMANTIC = {"surface": {"default": tok("{color.blue.900}")},
            "background": {"brand": {"$root": tok("{color.blue.700}")}},
            "space": {"inset": tok("{color.blue.200}", "dimension")}}
LIGHT = {"background": {"brand": {"$root": tok("{brand.light.fill}")}}}
DARK = {"surface": {"default": tok("{color.blue.200}")},
        "background": {"brand": {"$root": tok("{brand.dark.fill}")}}}


def resolver(extra_files=()):
    refs = ["tokens/themes/modes/light.tokens.json", "tokens/themes/modes/dark.tokens.json",
            "tokens/themes/brands/brand-a.tokens.json", "tokens/themes/brands/brand-b.tokens.json", *extra_files]
    return {"version": "2025.10",
            "sets": {"base": {"sources": [{"$ref": "tokens/base/color.tokens.json"}]}},
            "modifiers": {"mode": {"contexts": {"light": [{"$ref": refs[0]}], "dark": [{"$ref": refs[1]}]}},
                          "brand": {"contexts": {"brand-a": [{"$ref": refs[2]}], "brand-b": [{"$ref": refs[3]}]}}},
            "resolutionOrder": [{"$ref": "#/sets/base"}, {"$ref": "#/modifiers/mode"}]}


class VerifyThemeFilesTests(unittest.TestCase):
    def build(self, **over):
        root = Path(tempfile.mkdtemp())
        files = {
            "tokens/base/color.tokens.json": BASE,
            "tokens/semantic/semantic.tokens.json": SEMANTIC,
            "tokens/themes/modes/light.tokens.json": LIGHT,
            "tokens/themes/modes/dark.tokens.json": DARK,
            "tokens/themes/brands/brand-a.tokens.json": brand("blue"),
            "tokens/themes/brands/brand-b.tokens.json": brand("lime", (700, 800, 900), (400, 300, 200)),
        }
        files.update(over)
        for rel, data in files.items():
            path = root / rel
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(json.dumps(data), encoding="utf-8")
        (root / "tokens.resolver.json").write_text(json.dumps(resolver()), encoding="utf-8")
        return root

    def run_check(self, profile=PROFILE, **over):
        root = self.build(**over)
        return check_tree(root / "tokens", root / "tokens.resolver.json", profile)

    def messages(self, problems, level="error"):
        return [m for _, lvl, m in problems if lvl == level]

    def test_good_tree_has_no_errors(self):
        self.assertEqual(self.messages(self.run_check()), [])

    def test_missing_slot(self):
        data = brand("blue")
        del data["brand"]["dark"]["focus"]
        errs = self.messages(self.run_check(**{"tokens/themes/brands/brand-a.tokens.json": data}))
        self.assertTrue(any("missing slot `brand.dark.focus`" in m for m in errs))

    def test_literal_value_in_brand(self):
        data = brand("blue")
        data["brand"]["light"]["text"] = tok({"hex": "#112233"})
        errs = self.messages(self.run_check(**{"tokens/themes/brands/brand-a.tokens.json": data}))
        self.assertTrue(any("not an alias" in m for m in errs))

    def test_two_families_in_one_brand(self):
        data = brand("blue")
        data["brand"]["dark"]["icon"] = tok("{color.lime.300}")
        errs = self.messages(self.run_check(**{"tokens/themes/brands/brand-a.tokens.json": data}))
        self.assertTrue(any("more than one family" in m for m in errs))

    def test_alias_target_missing_in_base(self):
        data = brand("blue")
        data["brand"]["light"]["text"] = tok("{color.blue.555}")
        errs = self.messages(self.run_check(**{"tokens/themes/brands/brand-a.tokens.json": data}))
        self.assertTrue(any("not in the base layer" in m for m in errs))

    def test_step_direction_is_a_warning(self):
        data = brand("blue", light=(900, 800, 700))
        problems = self.run_check(**{"tokens/themes/brands/brand-a.tokens.json": data})
        self.assertEqual(self.messages(problems), [])
        self.assertTrue(any("M3 proxy" in m for m in self.messages(problems, "warning")))

    def test_mode_defines_brand_key(self):
        dark = dict(DARK)
        dark["brand"] = {"light": {"text": tok("{color.blue.700}")}}
        errs = self.messages(self.run_check(**{"tokens/themes/modes/dark.tokens.json": dark}))
        self.assertTrue(any("only brands define `brand.*`" in m for m in errs))

    def test_mode_key_not_in_semantic(self):
        dark = dict(DARK)
        dark["text"] = {"invented": tok("{color.blue.200}")}
        errs = self.messages(self.run_check(**{"tokens/themes/modes/dark.tokens.json": dark}))
        self.assertTrue(any("never creates names" in m for m in errs))

    def test_mode_overrides_geometry(self):
        dark = dict(DARK)
        dark["space"] = {"inset": tok("{color.blue.200}", "dimension")}
        errs = self.messages(self.run_check(**{"tokens/themes/modes/dark.tokens.json": dark}))
        self.assertTrue(any("geometry or typography" in m for m in errs))

    def test_mode_literal_color(self):
        dark = dict(DARK)
        dark["surface"] = {"default": tok({"hex": "#000000"})}
        errs = self.messages(self.run_check(**{"tokens/themes/modes/dark.tokens.json": dark}))
        self.assertTrue(any("literal color" in m for m in errs))

    def test_unreferenced_theme_file(self):
        errs = self.messages(self.run_check(**{"tokens/themes/brands/brand-c.tokens.json": brand("lime")}))
        self.assertTrue(any("not referenced by the resolver" in m for m in errs))

    def test_brands_must_share_slot_set(self):
        data = brand("lime")
        data["brand"]["light"]["extra"] = tok("{color.lime.700}")
        errs = self.messages(self.run_check(**{"tokens/themes/brands/brand-b.tokens.json": data}))
        self.assertTrue(any("slot set differs" in m for m in errs))

    def test_without_profile_slots_are_derived(self):
        self.assertEqual(self.messages(self.run_check(profile=None)), [])

    def test_without_profile_a_missing_slot_shows_as_a_difference(self):
        data = brand("blue")
        del data["brand"]["dark"]["focus"]
        errs = self.messages(self.run_check(profile=None, **{"tokens/themes/brands/brand-a.tokens.json": data}))
        self.assertTrue(any("slot set differs" in m for m in errs))

    def test_without_profile_no_step_direction_warning(self):
        data = brand("blue", light=(900, 800, 700))
        problems = self.run_check(profile=None, **{"tokens/themes/brands/brand-a.tokens.json": data})
        self.assertEqual(self.messages(problems, "warning"), [])

    def test_profile_can_rename_the_brand_root(self):
        profile = dict(PROFILE, brand_root="accent")
        errs = self.messages(self.run_check(profile=profile))
        self.assertTrue(any("unexpected key" in m for m in errs))

    def test_profile_geometry_roots_replace_the_defaults(self):
        dark = dict(DARK)
        dark["space"] = {"inset": tok("{color.blue.200}", "dimension")}
        errs = self.messages(self.run_check(profile=dict(PROFILE, geometry_roots=["radius"]),
                                            **{"tokens/themes/modes/dark.tokens.json": dark}))
        self.assertFalse(any("geometry or typography" in m for m in errs))


if __name__ == "__main__":
    unittest.main()
