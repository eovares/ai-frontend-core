#!/usr/bin/env python3
"""List and delete local branches whose work is already merged into the default branch.

Dry run by default. Pass --apply to delete. Never deletes the current branch,
the default branch, or a branch checked out in another worktree.

A branch counts as merged when either:
  1. it is an ancestor of the default branch (`git branch --merged`), or
  2. GitHub reports a MERGED pull request whose head branch has this name
     (covers squash and rebase merges, where git cannot see the merge).
"""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys


def run(args: list[str], check: bool = True) -> str:
    result = subprocess.run(args, capture_output=True, text=True)
    if check and result.returncode != 0:
        raise RuntimeError(f"{' '.join(args)} failed: {result.stderr.strip()}")
    return result.stdout


def default_branch(remote: str) -> str:
    ref = run(["git", "symbolic-ref", "--quiet", f"refs/remotes/{remote}/HEAD"], check=False).strip()
    if ref:
        return ref.rsplit("/", 1)[-1]
    for candidate in ("main", "master"):
        if run(["git", "rev-parse", "--verify", "--quiet", candidate], check=False).strip():
            return candidate
    raise RuntimeError("cannot determine the default branch; pass --default")


def current_branch() -> str:
    return run(["git", "branch", "--show-current"]).strip()


def worktree_branches() -> set[str]:
    branches: set[str] = set()
    for line in run(["git", "worktree", "list", "--porcelain"]).splitlines():
        if line.startswith("branch refs/heads/"):
            branches.add(line.removeprefix("branch refs/heads/"))
    return branches


def local_branches() -> list[str]:
    out = run(["git", "for-each-ref", "--format=%(refname:short)", "refs/heads/"])
    return [b for b in out.splitlines() if b]


def ancestor_merged(default: str) -> set[str]:
    out = run(["git", "branch", "--merged", default, "--format=%(refname:short)"])
    return {b for b in out.splitlines() if b}


def has_unpushed_commits(branch: str) -> bool:
    """True when the branch has no upstream (cannot prove it is pushed) or is ahead of it."""
    upstream = run(["git", "rev-parse", "--quiet", "--verify", f"{branch}@{{upstream}}"], check=False).strip()
    if not upstream:
        return True
    ahead = run(["git", "rev-list", "--count", f"{upstream}..{branch}"], check=False).strip()
    return ahead != "0"


def github_merged_heads(repo_default: str) -> set[str]:
    if not shutil.which("gh"):
        return set()
    try:
        out = run(
            ["gh", "pr", "list", "--state", "merged", "--base", repo_default,
             "--limit", "500", "--json", "headRefName"]
        )
    except RuntimeError as error:
        print(f"warning: gh unavailable, skipping squash-merge detection: {error}", file=sys.stderr)
        return set()
    return {pr["headRefName"] for pr in json.loads(out)}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--apply", action="store_true", help="delete merged branches (default: dry run)")
    parser.add_argument("--default", help="default branch name (auto-detected when omitted)")
    parser.add_argument("--remote", default="origin", help="remote used for detection (default: origin)")
    parser.add_argument("--remote-too", action="store_true",
                        help="also delete the remote branch when it still exists")
    args = parser.parse_args()

    default = args.default or default_branch(args.remote)
    current = current_branch()
    protected = {default, current} | worktree_branches()
    ancestors = ancestor_merged(default)
    squashed = github_merged_heads(default)

    merged: list[tuple[str, str]] = []
    unmerged: list[str] = []
    for branch in local_branches():
        if branch in protected:
            continue
        if branch in ancestors:
            merged.append((branch, "ancestor of " + default))
        elif branch in squashed:
            if has_unpushed_commits(branch):
                unmerged.append(branch + " (merged PR, but unpushed commits)")
            else:
                merged.append((branch, "pull request merged"))
        else:
            unmerged.append(branch)

    print(f"Default branch: {default} | current: {current}")
    print(f"Protected (skipped): {', '.join(sorted(protected))}")
    if not merged:
        print("No merged local branches to delete.")
    for branch, reason in merged:
        action = "deleted" if args.apply else "would delete"
        if args.apply:
            flag = "-d" if branch in ancestors else "-D"
            run(["git", "branch", flag, branch])
        print(f"  {action}: {branch} ({reason})")
        if args.apply and args.remote_too:
            remote_ref = run(["git", "ls-remote", "--heads", args.remote, branch]).strip()
            if remote_ref:
                run(["git", "push", args.remote, "--delete", branch])
                print(f"    remote {args.remote}/{branch} deleted")

    if unmerged:
        print("Not merged (kept):")
        for branch in unmerged:
            print(f"  {branch}")
    if not args.apply and merged:
        print("\nDry run. Re-run with --apply to delete.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
