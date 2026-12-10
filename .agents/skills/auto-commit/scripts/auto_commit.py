#!/usr/bin/env python3
"""Deterministic, IP-safe Conventional Commit helper for any repository.

Checks git status, optionally runs detected project checks, stages tracked/untracked
non-ignored files surgically (never `git add .`), and creates a local Conventional Commit.
Never runs `git push`.

Usage:
  auto_commit.py --check                   report pending changes (exit 1 if dirty)
  auto_commit.py --dry-run                 preview staged files and commit message
  auto_commit.py [--message MSG]           stage and commit locally
  auto_commit.py --skip-checks             skip project test/lint auto-detection
  auto_commit.py --only PATH [--only ...]  restrict to these repo-relative paths

Standard library only. Python 3.9+.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path
from typing import List, Optional, Tuple


def git(cwd: Path, *args: str) -> Tuple[int, str]:
    r = subprocess.run(["git", *args], cwd=str(cwd), capture_output=True, text=True)
    return r.returncode, (r.stdout or r.stderr).strip()


def repo_root(start: Path) -> Optional[Path]:
    rc, out = git(start, "rev-parse", "--show-toplevel")
    return Path(out) if rc == 0 and out else None


def normalize_rel(root: Path, raw: str) -> str:
    """Return a repo-relative POSIX path; absolute paths are made relative to root."""
    path = Path(raw)
    if path.is_absolute():
        try:
            path = path.resolve().relative_to(root.resolve())
        except ValueError:
            return ""
    return Path(*path.parts).as_posix()


def pending_files(root: Path) -> List[str]:
    """Return relative paths of modified/untracked files visible to git status."""
    # Read raw stdout: git()'s strip() would eat the leading space of " M path" lines.
    r = subprocess.run(["git", "status", "--porcelain", "-uall"], cwd=str(root),
                       capture_output=True, text=True)
    if r.returncode != 0 or not r.stdout:
        return []
    files: List[str] = []
    for line in r.stdout.splitlines():
        if len(line) < 4:
            continue
        path = line[3:].strip()
        if " -> " in path:
            path = path.split(" -> ", 1)[1].strip()
        if path.startswith('"') and path.endswith('"'):
            path = path[1:-1]
        if path:
            files.append(path)
    return files


def infer_commit_message(files: List[str]) -> str:
    """Infer a concise Conventional Commit message from changed file paths."""
    if not files:
        return "chore: update workspace files"
    scopes = set()
    has_docs = all(f.endswith(".md") or f.startswith("docs/") for f in files)
    has_tests = all("test" in f.lower() for f in files)
    for f in files:
        parts = Path(f).parts
        if parts[0] in ("src", "packages", "apps") and len(parts) > 1:
            scopes.add(parts[1])
        elif parts[0] == ".agents" and len(parts) > 1:
            scopes.add(parts[1])
        elif parts[0] in ("tokens", "docs", "tests"):
            scopes.add(parts[0])
    scope_str = f"({sorted(scopes)[0]})" if len(scopes) == 1 else ""
    if has_docs:
        ctype = "docs"
    elif has_tests:
        ctype = "test"
    else:
        ctype = "chore"
    noun = files[0] if len(files) == 1 else f"{len(files)} files"
    return f"{ctype}{scope_str}: update {noun}"


def run_project_checks(root: Path) -> Tuple[bool, str]:
    """Run lightweight project checks if package.json test script exists."""
    pkg = root / "package.json"
    if pkg.is_file():
        try:
            data = json.loads(pkg.read_text(encoding="utf-8"))
            scripts = data.get("scripts", {})
            if isinstance(scripts, dict) and "test" in scripts:
                r = subprocess.run(["npm", "test", "--silent"], cwd=str(root), capture_output=True, text=True)
                if r.returncode != 0:
                    return False, (r.stdout + "\n" + r.stderr).strip()[-400:]
        except (OSError, ValueError):
            pass
    return True, "ok"


def main(argv: Optional[List[str]] = None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--check", action="store_true", help="Report pending files only; exit 1 if dirty.")
    p.add_argument("--dry-run", action="store_true", help="Preview files and commit message without committing.")
    p.add_argument("--message", "-m", help="Explicit Conventional Commit message.")
    p.add_argument("--skip-checks", action="store_true", help="Skip running project test checks.")
    p.add_argument("--repo", help="Target repository path (defaults to cwd).")
    p.add_argument("--only", action="append", default=[], metavar="PATH",
                   help="Limit staging to this repo-relative path (repeatable).")
    args = p.parse_args(argv)

    start = Path(args.repo).expanduser().resolve() if args.repo else Path.cwd().resolve()
    root = repo_root(start)
    if root is None:
        print(f"error: not a git repository: {start}", file=sys.stderr)
        return 1

    files = pending_files(root)
    if args.only:
        wanted = {normalize_rel(root, p) for p in args.only}
        files = [f for f in files if f in wanted]
    if not files:
        print("clean: nothing to commit")
        return 0

    if args.check:
        for f in files:
            print(f"pending: {f}")
        return 1

    msg = args.message.strip() if args.message else infer_commit_message(files)
    if args.dry_run:
        print(f"dry-run message: {msg}")
        for f in files:
            print(f"  stage: {f}")
        return 0

    if not args.skip_checks:
        ok, detail = run_project_checks(root)
        if not ok:
            print(f"error: project checks failed:\n{detail}", file=sys.stderr)
            return 1

    rc, out = git(root, "add", "--", *files)
    if rc != 0:
        print(f"error: git add failed: {out}", file=sys.stderr)
        return 1

    rc, out = git(root, "commit", "-m", msg)
    if rc != 0:
        print(f"error: git commit failed: {out}", file=sys.stderr)
        return 1

    print(f"committed: {msg} ({len(files)} file(s))")
    return 0


if __name__ == "__main__":
    sys.exit(main())
