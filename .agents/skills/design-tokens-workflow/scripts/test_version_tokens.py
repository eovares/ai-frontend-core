#!/usr/bin/env python3
"""Unit tests for version_tokens.py."""

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

# Git exports GIT_DIR / GIT_INDEX_FILE to hooks; fixtures must not inherit them.
for _name in subprocess.run(["git", "rev-parse", "--local-env-vars"], capture_output=True, text=True, check=True).stdout.split():
    os.environ.pop(_name, None)

sys.path.insert(0, str(Path(__file__).resolve().parent))
import version_tokens as vt  # noqa: E402


def _git(cwd: Path, *args: str) -> str:
    r = subprocess.run(["git", *args], cwd=str(cwd), capture_output=True, text=True, check=True)
    return r.stdout.strip()


def _button_doc(bg: str = "{background.brand}", extra: dict | None = None, lc: dict | None = None) -> dict:
    btn: dict = {
        "$description": "Button component tokens.",
        "background": {
            "$type": "color",
            "default": {"$value": bg, "$description": "Primary fill."},
        },
    }
    if extra:
        btn.update(extra)
    if lc is not None:
        btn["$extensions"] = {vt.DEFAULT_NAMESPACE: lc}
    return {"button": btn}


class VersionTokensTests(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        _git(self.tmp, "init", "-b", "main")
        _git(self.tmp, "config", "user.name", "Test User")
        _git(self.tmp, "config", "user.email", "test@example.com")
        self.tokens = self.tmp / "tokens"
        (self.tokens / "components").mkdir(parents=True)
        self.btn_file = self.tokens / "components" / "button.tokens.json"

    def _write_btn(self, data: dict) -> None:
        self.btn_file.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")

    def _read_lc(self) -> dict:
        data = json.loads(self.btn_file.read_text(encoding="utf-8"))
        return data["button"]["$extensions"][vt.DEFAULT_NAMESPACE]

    def test_component_block_version_follows_lifecycle(self):
        doc = _button_doc(lc={"version": "0.2.0", "status": "draft", "updated": "2026-01-01"})
        doc["button"]["$extensions"]["org.example.component"] = {"name": "button", "version": "0.1.0"}
        self._write_btn(doc)
        args = ["--tokens", str(self.tokens)]

        self.assertEqual(vt.main(args + ["--check"]), 1)
        self.assertEqual(vt.main(args + ["--auto"]), 0)
        ext = json.loads(self.btn_file.read_text(encoding="utf-8"))["button"]["$extensions"]
        self.assertEqual(ext["org.example.component"], {"name": "button", "version": "0.2.0"})
        self.assertEqual(vt.main(args + ["--check"]), 0)

        # A bump against the base ref and a status change both carry over
        _git(self.tmp, "add", ".")
        _git(self.tmp, "commit", "-m", "base")
        data = json.loads(self.btn_file.read_text(encoding="utf-8"))
        data["button"]["background"]["default"]["$value"] = "{background.other}"
        self._write_btn(data)
        for extra, expected in ((["--auto"], "0.2.1"), (["--set-status", "button", "stable"], "1.0.0")):
            self.assertEqual(vt.main(args + extra), 0)
            ext = json.loads(self.btn_file.read_text(encoding="utf-8"))["button"]["$extensions"]
            self.assertEqual(ext[vt.DEFAULT_NAMESPACE]["version"], expected)
            self.assertEqual(ext["org.example.component"]["version"], expected)

    def test_component_block_is_never_created(self):
        self._write_btn(_button_doc())
        self.assertEqual(vt.main(["--tokens", str(self.tokens), "--auto"]), 0)
        ext = json.loads(self.btn_file.read_text(encoding="utf-8"))["button"]["$extensions"]
        self.assertEqual(list(ext), [vt.DEFAULT_NAMESPACE])

    def test_initializes_new_component_at_0_1_0_draft(self):
        self._write_btn(_button_doc())
        rc = vt.main(["--tokens", str(self.tokens), "--auto"])
        self.assertEqual(rc, 0)
        lc = self._read_lc()
        self.assertEqual(lc["version"], "0.1.0")
        self.assertEqual(lc["status"], "draft")
        self.assertRegex(lc["updated"], r"^\d{4}-\d{2}-\d{2}$")

    def test_draft_value_edit_bumps_patch_and_addition_bumps_minor_idempotently(self):
        self._write_btn(_button_doc(lc={"version": "0.1.0", "status": "draft", "updated": "2026-12-01"}))
        _git(self.tmp, "add", ".")
        _git(self.tmp, "commit", "-m", "init")
        _git(self.tmp, "checkout", "-b", "feature/button-tweak")

        # Value change -> patch 0.1.1
        self._write_btn(_button_doc(bg="{background.brand.hover}", lc={"version": "0.1.0", "status": "draft", "updated": "2026-12-01"}))
        self.assertEqual(vt.main(["--tokens", str(self.tokens), "--check"]), 1)
        self.assertEqual(vt.main(["--tokens", str(self.tokens), "--auto"]), 0)
        self.assertEqual(self._read_lc()["version"], "0.1.1")
        self.assertEqual(vt.main(["--tokens", str(self.tokens), "--check"]), 0)

        # Adding a token on the same branch -> 0.2.0, and running --auto twice is idempotent
        data = json.loads(self.btn_file.read_text(encoding="utf-8"))
        data["button"]["radius"] = {"$type": "dimension", "$value": "{radius.control}"}
        self._write_btn(data)
        self.assertEqual(vt.main(["--tokens", str(self.tokens), "--auto"]), 0)
        self.assertEqual(self._read_lc()["version"], "0.2.0")
        self.assertEqual(vt.main(["--tokens", str(self.tokens), "--auto"]), 0)
        self.assertEqual(self._read_lc()["version"], "0.2.0")

    def test_draft_removal_stays_0_x_minor_not_1_0_0(self):
        self._write_btn(
            _button_doc(
                extra={"radius": {"$type": "dimension", "$value": "{radius.control}"}},
                lc={"version": "0.2.0", "status": "draft", "updated": "2026-12-01"},
            )
        )
        _git(self.tmp, "add", ".")
        _git(self.tmp, "commit", "-m", "init")
        _git(self.tmp, "checkout", "-b", "feature/remove-radius")

        self._write_btn(_button_doc(lc={"version": "0.2.0", "status": "draft", "updated": "2026-12-01"}))
        self.assertEqual(vt.main(["--tokens", str(self.tokens), "--auto"]), 0)
        self.assertEqual(self._read_lc()["version"], "0.3.0")

    def test_set_status_stable_graduates_to_1_0_0_and_enforces_semver_on_changes(self):
        self._write_btn(
            _button_doc(
                extra={"radius": {"$type": "dimension", "$value": "{radius.control}"}},
                lc={"version": "0.3.0", "status": "draft", "updated": "2026-12-01"},
            )
        )
        self.assertEqual(vt.main(["--tokens", str(self.tokens), "--set-status", "button", "stable"]), 0)
        lc = self._read_lc()
        self.assertEqual(lc["version"], "1.0.0")
        self.assertEqual(lc["status"], "stable")

        # Demoting stable -> draft fails without --force
        self.assertEqual(vt.main(["--tokens", str(self.tokens), "--set-status", "button", "draft"]), 2)

        _git(self.tmp, "add", ".")
        _git(self.tmp, "commit", "-m", "stable 1.0.0")
        _git(self.tmp, "checkout", "-b", "feature/breaking")

        # Removing a token in stable bumps major -> 2.0.0
        self._write_btn(_button_doc(lc={"version": "1.0.0", "status": "stable", "updated": "2026-12-01"}))
        self.assertEqual(vt.main(["--tokens", str(self.tokens), "--auto"]), 0)
        self.assertEqual(self._read_lc()["version"], "2.0.0")

    def test_set_status_deprecated_sets_native_dtcg_deprecated(self):
        self._write_btn(_button_doc(lc={"version": "1.0.0", "status": "stable", "updated": "2026-12-01"}))
        rc = vt.main([
            "--tokens", str(self.tokens),
            "--set-status", "button", "deprecated",
            "--reason", "Use action-button instead.",
        ])
        self.assertEqual(rc, 0)
        data = json.loads(self.btn_file.read_text(encoding="utf-8"))
        self.assertEqual(data["button"]["$deprecated"], "Use action-button instead.")
        self.assertEqual(data["button"]["$extensions"][vt.DEFAULT_NAMESPACE]["status"], "deprecated")
        self.assertEqual(data["button"]["$extensions"][vt.DEFAULT_NAMESPACE]["version"], "1.0.0")

    def test_four_tier_document_root_disambiguation_and_tier_aware_rollup(self):
        (self.tokens / "base").mkdir(parents=True)
        (self.tokens / "semantic").mkdir(parents=True)
        (self.tokens / "themes" / "brands").mkdir(parents=True)

        base_color = self.tokens / "base" / "color.tokens.json"
        sem_color = self.tokens / "semantic" / "color.tokens.json"
        sea_brand = self.tokens / "themes" / "brands" / "sea.tokens.json"

        base_color.write_text(json.dumps({
            "color": {
                "$type": "color",
                "blue": {"500": {"$value": {"colorSpace": "srgb", "components": [0.1, 0.3, 0.7], "hex": "#1a4db3"}}},
                "legacy": {"100": {"$value": {"colorSpace": "srgb", "components": [0.9, 0.9, 0.9], "hex": "#e6e6e6"}}},
            }
        }), encoding="utf-8")
        sem_color.write_text(json.dumps({
            "surface": {"$type": "color", "default": {"$value": "{color.blue.500}"}},
            "text": {"$type": "color", "default": {"$value": "{color.blue.500}"}},
        }), encoding="utf-8")
        sea_brand.write_text(json.dumps({
            "brand": {"$type": "color", "light": {"fill": {"$value": "{color.blue.500}"}}},
        }), encoding="utf-8")

        self.assertEqual(vt.main(["--tokens", str(self.tokens), "--auto"]), 0)
        sem_data = json.loads(sem_color.read_text(encoding="utf-8"))
        sea_data = json.loads(sea_brand.read_text(encoding="utf-8"))
        self.assertEqual(sem_data["$extensions"][vt.DEFAULT_NAMESPACE]["version"], "0.1.0")
        self.assertEqual(sea_data["$extensions"][vt.DEFAULT_NAMESPACE]["version"], "0.1.0")

        # Ambiguous bare "color" fails with exit 2; qualified targets succeed
        self.assertEqual(vt.main(["--tokens", str(self.tokens), "--set-status", "color", "stable"]), 2)
        self.assertEqual(vt.main(["--tokens", str(self.tokens), "--set-status", "foundations/color", "stable"]), 0)
        self.assertEqual(vt.main(["--tokens", str(self.tokens), "--set-status", "semantics/color", "stable"]), 0)

        _git(self.tmp, "add", ".")
        _git(self.tmp, "commit", "-m", "4 tiers stable")
        _git(self.tmp, "checkout", "-b", "feature/base-cleanup")

        # Removing an unused base token bumps foundations module major (2.0.0) but rollup stays minor
        bc = json.loads(base_color.read_text(encoding="utf-8"))
        del bc["color"]["legacy"]
        base_color.write_text(json.dumps(bc), encoding="utf-8")
        self.assertEqual(vt.main(["--tokens", str(self.tokens), "--auto"]), 0)
        self.assertEqual(json.loads(base_color.read_text(encoding="utf-8"))["color"]["$extensions"][vt.DEFAULT_NAMESPACE]["version"], "2.0.0")

        # Verify rollup caps private foundations change at minor (1.0.0 -> 1.1.0)
        from io import StringIO
        from contextlib import redirect_stdout
        buf = StringIO()
        with redirect_stdout(buf):
            rc = vt.main(["--tokens", str(self.tokens), "--rollup", "--package-version", "1.0.0", "--format", "json"])
        self.assertEqual(rc, 0)
        rollup_base = json.loads(buf.getvalue())
        self.assertEqual(rollup_base["recommended_bump"], "minor")
        self.assertEqual(rollup_base["next_package_version"], "1.1.0")

        # Removing a stable semantic token triggers global major (1.0.0 -> 2.0.0)
        sc = json.loads(sem_color.read_text(encoding="utf-8"))
        del sc["text"]
        sem_color.write_text(json.dumps(sc), encoding="utf-8")
        buf2 = StringIO()
        with redirect_stdout(buf2):
            rc = vt.main(["--tokens", str(self.tokens), "--rollup", "--package-version", "1.0.0", "--format", "json"])
        self.assertEqual(rc, 0)
        rollup_sem = json.loads(buf2.getvalue())
        self.assertEqual(rollup_sem["recommended_bump"], "major")
        self.assertEqual(rollup_sem["next_package_version"], "2.0.0")


if __name__ == "__main__":
    unittest.main()
