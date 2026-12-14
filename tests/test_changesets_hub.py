"""Tests for hub private Changesets configuration and version sync (Issue #70)."""

from __future__ import annotations

import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class TestChangesetsHubConfig(unittest.TestCase):
    def test_package_json_is_private_and_matches_core_json(self) -> None:
        pkg_path = ROOT / "package.json"
        self.assertTrue(pkg_path.exists(), "package.json must exist at repo root")
        pkg = json.loads(pkg_path.read_text(encoding="utf-8"))
        self.assertTrue(pkg.get("private"), "package.json must be private: true")
        self.assertIn("version", pkg)

        core = json.loads((ROOT / ".agents" / "core.json").read_text(encoding="utf-8"))
        self.assertEqual(pkg["version"], core["version"])

    def test_changeset_config_is_private_and_no_changelog(self) -> None:
        cfg_path = ROOT / ".changeset" / "config.json"
        self.assertTrue(cfg_path.exists(), ".changeset/config.json must exist")
        cfg = json.loads(cfg_path.read_text(encoding="utf-8"))
        self.assertIs(cfg.get("changelog"), False)
        self.assertEqual(
            cfg.get("privatePackages"),
            {"version": True, "tag": True},
        )
        self.assertFalse((ROOT / ".changeset" / "pre.json").exists())

    def test_sync_version_script_updates_core_and_changelog(self) -> None:
        script_path = ROOT / ".agents" / "scripts" / "sync-version.py"
        self.assertTrue(script_path.exists(), "sync-version.py must exist")

        with tempfile.TemporaryDirectory() as tmp:
            tmp_root = Path(tmp)
            (tmp_root / ".agents").mkdir()
            (tmp_root / "package.json").write_text(
                json.dumps({"name": "ai-frontend-core", "version": "1.2.3", "private": True}),
                encoding="utf-8",
            )
            (tmp_root / ".agents" / "core.json").write_text(
                json.dumps({"name": "frontend", "version": "1.0.0"}),
                encoding="utf-8",
            )
            (tmp_root / "CHANGELOG.md").write_text(
                "# Changelog\n\n## [Unreleased]\n\n### Added\n\n- Test entry.\n",
                encoding="utf-8",
            )

            result = subprocess.run(
                [sys.executable, str(script_path), "--root", str(tmp_root)],
                cwd=ROOT,
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(result.returncode, 0, msg=result.stderr or result.stdout)

            updated_core = json.loads(
                (tmp_root / ".agents" / "core.json").read_text(encoding="utf-8")
            )
            self.assertEqual(updated_core["version"], "1.2.3")

            updated_changelog = (tmp_root / "CHANGELOG.md").read_text(encoding="utf-8")
            self.assertIn("## [1.2.3]", updated_changelog)
            self.assertIn("- Test entry.", updated_changelog)

    def test_check_document_locations_allows_changeset_markdown(self) -> None:
        sys.path.insert(0, str(ROOT / ".agents" / "scripts"))
        import importlib

        cdl = importlib.import_module("check-document-locations")
        with tempfile.TemporaryDirectory() as tmp:
            tmp_root = Path(tmp)
            (tmp_root / ".changeset").mkdir()
            original = cdl.tracked_files
            cdl.tracked_files = lambda _root: [".changeset/funny-foxes-jump.md", ".changeset/README.md"]
            try:
                self.assertEqual(cdl.problems(tmp_root), [])
            finally:
                cdl.tracked_files = original

    def test_release_workflow_exists_and_is_configured(self) -> None:
        workflow_path = ROOT / ".github" / "workflows" / "release.yml"
        self.assertTrue(workflow_path.exists(), ".github/workflows/release.yml must exist")
        content = workflow_path.read_text(encoding="utf-8")
        self.assertIn("contents: write", content)
        self.assertIn("pull-requests: write", content)
        self.assertIn("changesets/action@a45c4d594aa4e2c509dc14a9f2b3b67ba3780d0d", content)
        self.assertNotIn("@latest", content)
        self.assertIn("npm run release:version", content)
        self.assertIn("npm run release:tag", content)

    def test_release_workflow_version_is_single_command(self) -> None:
        workflow_path = ROOT / ".github" / "workflows" / "release.yml"
        content = workflow_path.read_text(encoding="utf-8")
        version_lines = [
            line.strip()
            for line in content.splitlines()
            if line.strip().startswith("version:")
        ]
        self.assertEqual(len(version_lines), 1, "Expected exactly one version: input")
        version_cmd = version_lines[0].split("version:", 1)[1].strip()
        for op in ("&&", "||", ";", "|"):
            self.assertNotIn(
                op,
                version_cmd,
                f"changesets/action runs version without a shell; found {op!r} in {version_cmd!r}",
            )

        pkg = json.loads((ROOT / "package.json").read_text(encoding="utf-8"))
        scripts = pkg.get("scripts", {})
        self.assertIn("release:version", scripts)
        self.assertIn("@changesets/cli@3.2.0 version", scripts["release:version"])
        self.assertIn("npm run version", scripts["release:version"])

    def test_release_workflow_publish_is_single_command(self) -> None:
        workflow_path = ROOT / ".github" / "workflows" / "release.yml"
        content = workflow_path.read_text(encoding="utf-8")
        publish_lines = [
            line.strip()
            for line in content.splitlines()
            if line.strip().startswith("publish:")
        ]
        self.assertEqual(len(publish_lines), 1, "Expected exactly one publish: input")
        publish_cmd = publish_lines[0].split("publish:", 1)[1].strip()
        for op in ("&&", "||", ";", "|"):
            self.assertNotIn(
                op,
                publish_cmd,
                f"changesets/action runs publish without a shell; found {op!r} in {publish_cmd!r}",
            )

        pkg = json.loads((ROOT / "package.json").read_text(encoding="utf-8"))
        scripts = pkg.get("scripts", {})
        self.assertIn("release:tag", scripts)
        self.assertIn("@changesets/cli@3.2.0 tag", scripts["release:tag"])
        self.assertIn("git push --follow-tags", scripts["release:tag"])

    def test_missing_changeset_workflow_exists_and_is_non_blocking(self) -> None:
        workflow_path = ROOT / ".github" / "workflows" / "changeset-check.yml"
        self.assertTrue(workflow_path.exists(), ".github/workflows/changeset-check.yml must exist")
        content = workflow_path.read_text(encoding="utf-8")
        self.assertIn("pull_request:", content)
        self.assertIn("::warning", content)
        self.assertNotIn("exit 1", content)
        self.assertIn("BASE_REF: ${{ github.base_ref }}", content)
        run_section = content.split("run:", 1)[1]
        self.assertNotIn("${{ github.base_ref }}", run_section)

    @staticmethod
    def _has_first_release_record(root: Path) -> bool:
        changeset_dir = root / ".changeset"
        changeset_files = [
            p for p in changeset_dir.glob("*.md") if p.name != "README.md"
        ]
        if changeset_files:
            combined = "\n".join(p.read_text(encoding="utf-8") for p in changeset_files)
            if '"ai-frontend-core": minor' in combined:
                return True

        changelog_path = root / "CHANGELOG.md"
        if changelog_path.exists():
            changelog = changelog_path.read_text(encoding="utf-8")
            if re.search(r"^## \[1\.1\.0\] - \d{4}-\d{2}-\d{2}$", changelog, re.MULTILINE):
                return True

        return False

    def test_first_release_changeset_exists(self) -> None:
        self.assertTrue(
            self._has_first_release_record(ROOT),
            "Either a .changeset/*.md file for 1.1.0 or a dated ## [1.1.0] section in CHANGELOG.md must exist",
        )

    def test_first_release_record_requires_changeset_or_changelog(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_root = Path(tmp)
            (tmp_root / ".changeset").mkdir()
            (tmp_root / "CHANGELOG.md").write_text("# Changelog\n\n## [Unreleased]\n", encoding="utf-8")
            self.assertFalse(self._has_first_release_record(tmp_root))

            (tmp_root / "CHANGELOG.md").write_text(
                "# Changelog\n\n## [Unreleased]\n\n## [1.1.0] - 2026-12-14\n\n### Added\n- Initial release.\n",
                encoding="utf-8",
            )
            self.assertTrue(self._has_first_release_record(tmp_root))


if __name__ == "__main__":
    unittest.main()
