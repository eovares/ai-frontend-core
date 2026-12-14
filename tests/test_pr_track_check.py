import importlib.util
from pathlib import Path
import unittest


REPO_ROOT = Path(__file__).resolve().parents[1]
SCRIPT_PATH = REPO_ROOT / ".github" / "scripts" / "check-pr-track.py"


def load_module():
    spec = importlib.util.spec_from_file_location("check_pr_track", SCRIPT_PATH)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


class TestPrTrackCheck(unittest.TestCase):
    def test_template_exists_with_track_and_spec(self):
        template = REPO_ROOT / ".github" / "pull_request_template.md"
        self.assertTrue(template.exists(), ".github/pull_request_template.md must exist")
        content = template.read_text(encoding="utf-8")
        self.assertIn("Track", content)
        self.assertIn("OpenSpec", content)
        self.assertIn("SDD lite", content)
        self.assertIn("Issue and PR only", content)
        self.assertIn("Spec", content)

    def test_valid_sdd_lite_with_spec_link(self):
        mod = load_module()
        body = """
        ## Summary
        Implement feature X.

        Track: SDD lite
        Spec: spec/agents-governance/spec.md
        """
        warnings = mod.validate_pr_body(body)
        self.assertEqual(warnings, [])

    def test_valid_openspec_with_spec_url(self):
        mod = load_module()
        body = """
        **Track**: OpenSpec
        **Spec**: https://github.com/eovares/ai-frontend-core/blob/main/openspec/changes/my-change/proposal.md
        """
        warnings = mod.validate_pr_body(body)
        self.assertEqual(warnings, [])

    def test_valid_issue_and_pr_only_without_spec(self):
        mod = load_module()
        body = """
        Track: Issue and PR only
        Spec: N/A
        """
        warnings = mod.validate_pr_body(body)
        self.assertEqual(warnings, [])

    def test_missing_track_warns(self):
        mod = load_module()
        body = "Just a description without track."
        warnings = mod.validate_pr_body(body)
        self.assertTrue(any("Track" in w for w in warnings))

    def test_invalid_track_warns(self):
        mod = load_module()
        body = "Track: UnknownTrack\nSpec: spec/foo/spec.md"
        warnings = mod.validate_pr_body(body)
        self.assertTrue(any("Track" in w for w in warnings))

    def test_sdd_lite_missing_spec_warns(self):
        mod = load_module()
        body = "Track: SDD lite\n"
        warnings = mod.validate_pr_body(body)
        self.assertTrue(any("Spec" in w for w in warnings))

    def test_openspec_placeholder_spec_warns(self):
        mod = load_module()
        body = "Track: OpenSpec\nSpec: <!-- link to spec -->"
        warnings = mod.validate_pr_body(body)
        self.assertTrue(any("Spec" in w for w in warnings))

    def test_unclosed_html_comment_spec_warns(self):
        mod = load_module()
        body = "Track: SDD lite\nSpec: <!-- unclosed comment"
        warnings = mod.validate_pr_body(body)
        self.assertTrue(any("Spec" in w for w in warnings))

    def test_duplicate_track_lines_warn(self):
        mod = load_module()
        body = "Track: SDD lite\nTrack: OpenSpec\nSpec: spec/agents-governance/spec.md"
        warnings = mod.validate_pr_body(body)
        self.assertTrue(any("Multiple Track" in w for w in warnings))

    def test_empty_spec_followed_by_heading_warns(self):
        mod = load_module()
        body = "Track: SDD lite\nSpec:\n\n## Checklist\n- [x] Done"
        warnings = mod.validate_pr_body(body)
        self.assertTrue(any("Missing Spec link" in w for w in warnings))

    def test_empty_track_followed_by_spec_warns_missing_track(self):
        mod = load_module()
        body = "Track:\nSpec: spec/agents-governance/spec.md"
        warnings = mod.validate_pr_body(body)
        self.assertTrue(any("Missing Track" in w for w in warnings))
        self.assertFalse(any("Invalid Track" in w for w in warnings))


if __name__ == "__main__":
    unittest.main()
