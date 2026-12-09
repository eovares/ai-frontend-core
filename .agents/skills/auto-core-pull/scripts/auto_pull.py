#!/usr/bin/env python3
"""Detect hub drift and run `ai-core pull` on every attached repository that is behind.

Deterministic and LLM-free: it compares the hub HEAD with the `hub_commit` stored in each
attached repository's `.agents/.core-state.json`, and pulls only the repositories that differ.
Never pushes, never edits tracked project files, never touches a dirty hub with `git pull`.

Usage:
  auto_pull.py --check                 report drift (exit 1 when any repo is behind)
  auto_pull.py                         pull every drifted repo
  auto_pull.py --git-pull              fast-forward the hub from origin first (clean tree only)
  auto_pull.py --repo PATH             limit to one attached repo
  auto_pull.py --quiet                 print nothing unless something changed or failed
  auto_pull.py --print-launchd [--interval 900]   print a macOS launchd plist (not installed)
  auto_pull.py --print-cron [--interval 15]       print a crontab line (not installed)

Standard library only. Python 3.9+.
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import time
from pathlib import Path
from typing import Dict, List, Optional, Tuple

HUB = Path(__file__).resolve().parents[4]
MANAGER = HUB / ".agents" / "scripts" / "agents-manager.py"
STATE_REL = ".agents/.core-state.json"
LOCK_STALE_SECONDS = 600
LABEL = "com.ai-core.auto-pull"


def config_file() -> Path:
    home = os.environ.get("AI_CORE_HOME")
    base = Path(home).expanduser() if home else Path.home() / ".config" / "ai-core"
    return base / "config.json"


def git(cwd: Path, *args: str) -> Tuple[int, str]:
    r = subprocess.run(["git", *args], cwd=str(cwd), capture_output=True, text=True)
    return r.returncode, (r.stdout or r.stderr).strip()


def hub_head() -> Optional[str]:
    rc, out = git(HUB, "rev-parse", "HEAD")
    return out if rc == 0 and out else None


def attached_repos() -> List[Path]:
    cfg = config_file()
    if not cfg.is_file():
        return []
    try:
        data = json.loads(cfg.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return []
    repos = data.get("attached_repos", {})
    return [Path(p) for p in sorted(repos)] if isinstance(repos, dict) else []


def read_state(repo: Path) -> Optional[dict]:
    try:
        return json.loads((repo / STATE_REL).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None


def find_drift(head: Optional[str], states: Dict[str, Optional[dict]]) -> Dict[str, str]:
    """Return {repo: reason} for repos whose recorded hub_commit differs from head."""
    drift: Dict[str, str] = {}
    if not head:
        return drift
    for repo, state in states.items():
        if state is None:
            continue  # missing or detached: nothing to pull
        recorded = state.get("hub_commit") or ""
        if recorded != head:
            drift[repo] = f"{recorded[:8] or 'unknown'} -> {head[:8]}"
    return drift


def fast_forward_hub() -> str:
    """git pull --ff-only in the hub when the tree is clean and an upstream exists."""
    rc, status = git(HUB, "status", "--porcelain")
    if rc != 0 or status:
        return "skipped git-pull: hub working tree is dirty or not a repository"
    rc, _ = git(HUB, "rev-parse", "--abbrev-ref", "--symbolic-full-name", "@{u}")
    if rc != 0:
        return "skipped git-pull: current branch has no upstream"
    rc, out = git(HUB, "pull", "--ff-only")
    return out if rc == 0 else f"git-pull failed: {out}"


class Lock:
    def __init__(self) -> None:
        self.path = Path(os.environ.get("TMPDIR", "/tmp")) / "ai-core-auto-pull.lock"
        self.held = False

    def __enter__(self) -> "Lock":
        try:
            if self.path.exists() and time.time() - self.path.stat().st_mtime > LOCK_STALE_SECONDS:
                self.path.unlink()
            fd = os.open(str(self.path), os.O_CREAT | os.O_EXCL | os.O_WRONLY)
            os.close(fd)
            self.held = True
        except FileExistsError:
            self.held = False
        return self

    def __exit__(self, *exc: object) -> None:
        if self.held:
            self.path.unlink(missing_ok=True)


def pull_repo(repo: Path) -> Tuple[bool, str]:
    r = subprocess.run(
        [sys.executable, str(MANAGER), "pull", str(repo)],
        capture_output=True,
        text=True,
    )
    tail = (r.stdout + r.stderr).strip().splitlines()[-1:] or [""]
    return r.returncode == 0, tail[0]


def launchd_plist(interval_seconds: int) -> str:
    script = Path(__file__).resolve()
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
  <key>Label</key><string>{LABEL}</string>
  <key>ProgramArguments</key>
  <array>
    <string>/usr/bin/python3</string>
    <string>{script}</string>
    <string>--git-pull</string>
    <string>--quiet</string>
  </array>
  <key>StartInterval</key><integer>{interval_seconds}</integer>
  <key>RunAtLoad</key><true/>
  <key>StandardOutPath</key><string>/tmp/ai-core-auto-pull.log</string>
  <key>StandardErrorPath</key><string>/tmp/ai-core-auto-pull.log</string>
</dict>
</plist>
"""


def cron_line(interval_minutes: int) -> str:
    return f"*/{interval_minutes} * * * * /usr/bin/python3 {Path(__file__).resolve()} --git-pull --quiet >> /tmp/ai-core-auto-pull.log 2>&1"


def main(argv: Optional[List[str]] = None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--check", action="store_true", help="Report drift only; exit 1 when a repo is behind.")
    p.add_argument("--git-pull", action="store_true", help="Fast-forward the hub from origin first.")
    p.add_argument("--repo", help="Limit to one attached repository path.")
    p.add_argument("--quiet", action="store_true", help="Print only changes and failures.")
    p.add_argument("--print-launchd", action="store_true", help="Print a macOS launchd plist and exit.")
    p.add_argument("--print-cron", action="store_true", help="Print a crontab line and exit.")
    p.add_argument("--interval", type=int, default=15, help="Minutes between runs for --print-cron/--print-launchd (default 15).")
    args = p.parse_args(argv)

    if args.print_launchd:
        print(launchd_plist(args.interval * 60))
        return 0
    if args.print_cron:
        print(cron_line(args.interval))
        return 0

    def say(msg: str) -> None:
        if not args.quiet:
            print(msg)

    with Lock() as lock:
        if not lock.held:
            say("another auto-pull run is active; skipping")
            return 0

        if args.git_pull and not args.check:
            say(f"hub: {fast_forward_hub()}")

        head = hub_head()
        repos = [Path(args.repo).expanduser().resolve()] if args.repo else attached_repos()
        drift = find_drift(head, {str(r): read_state(r) for r in repos})

        if not drift:
            say(f"up to date: {len(repos)} attached repo(s) at hub {(head or 'unknown')[:8]}")
            return 0

        if args.check:
            for repo, reason in drift.items():
                print(f"behind: {repo} ({reason})")
            return 1

        failed = 0
        for repo, reason in drift.items():
            ok, tail = pull_repo(Path(repo))
            print(f"{'pulled' if ok else 'FAILED'}: {repo} ({reason}) {tail if not ok else ''}".rstrip())
            failed += 0 if ok else 1
        return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
