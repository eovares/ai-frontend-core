#!/usr/bin/env python3
"""Deterministic context-link synchronizer for docs/adr/, .agents/context/, and AGENTS.md.

Checks whether markdown files in `docs/adr/` and `.agents/context/` are linked from
local `AGENTS.md`, and optionally appends missing links without duplicating existing ones.

Usage:
  sync_context.py --check [--repo PATH]   exit 1 if any context/ADR file is unlinked
  sync_context.py --sync  [--repo PATH]   append missing links to AGENTS.md

Standard library only. Python 3.9+.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import List, Optional


def discover_docs(root: Path) -> List[str]:
    """Return relative paths of markdown files in docs/adr/ and .agents/context/."""
    found: List[str] = []
    for folder in ("docs/adr", ".agents/context"):
        d = root / folder
        if not d.is_dir():
            continue
        for p in sorted(d.glob("*.md")):
            if p.is_file() and p.name.lower() != "readme.md":
                found.append(p.relative_to(root).as_posix())
    return found


def missing_links(root: Path) -> List[str]:
    docs = discover_docs(root)
    if not docs:
        return []
    agents_md = root / "AGENTS.md"
    content = agents_md.read_text(encoding="utf-8") if agents_md.is_file() else ""
    return [rel for rel in docs if rel not in content]


def sync_links(root: Path) -> List[str]:
    missing = missing_links(root)
    if not missing:
        return []
    agents_md = root / "AGENTS.md"
    content = agents_md.read_text(encoding="utf-8") if agents_md.is_file() else "# AGENTS.md\n"
    section_header = "## Context & Decisions"
    new_lines = [f"- [{Path(rel).name}](./{rel})" for rel in missing]
    if section_header not in content:
        if not content.endswith("\n"):
            content += "\n"
        content += f"\n{section_header}\n\n" + "\n".join(new_lines) + "\n"
    else:
        if not content.endswith("\n"):
            content += "\n"
        content += "\n".join(new_lines) + "\n"
    agents_md.write_text(content, encoding="utf-8")
    return missing


def main(argv: Optional[List[str]] = None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    mode = p.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true", help="Report unlinked ADR/context files.")
    mode.add_argument("--sync", action="store_true", help="Append missing links to AGENTS.md.")
    p.add_argument("--repo", help="Target repository path (defaults to cwd).")
    args = p.parse_args(argv)

    root = Path(args.repo).expanduser().resolve() if args.repo else Path.cwd().resolve()
    if args.check:
        missing = missing_links(root)
        if not missing:
            print("in sync: all ADR and context files are linked in AGENTS.md")
            return 0
        for rel in missing:
            print(f"unlinked: {rel}")
        return 1

    added = sync_links(root)
    if not added:
        print("in sync: no missing links")
        return 0
    for rel in added:
        print(f"linked: {rel}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
