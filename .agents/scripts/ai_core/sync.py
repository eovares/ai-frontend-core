"""
Downstream (`pull`) and upstream (`promote`) hub synchronization commands for ai_core.
"""

import argparse
import difflib
import os
import shutil
import stat
import sys
from pathlib import Path
from typing import List, Optional, Tuple

from .attach import _get_state_profiles, _load_target_state, cmd_attach
from .config import (
    RESOURCE_TYPES,
    WORKSPACE_ROOT,
    _load_core_registry_config,
    _resolve_git_dir,
    _run_git,
    normalize_type,
)
from .registry import cmd_sync
from .verify import cmd_verify


def cmd_pull(args: argparse.Namespace) -> None:
    """Downstream sync: updates an attached target repo (or entire fleet with --all) from ai-frontend-core."""
    if getattr(args, "all", False):
        if getattr(args, "git_pull", False):
            print(f"[*] Pulling latest commits in hub: {WORKSPACE_ROOT}")
            rc, out, err = _run_git(WORKSPACE_ROOT, ["pull", "--ff-only"])
            if rc != 0:
                print(f"❌ Hub `git pull --ff-only` failed:\n{err or out}")
                sys.exit(1)
            if out:
                print(f"    {out}")

        attached = _load_core_registry_config().get("attached_repos", {})
        if not attached:
            print("ℹ️  No attached repositories recorded in fleet config.")
            return

        synced = 0
        skipped = 0
        for repo_str in sorted(attached.keys()):
            rpath = Path(repo_str)
            if not rpath.exists() or not _load_target_state(rpath):
                print(f"⚠️  [SKIP] Repository missing or detached: {repo_str}")
                skipped += 1
                continue
            cmd_pull(
                argparse.Namespace(
                    target=repo_str,
                    mode=getattr(args, "mode", None),
                    profile=getattr(args, "profile", None),
                    git_pull=False,
                    all=False,
                )
            )
            synced += 1
        print(f"✅ Fleet pull complete: {synced} synced, {skipped} skipped.")
        return

    target = Path(args.target).expanduser().resolve() if args.target else Path.cwd().resolve()
    state = _load_target_state(target)
    if not state:
        print(f"❌ Target is not attached to ai-frontend-core: {target}")
        print("   Run `ai-core attach` first.")
        sys.exit(1)

    if getattr(args, "git_pull", False):
        print(f"[*] Pulling latest commits in hub: {WORKSPACE_ROOT}")
        rc, out, err = _run_git(WORKSPACE_ROOT, ["pull", "--ff-only"])
        if rc != 0:
            print(f"❌ Hub `git pull --ff-only` failed:\n{err or out}")
            sys.exit(1)
        if out:
            print(f"    {out}")

    mode = getattr(args, "mode", None) or state.get("mode", "symlink")
    active_profiles = _get_state_profiles(state)
    profile = getattr(args, "profile", None) or (",".join(active_profiles) if active_profiles else "all")
    print(f"[*] Syncing downstream ({mode} mode, profile: {profile}) from hub {WORKSPACE_ROOT} -> {target}")
    attach_args = argparse.Namespace(
        target=str(target),
        mode=mode,
        profile=profile,
        force=False,
        allow_non_git=(_resolve_git_dir(target) is None),
        no_hook=False,
    )
    cmd_attach(attach_args)


def _locate_target_resource(
    target: Path, name: str, explicit_type: Optional[str]
) -> Tuple[str, Path, bool]:
    candidates: List[Tuple[str, Path, bool]] = []
    types_to_check = [normalize_type(explicit_type)] if explicit_type else [
        "skill", "agent", "instruction", "plugin", "prompt", "script", "hook", "schema"
    ]
    for rtype in types_to_check:
        if rtype not in RESOURCE_TYPES or rtype == "mcp":
            continue
        meta = RESOURCE_TYPES[rtype]
        rel_sub = meta["dir"].relative_to(WORKSPACE_ROOT)
        base = target / rel_sub
        if not base.exists():
            continue
        if meta["is_dir"]:
            cand = base / name
            if cand.exists() or cand.is_symlink():
                candidates.append((rtype, cand, True))
        else:
            ext = meta.get("extension", "")
            cand = base / (name if (not ext or name.endswith(ext)) else f"{name}{ext}")
            if cand.exists() or cand.is_symlink():
                candidates.append((rtype, cand, False))

    if not candidates:
        print(f"❌ Could not find resource '{name}' in {target / '.agents'}")
        sys.exit(1)
    if len(candidates) > 1:
        found = ", ".join(f"{t} ({p.relative_to(target)})" for t, p, _ in candidates)
        print(f"❌ Ambiguous resource name '{name}': {found}. Specify --type <type>.")
        sys.exit(1)
    return candidates[0]


