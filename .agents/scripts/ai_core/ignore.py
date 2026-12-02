"""
AI Ignore SSOT synchronization (.agents/aiignore -> .cursorignore, .claudeignore, .qwenignore).
"""

import argparse
from typing import List, Tuple

from .config import (
    AIIGNORE_FILE,
    CLAUDEIGNORE_FILE,
    CURSORIGNORE_FILE,
    QWENIGNORE_FILE,
    WORKSPACE_ROOT,
)


def sync_aiignore() -> Tuple[bool, str]:
    """Synchronizes .agents/aiignore SSOT to .cursorignore, .claudeignore, and .qwenignore."""
    if not AIIGNORE_FILE.exists():
        return False, f"Source ignore file missing: {AIIGNORE_FILE.relative_to(WORKSPACE_ROOT)}"
    content = AIIGNORE_FILE.read_text(encoding="utf-8")
    CURSORIGNORE_FILE.write_text(content, encoding="utf-8")
    CLAUDEIGNORE_FILE.write_text(content, encoding="utf-8")
    QWENIGNORE_FILE.write_text(content, encoding="utf-8")
    return True, "Synced .agents/aiignore to .cursorignore, .claudeignore, and .qwenignore"


def check_aiignore_sync() -> Tuple[bool, List[str]]:
    """Checks whether .cursorignore, .claudeignore, and .qwenignore match .agents/aiignore."""
    mismatches = []
    if not AIIGNORE_FILE.exists():
        return False, [".agents/aiignore does not exist"]
    content = AIIGNORE_FILE.read_text(encoding="utf-8")
    for fpath in [CURSORIGNORE_FILE, CLAUDEIGNORE_FILE, QWENIGNORE_FILE]:
        if not fpath.exists():
            mismatches.append(f"{fpath.name} is missing")
        else:
            if fpath.read_text(encoding="utf-8") != content:
                mismatches.append(f"{fpath.name} is out of sync with .agents/aiignore")
    return (len(mismatches) == 0, mismatches)


def cmd_ignore(args: argparse.Namespace) -> None:
    action = getattr(args, "ignore_action", "sync")
    if action == "sync":
        ok, msg = sync_aiignore()
        if ok:
            print(f"[*] {msg}")
        else:
            print(f"❌ {msg}")
    elif action == "check":
        ok, diffs = check_aiignore_sync()
        if ok:
            print("✅ All AI ignore files (.cursorignore, .claudeignore, .qwenignore) are in sync with .agents/aiignore.")
        else:
            for diff in diffs:
                print(f"⚠️  {diff}")
