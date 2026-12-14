import argparse
import contextlib
import hashlib
import io
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = ROOT / ".agents" / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from test_agents_manager import _git, mgr  # noqa: E402

SNAPSHOTS_DIR = ROOT / "tests" / "snapshots"
PROFILES_PATH = ROOT / ".agents" / "profiles.json"

GENERATED_FILES = (
    "AGENTS.md",
    "CLAUDE.md",
    "GEMINI.md",
    "QWEN.md",
    ".cursorrules",
    ".windsurfrules",
    ".github/copilot-instructions.md",
    ".vscode/mcp.json",
    ".mcp.json",
    "opencode.json",
    ".qwen/settings.json",
    ".cursorignore",
    ".claudeignore",
    ".qwenignore",
)


def _load_profiles() -> list[str]:
    data = json.loads(PROFILES_PATH.read_text(encoding="utf-8"))
    return sorted(data.get("profiles", data).keys())


def _init_temp_repo(repo: Path) -> None:
    repo.mkdir(parents=True, exist_ok=True)
    assert _git(repo, "init", "-q").returncode == 0
    _git(repo, "config", "user.name", "Test User")
    _git(repo, "config", "user.email", "test@example.com")
    (repo / "README.md").write_text("# Temp Repo\n", encoding="utf-8")
    _git(repo, "add", ".")
    assert _git(repo, "commit", "-q", "-m", "init").returncode == 0


def _capture_repo_state(repo: Path) -> dict:
    """Capture a deterministic snapshot of managed files and generated file hashes."""
    files: list[str] = []
    hashes: dict[str, str] = {}

    for path in sorted(repo.rglob("*")):
        rel = path.relative_to(repo).as_posix()
        if rel == ".git" or rel.startswith(".git/"):
            continue
        if path.is_dir() and not path.is_symlink():
            continue
        files.append(rel)

    for rel in GENERATED_FILES:
        target = repo / rel
        if target.exists():
            content = target.read_bytes()
            hashes[rel] = hashlib.sha256(content).hexdigest()

    return {"files": files, "generated_hashes": hashes}


def _run_attach(repo: Path, profile: str) -> None:
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        mgr.cmd_attach(
            argparse.Namespace(
                target=str(repo),
                mode="copy",
                profile=profile,
                force=False,
                allow_non_git=False,
                no_hook=False,
            )
        )


def _run_sync(repo: Path) -> None:
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        mgr.cmd_pull(
            argparse.Namespace(
                target=str(repo),
                all=False,
                git_pull=False,
                profile=None,
                force=False,
            )
        )


class TestAttachAndSyncSnapshots(unittest.TestCase):
    def test_attach_and_sync_match_snapshots_per_profile(self) -> None:
        profiles = _load_profiles()
        self.assertGreater(len(profiles), 0)

        prev_cfg_env = os.environ.get("AI_CORE_CONFIG_FILE")
        try:
            for profile in profiles:
                with self.subTest(profile=profile):
                    with tempfile.TemporaryDirectory() as tmp_str:
                        base_tmp = Path(tmp_str)
                        os.environ["AI_CORE_CONFIG_FILE"] = str(base_tmp / "ai-core-config.json")
                        repo = base_tmp / "repo"
                        _init_temp_repo(repo)

                        _run_attach(repo, profile)
                        attach_state = _capture_repo_state(repo)
                        attach_snap_path = SNAPSHOTS_DIR / "attach" / f"{profile}.json"
                        self.assertTrue(
                            attach_snap_path.exists(),
                            f"Missing attach snapshot for profile {profile}: {attach_snap_path}",
                        )
                        expected_attach = json.loads(attach_snap_path.read_text(encoding="utf-8"))
                        self.assertEqual(attach_state, expected_attach)

                        _run_sync(repo)
                        sync_state = _capture_repo_state(repo)
                        sync_snap_path = SNAPSHOTS_DIR / "sync" / f"{profile}.json"
                        self.assertTrue(
                            sync_snap_path.exists(),
                            f"Missing sync snapshot for profile {profile}: {sync_snap_path}",
                        )
                        expected_sync = json.loads(sync_snap_path.read_text(encoding="utf-8"))
                        self.assertEqual(sync_state, expected_sync)
        finally:
            if prev_cfg_env is None:
                os.environ.pop("AI_CORE_CONFIG_FILE", None)
            else:
                os.environ["AI_CORE_CONFIG_FILE"] = prev_cfg_env

    def test_attach_and_sync_are_repeatable(self) -> None:
        prev_cfg_env = os.environ.get("AI_CORE_CONFIG_FILE")
        with tempfile.TemporaryDirectory() as tmp_str:
            base_tmp = Path(tmp_str)
            os.environ["AI_CORE_CONFIG_FILE"] = str(base_tmp / "ai-core-config.json")
            repo = base_tmp / "repo"
            _init_temp_repo(repo)
            try:
                _run_attach(repo, "minimal")
                first_attach = _capture_repo_state(repo)
                _run_attach(repo, "minimal")
                second_attach = _capture_repo_state(repo)
                self.assertEqual(first_attach, second_attach)

                _run_sync(repo)
                first_sync = _capture_repo_state(repo)
                _run_sync(repo)
                second_sync = _capture_repo_state(repo)
                self.assertEqual(first_sync, second_sync)
            finally:
                if prev_cfg_env is None:
                    os.environ.pop("AI_CORE_CONFIG_FILE", None)
                else:
                    os.environ["AI_CORE_CONFIG_FILE"] = prev_cfg_env


if __name__ == "__main__":
    unittest.main()
