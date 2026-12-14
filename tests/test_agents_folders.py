"""Unit tests for .agents/ closed folder list enforcement (Issue #73 / T2)."""

import json
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parents[1] / ".agents" / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from ai_core.config import AGENTS_DIR
from ai_core.verify import check_agents_folders

ALLOWED_FOLDERS: list[str] = json.loads((AGENTS_DIR / "governance.json").read_text(encoding="utf-8"))["folders"]


def _setup_agents_dir(root: Path, folders: list[str], empty_without_gitkeep: set[str] | None = None) -> Path:
    agents_dir = root / ".agents"
    agents_dir.mkdir(parents=True, exist_ok=True)
    gov_file = agents_dir / "governance.json"
    gov_file.write_text(json.dumps({"folders": ALLOWED_FOLDERS}), encoding="utf-8")

    skip_gitkeep = empty_without_gitkeep or set()
    for name in folders:
        folder = agents_dir / name
        folder.mkdir(exist_ok=True)
        if name not in skip_gitkeep:
            (folder / ".gitkeep").write_text("", encoding="utf-8")
    return agents_dir


class TestAgentsFolders(unittest.TestCase):
    def test_valid_nine_folders_pass(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            agents_dir = _setup_agents_dir(Path(tmp), ALLOWED_FOLDERS)
            issues = check_agents_folders(agents_dir)
            self.assertEqual(issues, [])

    def test_extra_tenth_folder_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            agents_dir = _setup_agents_dir(Path(tmp), ALLOWED_FOLDERS + ["extra-folder"])
            issues = check_agents_folders(agents_dir)
            self.assertTrue(any(lvl == "ERROR" and "extra-folder" in msg for lvl, msg in issues), issues)

    def test_missing_allowed_folder_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            agents_dir = _setup_agents_dir(Path(tmp), ALLOWED_FOLDERS[1:])
            issues = check_agents_folders(agents_dir)
            self.assertTrue(any(lvl == "ERROR" and "skills" in msg for lvl, msg in issues), issues)

    def test_empty_folder_without_gitkeep_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            agents_dir = _setup_agents_dir(Path(tmp), ALLOWED_FOLDERS, empty_without_gitkeep={"plugins"})
            issues = check_agents_folders(agents_dir)
            self.assertTrue(any(lvl == "ERROR" and "plugins" in msg and ".gitkeep" in msg for lvl, msg in issues), issues)

    def test_folder_with_only_ds_store_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            agents_dir = _setup_agents_dir(Path(tmp), ALLOWED_FOLDERS, empty_without_gitkeep={"plugins"})
            (agents_dir / "plugins" / ".DS_Store").write_text("", encoding="utf-8")
            issues = check_agents_folders(agents_dir)
            self.assertTrue(any(lvl == "ERROR" and "plugins" in msg and ".gitkeep" in msg for lvl, msg in issues), issues)

    def test_missing_context_folder_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            without_context = [f for f in ALLOWED_FOLDERS if f != "context"]
            agents_dir = _setup_agents_dir(Path(tmp), without_context)
            issues = check_agents_folders(agents_dir)
            self.assertTrue(any(lvl == "ERROR" and "context" in msg for lvl, msg in issues), issues)

    def test_symlinked_context_folder_passes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            without_context = [f for f in ALLOWED_FOLDERS if f != "context"]
            agents_dir = _setup_agents_dir(tmp_path, without_context)
            target_dir = tmp_path / "shared-context"
            target_dir.mkdir()
            (agents_dir / "context").symlink_to(target_dir)
            issues = check_agents_folders(agents_dir)
            self.assertEqual(issues, [])

    def test_workspace_agents_dir_is_compliant(self) -> None:
        issues = check_agents_folders(AGENTS_DIR)
        self.assertEqual(issues, [])


if __name__ == "__main__":
    unittest.main()
