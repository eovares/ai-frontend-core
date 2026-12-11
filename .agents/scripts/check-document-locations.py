#!/usr/bin/env python3
"""Check that Markdown documents live in the locations defined by docs/document-locations.md.

Reports Markdown files tracked by Git outside the allowed folders, and top-level
folders with names that break the rules (spaces, or planning folders that belong
under spec/<feature>/). Exits 1 when anything is reported, so it can run in CI.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ALLOWED_DIRS = ("docs/", "spec/", "openspec/", ".agents/", "sandbox/", "tests/", "templates/", ".github/")
ALLOWED_ROOT_FILES = {
    "README.md", "AGENTS.md", "CLAUDE.md", "GEMINI.md", "QWEN.md",
    "CHANGELOG.md", "LICENSE.md", "NOTICE.md",
}
FORBIDDEN_TOP_LEVEL = {"plan", "ways-of-work", "codebase"}


def tracked_files(root: Path) -> list[str]:
    result = subprocess.run(["git", "ls-files"], cwd=root, capture_output=True, text=True, check=True)
    return [line for line in result.stdout.splitlines() if line]


def problems(root: Path) -> list[str]:
    found: list[str] = []
    for path in tracked_files(root):
        if not path.endswith(".md"):
            continue
        if "/" not in path:
            if path not in ALLOWED_ROOT_FILES:
                found.append(f"{path}: root Markdown file; move it to docs/ or use an allowed name")
            continue
        if not path.startswith(ALLOWED_DIRS):
            found.append(f"{path}: outside the allowed folders (see docs/document-locations.md)")
    for entry in sorted(root.iterdir()):
        if entry.name.startswith("."):
            continue
        if " " in entry.name:
            found.append(f"{entry.name}/: folder name contains spaces")
        if entry.is_dir() and entry.name in FORBIDDEN_TOP_LEVEL:
            found.append(f"{entry.name}/: not an allowed location; use spec/<feature>/, docs/ or .agents/context/")
    return found


def main() -> int:
    root = Path(__file__).resolve().parents[2]
    issues = problems(root)
    if not issues:
        print("Document locations OK.")
        return 0
    for issue in issues:
        print(f"[FAIL] {issue}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
