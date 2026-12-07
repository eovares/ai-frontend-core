import unittest
from verify_semantic_block import check_text

GOOD = """### Definition

Spacing inside an element.

### What goes in

| Token | Value | Meaning | Use |
| :--- | :--- | :--- | :--- |
| `space.inset.tight` | `{space.8}` | Small padding | Tags and menus |
| `space.inset.default` | `{space.16}` | Standard padding | Most components |

Short notes:
- Names are by use.

What stays out:
- Negative margins.

Format: `semantic/space.tokens.json`, type `dimension`.

Open decisions: none.
"""


PROFILE = {
    "forbidden_segments": ["primary", "h1", "h2"],
    "group_roots": {"space": ["space"], "color": ["surface", "background", "text"],
                    "emphasis": ["background", "text"]},
    "tshirt_groups": ["size"],
}


class VerifySemanticBlockTests(unittest.TestCase):
    def errors(self, text, group=None, profile=PROFILE):
        return [m for _, level, m in check_text(text, group, profile) if level == "error"]

    def test_good_block_passes(self):
        self.assertEqual(self.errors(GOOD, "space"), [])

    def test_missing_section_is_reported(self):
        text = GOOD.replace("Open decisions: none.\n", "")
        self.assertTrue(any("open decisions" in m for m in self.errors(text, "space")))

    def test_hex_value_is_an_error(self):
        text = GOOD.replace("`{space.8}`", "`#ff0000`")
        self.assertTrue(any("hex literal" in m for m in self.errors(text, "space")))

    def test_token_outside_block_roots_is_an_error(self):
        self.assertTrue(any("outside the" in m for m in self.errors(GOOD, "color")))

    def test_emphasis_block_accepts_background_tokens(self):
        text = GOOD.replace("space.inset.", "background.accent.blue.")
        self.assertEqual(self.errors(text, "emphasis"), [])

    def test_duplicate_token_is_an_error(self):
        text = GOOD.replace("`space.inset.default`", "`space.inset.tight`")
        self.assertTrue(any("duplicate token" in m for m in self.errors(text, "space")))

    def test_placeholder_is_an_error(self):
        text = GOOD.replace("Negative margins.", "Negative margins. TBD")
        self.assertTrue(any("placeholder" in m for m in self.errors(text, "space")))

    def test_bad_header_is_an_error(self):
        text = GOOD.replace("| Token | Value | Meaning | Use |", "| Token | Value | Use |")
        self.assertTrue(self.errors(text, "space"))

    def test_row_with_wrong_cell_count_is_an_error(self):
        text = GOOD.replace("| Small padding | Tags and menus |", "| Small padding |")
        self.assertTrue(any("cells" in m for m in self.errors(text, "space")))

    def test_forbidden_segment_is_an_error(self):
        text = GOOD.replace("space.inset.default", "space.inset.h1")
        self.assertTrue(any("not allowed" in m for m in self.errors(text, "space")))

    def test_without_a_profile_no_name_rule_applies(self):
        text = GOOD.replace("space.inset.default", "space.inset.h1")
        self.assertEqual(self.errors(text, "space", profile={}), [])

    def test_without_a_profile_any_group_is_accepted(self):
        self.assertEqual(self.errors(GOOD, "color", profile={}), [])

    def test_tshirt_segment_outside_tshirt_group_warns(self):
        text = GOOD.replace("space.inset.tight", "space.inset.large")
        warnings = [m for _, level, m in check_text(text, "space", PROFILE) if level == "warning"]
        self.assertTrue(any("T-shirt" in m for m in warnings))


if __name__ == "__main__":
    unittest.main()
