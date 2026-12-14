#!/usr/bin/env python3
"""Sync package.json version into .agents/core.json and release CHANGELOG.md."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

HUB_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(HUB_ROOT / ".agents" / "scripts"))

from ai_core.changelog import release_changelog  # noqa: E402


def sync_version(root: Path) -> str:
    """Copy package.json version into .agents/core.json and release CHANGELOG.md."""
    pkg = json.loads((root / "package.json").read_text(encoding="utf-8"))
    version = str(pkg["version"]).strip()

    core_path = root / ".agents" / "core.json"
    core = json.loads(core_path.read_text(encoding="utf-8"))
    core["version"] = version
    core_path.write_text(json.dumps(core, indent=2) + "\n", encoding="utf-8")

    release_changelog(changelog_path=root / "CHANGELOG.md", version=version, bump_core=False)
    return version


def main() -> int:
    parser = argparse.ArgumentParser(description="Sync package.json version to core.json and CHANGELOG.md.")
    parser.add_argument("--root", type=Path, default=HUB_ROOT, help="Repository root (defaults to hub root).")
    args = parser.parse_args()
    version = sync_version(args.root.resolve())
    print(f"Synced version {version} to .agents/core.json and CHANGELOG.md.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
