"""Child AGENTS.md carries the shared rules and the rules' files, in every profile (spec/shared-rules T2)."""

import contextlib
import io
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = ROOT / ".agents" / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from ai_core import attach as attach_mod  # noqa: E402
from ai_core.config import ALWAYS_INSTRUCTIONS, env_without_git_repo_vars  # noqa: E402

SHARED = (ROOT / ".agents" / "instructions" / "shared-rules.md").read_text(encoding="utf-8").rstrip()
PATH_RE = re.compile(r"\.agents/instructions/[a-z0-9-]+\.md")


def _attach(repo: Path, profile: str) -> None:
    with contextlib.redirect_stdout(io.StringIO()):
        attach_mod.cmd_attach(
            type("A", (), {"target": str(repo), "mode": "copy", "profile": profile,
                           "force": False, "allow_non_git": False, "no_hook": True})()
        )


def _repo(base: Path) -> Path:
    repo = base / "child"
    repo.mkdir()
    env = env_without_git_repo_vars()
    subprocess.run(["git", "init", "-q"], cwd=repo, env=env, check=True)
    (repo / "PROJECT.md").write_text("# PROJECT.md\n\n## 1. Project\n\nChild project text.\n", encoding="utf-8")
    subprocess.run(["git", "add", "PROJECT.md"], cwd=repo, env=env, check=True)
    return repo


class TestChildSharedRules(unittest.TestCase):
    def test_child_agents_md_contains_shared_rules_and_project(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            repo = _repo(Path(tmp))
            _attach(repo, "minimal")
            text = (repo / "AGENTS.md").read_text(encoding="utf-8")
            self.assertIn(SHARED, text)
            self.assertIn("Child project text.", text)

    def test_child_agents_md_has_no_hub_project_content(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            repo = _repo(Path(tmp))
            _attach(repo, "minimal")
            text = (repo / "AGENTS.md").read_text(encoding="utf-8")
            self.assertNotIn("ai-frontend-core", text)

    def test_named_instruction_files_exist_in_every_profile(self) -> None:
        profiles = ["minimal", "design-tokens", "web-components", "sdd", "sandbox", "all"]
        for profile in profiles:
            with self.subTest(profile=profile), tempfile.TemporaryDirectory() as tmp:
                repo = _repo(Path(tmp))
                _attach(repo, profile)
                text = (repo / "AGENTS.md").read_text(encoding="utf-8")
                for name in set(PATH_RE.findall(text)):
                    self.assertTrue((repo / name).is_file(), f"{profile}: {name} named but missing")
                for name in ALWAYS_INSTRUCTIONS:
                    self.assertTrue((repo / ".agents" / "instructions" / name).is_file(),
                                    f"{profile}: always-mounted {name} missing")

    def test_doctor_warns_when_shared_rules_are_missing(self) -> None:
        from ai_core.doctor import check_shared_rules_current

        with tempfile.TemporaryDirectory() as tmp:
            repo = _repo(Path(tmp))
            _attach(repo, "minimal")
            self.assertEqual(check_shared_rules_current(repo), [])
            (repo / "AGENTS.md").write_text("# Hand-written\n", encoding="utf-8")
            self.assertEqual(len(check_shared_rules_current(repo)), 1)

    def test_shared_rules_name_only_instruction_files_that_exist_in_the_hub(self) -> None:
        for name in set(PATH_RE.findall(SHARED)):
            self.assertTrue((ROOT / name).is_file(), f"shared-rules names missing file: {name}")

    def test_child_agents_md_stays_under_the_size_limit(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            repo = _repo(Path(tmp))
            (repo / "PROJECT.md").write_text("# PROJECT.md\n\n" + "x" * 2000 + "\n", encoding="utf-8")
            _attach(repo, "minimal")
            self.assertLess((repo / "AGENTS.md").stat().st_size, 32 * 1024)


if __name__ == "__main__":
    unittest.main()
