#!/usr/bin/env python3
"""Check that Markdown documents live in the locations defined by .agents/instructions/document-locations.md.

Reports Markdown files tracked by Git outside the allowed folders, and top-level
folders with names that break the rules (spaces, or planning folders that belong
under spec/<feature>/). Exits 1 when anything is reported, so it can run in CI.
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

_GOV_PATH = Path(__file__).resolve().parents[1] / "governance.json"
_GOV = json.loads(_GOV_PATH.read_text(encoding="utf-8"))["documentTypes"]

ALLOWED_DIRS = tuple(_GOV["allowedDirs"])
# Generated or third-party output: never reported.
IGNORED_PREFIXES = (
    "node_modules/", "vendor/", "dist/", "build/", "coverage/", "storybook-static/",
    ".next/", ".turbo/", ".git/",
)
# Directory READMEs are allowed anywhere; PACKAGE_README is kept for monorepo roots.
PACKAGE_README = re.compile(r"^(packages|apps|libs)/[^/]+/README\.md$")
ALLOWED_ROOT_FILES = set(_GOV["allowedRootFiles"])
FORBIDDEN_TOP_LEVEL = set(_GOV["forbiddenTopLevel"])
ALLOWED_DOCS_FOLDERS = {
    "guides", "reference", "architecture", "adr", "product", "tutorials", "archive", "images",
}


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
        if path.startswith(IGNORED_PREFIXES) or path.endswith("/README.md") or PACKAGE_README.match(path):
            continue
        if not path.startswith(ALLOWED_DIRS):
            found.append(f"{path}: outside the allowed folders (see .agents/instructions/document-locations.md)")
    for entry in sorted(root.iterdir()):
        if entry.name.startswith("."):
            continue
        if " " in entry.name:
            found.append(f"{entry.name}/: folder name contains spaces")
        if entry.is_dir() and entry.name in FORBIDDEN_TOP_LEVEL:
            found.append(f"{entry.name}/: not an allowed location; use spec/<feature>/, docs/ or .agents/context/")
    found.extend(_docs_type_problems(root, tracked_files(root)))
    return found


def _docs_type_problems(root: Path, tracked: list[str]) -> list[str]:
    issues: list[str] = []
    docs_dir = root / "docs"
    if not docs_dir.is_dir():
        return issues
    for entry in sorted(docs_dir.iterdir()):
        if entry.name.startswith("."):
            continue
        if entry.is_dir() and entry.name not in ALLOWED_DOCS_FOLDERS:
            issues.append(f"docs/{entry.name}/: unapproved folder under docs/ (allowed: {', '.join(sorted(ALLOWED_DOCS_FOLDERS))})")
    index_cache: dict[str, str] = {}
    for path in tracked:
        if not path.startswith("docs/") or not path.endswith(".md"):
            continue
        parts = path.split("/")
        if len(parts) == 2:
            if parts[1] != "README.md":
                issues.append(f"{path}: flat Markdown file under docs/; move to a typed folder")
            continue
        folder = parts[1]
        if folder not in ALLOWED_DOCS_FOLDERS:
            issues.append(f"{path}: under unapproved docs/ folder docs/{folder}/")
            continue
        if parts[-1] == "README.md":
            continue
        index_path = docs_dir / folder / "README.md"
        if folder not in index_cache:
            index_cache[folder] = index_path.read_text(encoding="utf-8") if index_path.exists() else ""
        if parts[-1] not in index_cache[folder]:
            issues.append(f"{path}: missing from docs/{folder}/README.md index")
    return issues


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