def _print_resource_diff(src: Path, dst: Path, is_dir: bool) -> None:
    if not dst.exists():
        print(f"🆕 New resource to add to hub: {dst.relative_to(WORKSPACE_ROOT)}")
        if is_dir:
            for p in sorted(src.rglob("*")):
                if p.is_file() and ".DS_Store" not in p.name and "__pycache__" not in p.parts:
                    print(f"   + {p.relative_to(src)}")
        return

    if not is_dir:
        old_lines = dst.read_text(encoding="utf-8", errors="ignore").splitlines(keepends=True)
        new_lines = src.read_text(encoding="utf-8", errors="ignore").splitlines(keepends=True)
        diff = list(difflib.unified_diff(old_lines, new_lines, fromfile=f"hub/{dst.name}", tofile=f"target/{src.name}", n=2))
        if not diff:
            print("ℹ️  No content differences detected between target and hub.")
        else:
            print("".join(diff[:120]))
            if len(diff) > 120:
                print(f"... ({len(diff) - 120} more diff lines truncated)")
    else:
        changed = 0
        for p in sorted(src.rglob("*")):
            if not p.is_file() or p.name == ".DS_Store" or "__pycache__" in p.parts:
                continue
            rel = p.relative_to(src)
            hub_file = dst / rel
            if not hub_file.exists():
                print(f"   + [NEW] {rel}")
                changed += 1
            elif p.read_bytes() != hub_file.read_bytes():
                print(f"   ~ [MOD] {rel}")
                changed += 1
        for p in sorted(dst.rglob("*")):
            if not p.is_file() or p.name == ".DS_Store" or "__pycache__" in p.parts:
                continue
            rel = p.relative_to(dst)
            if not (src / rel).exists():
                print(f"   - [DEL] {rel}")
                changed += 1
        if changed == 0:
            print("ℹ️  No file differences detected between target and hub.")


def cmd_promote(args: argparse.Namespace) -> None:
    """Upstream sync: promotes a new or modified resource from a target project into ai-frontend-core."""
    target = Path(args.target).expanduser().resolve() if args.target else Path.cwd().resolve()
    if target == WORKSPACE_ROOT.resolve():
        print("❌ Already inside ai-frontend-core. Run `promote` from an attached target repository.")
        sys.exit(1)

    rtype, src_path, is_dir = _locate_target_resource(target, args.name, getattr(args, "type", None))

    try:
        resolved_src = src_path.resolve()
        resolved_src.relative_to(WORKSPACE_ROOT.resolve())
        print(f"ℹ️  Resource '{args.name}' ({rtype}) is symlinked directly to ai-frontend-core.")
        print("   Your edits are already live in the hub! Commit them inside:")
        print(f"   {WORKSPACE_ROOT}")
        return
    except ValueError:
        pass

    meta = RESOURCE_TYPES[rtype]
    dst_path = meta["dir"] / src_path.name

    print(f"\n⬆️  Promoting {rtype} '{args.name}' upstream:")
    print(f"   From: {src_path}")
    print(f"   To  : {dst_path}\n")
    _print_resource_diff(src_path, dst_path, is_dir)

    if not getattr(args, "yes", False):
        ans = input("\nApply upstream promotion to ai-frontend-core? [y/N]: ").strip().lower()
        if ans not in ("y", "yes"):
            print("Cancelled.")
            return

    if is_dir:
        if dst_path.exists():
            shutil.rmtree(dst_path)
        shutil.copytree(
            src_path,
            dst_path,
            ignore=shutil.ignore_patterns("__pycache__", "*.pyc", ".DS_Store"),
        )
    else:
        dst_path.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src_path, dst_path)

    if rtype in ("script", "hook"):
        os.chmod(dst_path, os.stat(dst_path).st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)

    print(f"\n✅ Promoted '{args.name}' into ai-frontend-core.")
    print("[*] Syncing registry.json and running verification in hub...")
    cmd_sync(argparse.Namespace(author=None))
    cmd_verify(argparse.Namespace(fix=False, run_core_hooks=False))
    print("📝 Reminder (Rule 6): If this is a brand-new resource, update docs/reference/agent-resources-catalog.md in ai-frontend-core.")
