import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))

from verify_foundation import check_text  # noqa: E402

VALID = """# Spacing

**Definition:** The space between elements.

**What goes in:**

| Token | Value | Meaning | Use |
| :--- | :--- | :--- | :--- |
| `space.0` | 0px | No space | Resetting margins |
| `space.16` | 16px | Large | Default padding |

Short notes:
- Built on a 4px grid.

**What stays out:**
- Component padding: `components/`

**Format:**
- File: `spacing.tokens.json`

**Open decisions:**
- None.
"""


PROFILE = {"forbidden_segments": ["small", "medium", "large", "xl", "primary", "brand"]}


def messages(text, group=None, profile=None):
    return [message for _, message in check_text(text, group=group, profile=profile)]


class VerifyFoundationTests(unittest.TestCase):
    def test_valid_block_passes(self):
        self.assertEqual(check_text(VALID, group="space"), [])

    def test_missing_section_fails(self):
        text = VALID.replace("**Format:**", "**Layout:**")
        self.assertTrue(any("missing section 'format'" in m for m in messages(text, "space")))

    def test_wrong_table_header_fails(self):
        text = VALID.replace("| Token | Value | Meaning | Use |", "| Token | Value | Use |", 1)
        self.assertTrue(any("table header" in m for m in messages(text, "space")))

    def test_wrong_group_prefix_fails(self):
        text = VALID.replace("`space.16`", "`size.16`")
        self.assertTrue(any("does not start with group 'space.'" in m for m in messages(text, "space")))

    def test_forbidden_name_fails_with_profile(self):
        text = VALID.replace("`space.16`", "`space.large`")
        self.assertTrue(any("forbidden name 'large'" in m for m in messages(text, "space", PROFILE)))

    def test_forbidden_name_is_allowed_without_profile(self):
        text = VALID.replace("`space.16`", "`space.large`")
        self.assertEqual(check_text(text, group="space"), [])

    def test_primary_name_fails_with_profile(self):
        text = VALID.replace("`space.16`", "`space.primary`")
        self.assertTrue(any("forbidden name 'primary'" in m for m in messages(text, "space", PROFILE)))

    def test_profile_can_change_the_table_header(self):
        text = VALID.replace("| Token | Value | Meaning | Use |", "| Token | Value | Notes | Use |", 1)
        profile = {"table_header": ["Token", "Value", "Notes", "Use"]}
        self.assertEqual(check_text(text, group="space", profile=profile), [])

    def test_duplicate_token_fails(self):
        text = VALID.replace("`space.16`", "`space.0`")
        self.assertTrue(any("duplicate token 'space.0'" in m for m in messages(text, "space")))

    def test_empty_use_fails(self):
        text = VALID.replace("Default padding", "")
        self.assertTrue(any("empty Use" in m for m in messages(text, "space")))

    def test_placeholder_fails(self):
        text = VALID.replace("16px", "TBD")
        self.assertTrue(any("placeholder" in m for m in messages(text, "space")))

    def test_row_with_wrong_cell_count_fails(self):
        text = VALID.replace("| `space.16` | 16px | Large | Default padding |", "| `space.16` | 16px | Large |")
        self.assertTrue(any("expected 4" in m for m in messages(text, "space")))

    def test_group_check_is_optional(self):
        self.assertEqual(check_text(VALID), [])


if __name__ == "__main__":
    unittest.main()
