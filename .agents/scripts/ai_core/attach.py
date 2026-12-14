"""
Hub distribution, selective profile injection (`attach`), clean removal (`detach`),
and attachment status inspection (`status`) with IP leak protection.
"""

import argparse
import hashlib
import json
import os
import re
import shutil
import stat
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from .config import (
    AGENTS_DIR,
    AIIGNORE_FILE,
    CORE_CONFIG_FILE,
    CORE_STATE_REL,
    EXCLUDE_END,
    EXCLUDE_START,
    HOOK_END,
    HOOK_START,
    LLM_VENDOR_EXCLUSIONS,
    MCP_FILE,
    PROTECTED_IP_PREFIXES,
    ROOT_ADAPTER_FILES,
    SHARED_AGENT_FILES,
    ALWAYS_INSTRUCTIONS,
    WORKSPACE_ROOT,
    _get_core_config_file,
    _get_hub_commit,
    _get_hub_remote,
    _is_git_tracked,
    _load_core_registry_config,
    _record_attached_repo,
    _resolve_git_dir,
    _run_git,
    _unrecord_attached_repo,
    _utc_now_iso,
)
from .agents_md import build_agents_md
from .manifest import (
    _detect_recommended_profile,
    _parse_profile_list,
    _resolve_profiles,
    load_profiles,
)
from .mcp import _build_opencode_mcp_payload, _build_qwen_mcp_servers, load_mcp_config


def _update_managed_block(
    file_path: Path, start_marker: str, end_marker: str, body_lines: List[str]
) -> None:
    file_path.parent.mkdir(parents=True, exist_ok=True)
    existing = file_path.read_text(encoding="utf-8") if file_path.exists() else ""
    block = "\n".join([start_marker] + body_lines + [end_marker])

    pattern = re.compile(
        re.escape(start_marker) + r".*?" + re.escape(end_marker),
        re.DOTALL,
    )
    if pattern.search(existing):
        updated = pattern.sub(lambda _: block, existing, count=1)
    else:
        sep = "\n\n" if existing and not existing.endswith("\n\n") else ("\n" if existing and not existing.endswith("\n") else "")
        updated = existing + sep + block + "\n"

    if not updated.endswith("\n"):
        updated += "\n"
    file_path.write_text(updated, encoding="utf-8")


def _remove_managed_block(file_path: Path, start_marker: str, end_marker: str) -> bool:
    if not file_path.exists():
        return False
    existing = file_path.read_text(encoding="utf-8")
    pattern = re.compile(
        r"\n*" + re.escape(start_marker) + r".*?" + re.escape(end_marker) + r"\n*",
        re.DOTALL,
    )
    if not pattern.search(existing):
        return False
    cleaned = pattern.sub("\n", existing).strip()
    if cleaned:
        file_path.write_text(cleaned + "\n", encoding="utf-8")
    else:
        file_path.write_text("", encoding="utf-8")
    return True


def _safe_remove_path(path: Path) -> None:
    if path.is_symlink() or path.is_file():
        path.unlink()
    elif path.is_dir():
        shutil.rmtree(path)


def _mount_dir(src: Path, dst: Path, mode: str) -> None:
    dst.parent.mkdir(parents=True, exist_ok=True)
    if dst.is_symlink() or dst.exists():
        _safe_remove_path(dst)
    if mode == "symlink":
        os.symlink(src.resolve(), dst, target_is_directory=True)
    else:
        shutil.copytree(
            src,
            dst,
            ignore=shutil.ignore_patterns("__pycache__", "*.pyc", ".DS_Store"),
        )


def _mount_file(src: Path, dst: Path, mode: str) -> None:
    dst.parent.mkdir(parents=True, exist_ok=True)
    if dst.is_symlink() or dst.exists():
        _safe_remove_path(dst)
    if mode == "symlink":
        os.symlink(src.resolve(), dst)
    else:
        shutil.copy2(src, dst)


def _compute_fingerprint(content: str) -> str:
    """Return SHA-256 hex digest of generated AGENTS.md content."""
    return hashlib.sha256(content.encode("utf-8")).hexdigest()


SHARED_RULES_REL = Path(".agents") / "instructions" / "shared-rules.md"


def _build_project_agents_md(shared_rules: Path, project_md: Path) -> str:
    """Combine the shared rules (copied in, not linked) with the full content of PROJECT.md."""
    return build_agents_md(
        shared_rules.read_text(encoding="utf-8"),
        project_md.read_text(encoding="utf-8"),
    )


def _build_local_agents_md(project_name: str, shared_rules: Optional[Path] = None) -> str:
    template = (
        f"# AGENTS.md — {project_name} (Local AI Core Overlay)\n\n"
        "> This project-local file is excluded from Git via `.git/info/exclude` to protect private AI orchestration IP.\n"
        "> Core governance, universal rules, and `.agents/` standards are inherited from:\n"
        "> **[.agents/CORE-AGENTS.md](./.agents/CORE-AGENTS.md)**\n\n"
        "## 1. Project Context\n\n"
        f"- **Project**: `{project_name}`\n"
        "- **Stack / Technologies**: *[Fill in project-specific stack]*\n"
        "- **Goal**: *[Fill in project-specific goal]*\n\n"
        "## 2. Project-Specific Conventions & Commands\n\n"
        "- **Dev / Build**: *[Fill in project command]*\n"
        "- **Test**: *[Fill in test command]*\n"
        "- **Lint / Format**: *[Fill in lint command]*\n\n"
        "## 3. Core AI Layer Inheritance\n\n"
        "- Follow all universal governance rules, skills, agents, and MCP workflows defined in `.agents/CORE-AGENTS.md` and `.agents/`.\n"
        "- Keep project-specific lessons in `.agents/instructions/<domain>-memory.md` (local to this workspace).\n"
        "- Never commit any files under `.agents/`, assistant shims, `.mcp.json`, or `.vscode/mcp.json` to this repository.\n\n"
        "## 4. Architecture Decisions & Project Context\n\n"
        "- **Versioned Project Decisions (`docs/adr/`)**: Record architectural decisions in `docs/adr/` (Git-tracked SSOT for the team).\n"
        "- **Local AI Context (`.agents/context/`)**: Link local, non-versioned AI context under `.agents/context/<topic>.md` with clear when-to-read triggers (do not duplicate `docs/adr/`):\n"
        "  - *[Optional: e.g., Before structural changes, read `docs/adr/README.md` and `.agents/context/architecture.md`.]*\n"
    )
    if shared_rules is None or not shared_rules.is_file():
        return template
    return build_agents_md(shared_rules.read_text(encoding="utf-8"), template)


def _load_target_local_mcp_servers(target: Path) -> Dict[str, Any]:
    """Loads optional project-local MCP servers from <target>/.agents/mcp.local.json."""
    local_mcp_file = target / ".agents" / "mcp.local.json"
    if not local_mcp_file.exists():
        return {}
    try:
        data = json.loads(local_mcp_file.read_text(encoding="utf-8"))
        servers = data.get("mcpServers", {})
        return dict(servers) if isinstance(servers, dict) else {}
    except Exception as exc:
        print(f"⚠️  [WARN] Could not parse {local_mcp_file}: {exc}")
        return {}


def _write_target_mcp_and_ignore(
    target: Path,
    managed_paths: List[str],
    force: bool,
    allowed_mcp: Optional[Any] = None,
) -> None:
    local_servers = _load_target_local_mcp_servers(target)
    if MCP_FILE.exists() or local_servers:
        mcp_cfg = load_mcp_config() if MCP_FILE.exists() else {"version": "1.0.0", "mcpServers": {}}
        all_servers = mcp_cfg.get("mcpServers", {})
        if isinstance(allowed_mcp, list):
            allowed_set = set(allowed_mcp)
            servers = {k: v for k, v in all_servers.items() if k in allowed_set}
        else:
            servers = dict(all_servers)

        if local_servers:
            merged_servers = dict(servers)
            merged_servers.update(local_servers)
            print(f"[*] Merged {len(local_servers)} local MCP server(s) from .agents/mcp.local.json")
        else:
            merged_servers = servers

        mcp_targets: List[Tuple[str, Dict[str, Any]]] = [
            (".mcp.json", {"mcpServers": merged_servers}),
            (".vscode/mcp.json", {"mcpServers": merged_servers}),
            ("opencode.json", _build_opencode_mcp_payload(merged_servers)),
            (".qwen/settings.json", {"mcpServers": _build_qwen_mcp_servers(merged_servers)}),
        ]
        if isinstance(allowed_mcp, list) or local_servers:
            filtered_canonical = dict(mcp_cfg)
            filtered_canonical["mcpServers"] = merged_servers
            mcp_targets.insert(0, (".agents/mcp.json", filtered_canonical))

        for rel, payload in mcp_targets:
            dst = target / rel
            if _is_git_tracked(target, rel) and not force:
                print(f"[SKIP] {rel} is tracked in target Git repo (preserving tracked file).")
                continue
            dst.parent.mkdir(parents=True, exist_ok=True)
            if dst.is_symlink():
                dst.unlink()
            with open(dst, "w", encoding="utf-8") as f:
                json.dump(payload, f, indent=2)
                f.write("\n")
            if rel not in managed_paths:
                managed_paths.append(rel)

    if AIIGNORE_FILE.exists():
        content = AIIGNORE_FILE.read_text(encoding="utf-8")
        for rel in [".cursorignore", ".claudeignore", ".qwenignore"]:
            dst = target / rel
            if _is_git_tracked(target, rel) and not force:
                print(f"[SKIP] {rel} is tracked in target Git repo (preserving tracked file).")
                continue
            if dst.is_symlink():
                dst.unlink()
            dst.write_text(content, encoding="utf-8")
            if rel not in managed_paths:
                managed_paths.append(rel)


GUARD_CALL_MARKER = "prevent-ai-ip-leak"


def _install_ip_guard_hook(target: Path, git_dir: Optional[Path]) -> Tuple[bool, str]:
    if git_dir is None:
        return False, "Target is not a Git repository; pre-commit IP guard skipped."

    rc, hooks_path, _ = _run_git(target, ["config", "--get", "core.hooksPath"])
    if rc == 0 and hooks_path:
        # A hook manager such as husky sets core.hooksPath to a generated folder ('.husky/_')
        # whose shim calls the user's hook file one level up ('.husky/pre-commit').
        # If that user hook already calls the guard, nothing is missing.
        hooks_dir = Path(hooks_path) if Path(hooks_path).is_absolute() else target / hooks_path
        for candidate in (hooks_dir / "pre-commit", hooks_dir.parent / "pre-commit"):
            if candidate.is_file() and GUARD_CALL_MARKER in candidate.read_text(encoding="utf-8"):
                return True, f"Anti-leak guard already runs from {candidate} (core.hooksPath is '{hooks_path}')."
        return (
            False,
            f"Target uses custom core.hooksPath ('{hooks_path}'). Skipped modifying tracked hooks; "
            ".git/info/exclude still protects unstaged IP. Add a guarded call to .agents/hooks/prevent-ai-ip-leak "
            "in the hook file that the hook manager runs.",
        )

    pre_commit = git_dir / "hooks" / "pre-commit"
    hook_lines = [
        'AI_CORE_GUARD="$(git rev-parse --show-toplevel)/.agents/hooks/prevent-ai-ip-leak"',
        'if [ -x "$AI_CORE_GUARD" ]; then',
        '  "$AI_CORE_GUARD" || exit 1',
        "fi",
        'AI_CORE_TOKEN_VER="$(git rev-parse --show-toplevel)/.agents/hooks/auto-version-component-tokens"',
        'if [ -x "$AI_CORE_TOKEN_VER" ]; then',
        '  "$AI_CORE_TOKEN_VER" || exit 1',
        "fi",
    ]

    if not pre_commit.exists():
        pre_commit.parent.mkdir(parents=True, exist_ok=True)
        pre_commit.write_text("#!/bin/sh\n", encoding="utf-8")

    _update_managed_block(pre_commit, HOOK_START, HOOK_END, hook_lines)
    os.chmod(pre_commit, os.stat(pre_commit).st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)
    return True, f"Installed anti-leak pre-commit guard in {pre_commit}"


def _remove_ip_guard_hook(git_dir: Optional[Path]) -> bool:
    if git_dir is None:
        return False
    pre_commit = git_dir / "hooks" / "pre-commit"
    if not pre_commit.exists():
        return False
    removed = _remove_managed_block(pre_commit, HOOK_START, HOOK_END)
    if removed:
        remaining = pre_commit.read_text(encoding="utf-8").strip()
        if remaining in ("", "#!/bin/sh", "#!/usr/bin/env sh", "#!/bin/bash"):
            pre_commit.unlink()
    return removed


def _load_target_state(target: Path) -> Optional[Dict[str, Any]]:
    state_file = target / CORE_STATE_REL
    if not state_file.exists():
        return None
    try:
        return json.loads(state_file.read_text(encoding="utf-8"))
    except Exception:
        return None


def _save_target_state(target: Path, state: Dict[str, Any]) -> None:
    state_file = target / CORE_STATE_REL
    state_file.parent.mkdir(parents=True, exist_ok=True)
    with open(state_file, "w", encoding="utf-8") as f:
        json.dump(state, f, indent=2)
        f.write("\n")


def _check_target_git_leaks(target: Path, state: Optional[Dict[str, Any]]) -> List[str]:
    rc, out, _ = _run_git(target, ["status", "--porcelain"])
    if rc != 0 or not out:
        return []
    managed_agents_md = bool(state and "AGENTS.md" in state.get("managed_paths", []))
    leaks: List[str] = []
    for line in out.splitlines():
        if len(line) < 4:
            continue
        status_code = line[:2]
        path_str = line[3:].strip()
        if " -> " in path_str:
            path_str = path_str.split(" -> ", 1)[1].strip()
        if any(path_str == p or path_str.startswith(p) for p in PROTECTED_IP_PREFIXES):
            leaks.append(path_str)
        elif path_str == "AGENTS.md" and (managed_agents_md or status_code == "??"):
            leaks.append(path_str)
    return leaks


def _is_publishable_npm_without_files(target: Path) -> bool:
    """Returns True if target has a publishable package.json lacking a `files` allowlist."""
    pkg_path = target / "package.json"
    if not pkg_path.is_file():
        return False
    try:
        pkg = json.loads(pkg_path.read_text(encoding="utf-8"))
    except Exception:
        return False
    if not isinstance(pkg, dict) or pkg.get("private") is True:
        return False
    files_field = pkg.get("files")
    return not (isinstance(files_field, list) and len(files_field) > 0)


def _sync_target_npmignore(target: Path, managed_paths: List[str], force: bool = False) -> bool:
    """Writes/updates a managed AI exclusion block in .npmignore for publishable npm packages."""
    if not _is_publishable_npm_without_files(target):
        return False
    if _is_git_tracked(target, ".npmignore") and not force:
        return False

    exclude_lines = [".agents/"]
    if "AGENTS.md" in managed_paths or not _is_git_tracked(target, "AGENTS.md"):
        exclude_lines.append("AGENTS.md")
    for rel in (
        ROOT_ADAPTER_FILES
        + [
            ".cursorignore",
            ".claudeignore",
            ".qwenignore",
            ".mcp.json",
            ".vscode/mcp.json",
            "opencode.json",
            ".qwen/settings.json",
        ]
        + LLM_VENDOR_EXCLUSIONS
    ):
        if rel not in exclude_lines:
            exclude_lines.append(rel)

    _update_managed_block(target / ".npmignore", EXCLUDE_START, EXCLUDE_END, exclude_lines)
    return True


def _check_target_npm_leaks(target: Path, state: Optional[Dict[str, Any]] = None) -> Optional[str]:
    """Detects if a publishable npm package could bundle .agents/ or AI adapters via `npm pack`."""
    if not _is_publishable_npm_without_files(target):
        return None

    npmignore = target / ".npmignore"
    if npmignore.is_file():
        lines = {
            ln.strip().lstrip("/")
            for ln in npmignore.read_text(encoding="utf-8", errors="ignore").splitlines()
            if ln.strip() and not ln.strip().startswith("#")
        }

        def _is_ignored(rel: str) -> bool:
            parts = rel.split("/")
            candidates = {rel, rel.rstrip("/"), f"{rel.rstrip('/')}/"}
            if len(parts) > 1:
                candidates.update({parts[0], f"{parts[0]}/"})
            return any(c in lines for c in candidates)

        required = [".agents/"]
        managed = set(state.get("managed_paths", [])) if state else set()
        ai_candidates = (
            ROOT_ADAPTER_FILES
            + [
                ".cursorignore",
                ".claudeignore",
                ".qwenignore",
                ".mcp.json",
                ".vscode/mcp.json",
                "opencode.json",
                ".qwen/settings.json",
            ]
            + LLM_VENDOR_EXCLUSIONS
        )
        for rel in ai_candidates:
            check_path = target / rel.rstrip("/")
            if rel in managed or check_path.exists():
                required.append(rel)
        if "AGENTS.md" in managed:
            required.append("AGENTS.md")

        missing = [r for r in required if not _is_ignored(r)]
        if not missing:
            return None
        preview = ", ".join(missing[:5]) + ("..." if len(missing) > 5 else "")
        return f'package.json lacks a "files" allowlist and .npmignore is missing AI paths: {preview}'

    return (
        'package.json is publishable without a "files" allowlist or .npmignore; '
        "npm pack/publish ignores .git/info/exclude and would bundle .agents/ and AI adapters"
    )


def _mount_selective_file_group(
    src_dir: Path,
    dst_dir: Path,
    rel_prefix: str,
    selection: Any,
    mode: str,
    track_fn: Any,
) -> None:
    """Mounts either an entire directory ('*') or individual '<name>.md' files."""
    if not src_dir.exists():
        return
    if selection == "*":
        _mount_dir(src_dir, dst_dir, mode)
        track_fn(rel_prefix)
        return
    if dst_dir.is_symlink():
        dst_dir.unlink()
    dst_dir.mkdir(parents=True, exist_ok=True)
    for item_name in selection:
        fname = item_name if item_name.endswith(".md") else f"{item_name}.md"
        src = src_dir / fname
        if not src.exists():
            print(f"  ⚠️  Profile referenced missing file: {rel_prefix}/{fname}")
            continue
        rel = f"{rel_prefix}/{fname}"
        _mount_file(src, dst_dir / fname, mode)
        track_fn(rel)


def _get_state_profiles(state: Optional[Dict[str, Any]]) -> List[str]:
    """Extracts the active profile list from attachment state (supports legacy single-profile state)."""
    if not state:
        return []
    if state.get("profiles"):
        return _parse_profile_list(state.get("profiles"))
    return _parse_profile_list(state.get("profile"))


def cmd_attach(args: argparse.Namespace) -> None:
    """Injects the private ai-frontend-core layer into a target repository with IP leak protection."""
    target = Path(args.target).expanduser().resolve() if args.target else Path.cwd().resolve()
    mode = args.mode
    force = getattr(args, "force", False)
    allow_non_git = getattr(args, "allow_non_git", False)
    no_hook = getattr(args, "no_hook", False)

    if not target.exists() or not target.is_dir():
        print(f"❌ Target directory does not exist: {target}")
        sys.exit(1)

    if target == WORKSPACE_ROOT.resolve():
        print("❌ Refusing to attach ai-frontend-core onto itself.")
        sys.exit(1)

    npmignore_file = target / ".npmignore"
    if npmignore_file.exists() and not _is_git_tracked(target, ".npmignore"):
        if _remove_managed_block(npmignore_file, EXCLUDE_START, EXCLUDE_END):
            if not npmignore_file.read_text(encoding="utf-8").strip():
                npmignore_file.unlink()
            print("[*] Removed managed block from .npmignore.")

    git_dir = _resolve_git_dir(target)
    if git_dir is None and not allow_non_git:
        print(f"❌ Target is not a Git repository: {target}")
        print("   Initialize Git first (`git init`) so .git/info/exclude IP protection can be configured,")
        print("   or re-run with `--allow-non-git` if you intentionally want to attach outside Git.")
        sys.exit(1)

    existing_state = _load_target_state(target)
    old_managed = set(existing_state.get("managed_paths", [])) if existing_state else set()

    profiles_cfg = load_profiles()
    requested_profile = getattr(args, "profile", None)
    add_profiles = _parse_profile_list(getattr(args, "add_profile", None))
    remove_profiles = _parse_profile_list(getattr(args, "remove_profile", None))

    if requested_profile == "auto":
        detected_profile, reasons = _detect_recommended_profile(target)
        print(f"🧭 Auto-detected profile '{detected_profile}' ({'; '.join(reasons)})")
        active_profiles = [detected_profile]
    elif requested_profile:
        active_profiles = _parse_profile_list(requested_profile)
    else:
        active_profiles = _get_state_profiles(existing_state)
        if not active_profiles and not add_profiles:
            active_profiles = _parse_profile_list(profiles_cfg.get("default_profile") or "all")

    for pname in add_profiles:
        if pname not in active_profiles:
            active_profiles.append(pname)

    if remove_profiles:
        missing_rm = [p for p in remove_profiles if p not in active_profiles]
        if missing_rm:
            print(f"⚠️  Profile(s) not currently active on target: {', '.join(missing_rm)}")
        active_profiles = [p for p in active_profiles if p not in remove_profiles]
        if not active_profiles:
            print("❌ Cannot remove all active profiles. Use `ai-core detach` to unmount ai-frontend-core completely.")
            sys.exit(1)

    profile_name = ",".join(active_profiles)
    try:
        resolved_profile = _resolve_profiles(active_profiles, profiles_cfg)
    except ValueError as exc:
        print(f"❌ {exc}")
        sys.exit(1)

    managed_paths: List[str] = []

    def track_managed(rel: str) -> None:
        if rel not in managed_paths:
            managed_paths.append(rel)

    print(f"\n🔗 Attaching ai-frontend-core ({mode} mode, profile: {profile_name}) to: {target}")
    print(f"   Hub source: {WORKSPACE_ROOT}")

    # 1. Mount core infrastructure .agents subdirectories + profile-selected skills/agents/prompts
    target_agents = target / ".agents"
    target_agents.mkdir(parents=True, exist_ok=True)
    (target_agents / "context").mkdir(parents=True, exist_ok=True)
    for sub in ("hooks", "plugins", "schemas", "scripts"):
        src = AGENTS_DIR / sub
        if not src.exists():
            continue
        rel = f".agents/{sub}"
        _mount_dir(src, target / rel, mode)
        track_managed(rel)

    skills_sel = resolved_profile["skills"]
    skills_src_dir = AGENTS_DIR / "skills"
    skills_dst_dir = target_agents / "skills"
    if skills_src_dir.exists():
        if skills_sel == "*":
            _mount_dir(skills_src_dir, skills_dst_dir, mode)
            track_managed(".agents/skills")
        else:
            if skills_dst_dir.is_symlink():
                skills_dst_dir.unlink()
            skills_dst_dir.mkdir(parents=True, exist_ok=True)
            for sname in skills_sel:
                src = skills_src_dir / sname
                if not src.exists():
                    print(f"  ⚠️  Profile '{profile_name}' referenced missing skill: {sname}")
                    continue
                rel = f".agents/skills/{sname}"
                _mount_dir(src, target / rel, mode)
                track_managed(rel)

    _mount_selective_file_group(
        AGENTS_DIR / "agents",
        target_agents / "agents",
        ".agents/agents",
        resolved_profile["agents"],
        mode,
        track_managed,
    )
    _mount_selective_file_group(
        AGENTS_DIR / "prompts",
        target_agents / "prompts",
        ".agents/prompts",
        resolved_profile["prompts"],
        mode,
        track_managed,
    )

    # 2. Mount .agents/instructions per-file (excluding *-memory.md so project memory stays local)
    hub_inst_dir = AGENTS_DIR / "instructions"
    target_inst_dir = target_agents / "instructions"
    if target_inst_dir.is_symlink():
        target_inst_dir.unlink()
    target_inst_dir.mkdir(parents=True, exist_ok=True)
    inst_sel = resolved_profile["instructions"]
    allowed_inst = None if inst_sel == "*" else {f"{i}.md" if not i.endswith(".md") else i for i in inst_sel}
    if hub_inst_dir.exists():
        for item in sorted(hub_inst_dir.iterdir()):
            if not item.is_file() or item.name.startswith("."):
                continue
            if item.name.endswith("-memory.md"):
                continue
            if allowed_inst is not None and item.name not in allowed_inst and item.name not in ALWAYS_INSTRUCTIONS:
                continue
            rel = f".agents/instructions/{item.name}"
            _mount_file(item, target / rel, mode)
            track_managed(rel)

    # 3. Mount shared .agents root files + CORE-AGENTS.md
    for fname in SHARED_AGENT_FILES:
        if fname == "mcp.json" and resolved_profile["mcp_servers"] != "*":
            continue
        src = AGENTS_DIR / fname
        if not src.exists():
            continue
        rel = f".agents/{fname}"
        _mount_file(src, target / rel, mode)
        track_managed(rel)

    hub_agents_md = WORKSPACE_ROOT / "AGENTS.md"
    if hub_agents_md.exists():
        rel = ".agents/CORE-AGENTS.md"
        _mount_file(hub_agents_md, target / rel, mode)
        track_managed(rel)

    # 4. Mount root assistant adapters
    for rel in ROOT_ADAPTER_FILES:
        src = WORKSPACE_ROOT / rel
        if not src.exists():
            continue
        dst = target / rel
        if _is_git_tracked(target, rel) and not force:
            print(f"[SKIP] {rel} is tracked in target Git repo (preserving tracked file).")
            continue
        _mount_file(src, dst, mode)
        track_managed(rel)

    # 5. Handle project-local AGENTS.md cleanly
    target_agents_md = target / "AGENTS.md"
    target_project_md = target / "PROJECT.md"
    agents_md_fingerprint: Optional[str] = existing_state.get("agents_md_fingerprint") if existing_state else None

    hub_shared_rules = WORKSPACE_ROOT / SHARED_RULES_REL
    if target_project_md.exists() and hub_shared_rules.exists():
        generated_content = _build_project_agents_md(hub_shared_rules, target_project_md)
        if _is_git_tracked(target, "AGENTS.md") and not force:
            print("[INFO] Preserving existing tracked AGENTS.md in target repo. Core rules are at .agents/CORE-AGENTS.md.")
        elif target_agents_md.exists() and not target_agents_md.is_symlink():
            if agents_md_fingerprint is not None:
                current_fp = _compute_fingerprint(target_agents_md.read_text(encoding="utf-8"))
                if current_fp != agents_md_fingerprint and not force:
                    print("[INFO] Local AGENTS.md was hand-edited (fingerprint mismatch); preserving without overwriting.")
                    track_managed("AGENTS.md")
                else:
                    if current_fp != _compute_fingerprint(generated_content):
                        target_agents_md.write_text(generated_content, encoding="utf-8")
                        print("[*] Regenerated local AGENTS.md from hub rules + PROJECT.md.")
                    agents_md_fingerprint = _compute_fingerprint(generated_content)
                    track_managed("AGENTS.md")
            elif force:
                target_agents_md.write_text(generated_content, encoding="utf-8")
                agents_md_fingerprint = _compute_fingerprint(generated_content)
                track_managed("AGENTS.md")
                print("[*] Generated local AGENTS.md from hub rules + PROJECT.md.")
            else:
                print("[INFO] Existing untracked AGENTS.md preserved (not overwritten). Core rules are at .agents/CORE-AGENTS.md.")
        else:
            if target_agents_md.is_symlink():
                target_agents_md.unlink()
            target_agents_md.write_text(generated_content, encoding="utf-8")
            agents_md_fingerprint = _compute_fingerprint(generated_content)
            track_managed("AGENTS.md")
            print("[*] Generated local AGENTS.md from hub rules + PROJECT.md (excluded from Git).")
    elif _is_git_tracked(target, "AGENTS.md") and not force:
        print("[INFO] Preserving existing tracked AGENTS.md in target repo. Core rules are at .agents/CORE-AGENTS.md.")
    elif not target_agents_md.exists() or ("AGENTS.md" in old_managed and force):
        if target_agents_md.is_symlink():
            target_agents_md.unlink()
        local_content = _build_local_agents_md(target.name, hub_shared_rules)
        target_agents_md.write_text(local_content, encoding="utf-8")
        agents_md_fingerprint = _compute_fingerprint(local_content)
        track_managed("AGENTS.md")
        print("[*] Created project-local AGENTS.md overlay (excluded from Git).")
    elif "AGENTS.md" in old_managed and target_agents_md.exists():
        track_managed("AGENTS.md")
    else:
        print("[INFO] Existing untracked AGENTS.md preserved (not overwritten). Core rules are at .agents/CORE-AGENTS.md.")

    # 6. Sync MCP and AI Ignore
    _write_target_mcp_and_ignore(
        target,
        managed_paths,
        force=force,
        allowed_mcp=resolved_profile["mcp_servers"],
    )

    # 7. Prune stale managed paths when switching to a narrower profile
    new_set = set(managed_paths)
    stale_paths = sorted(old_managed - new_set, key=len, reverse=True)
    for stale in stale_paths:
        if stale in (CORE_STATE_REL, "AGENTS.md"):
            continue
        if any(active.startswith(stale + "/") for active in new_set):
            continue
        stale_target = target / stale
        if stale_target.is_symlink() or stale_target.exists():
            _safe_remove_path(stale_target)

    # 8. Write local state manifest
    track_managed(CORE_STATE_REL)
    state = {
        "version": "1.1.0",
        "profile": profile_name,
        "profiles": active_profiles,
        "hub_path": str(WORKSPACE_ROOT.resolve()),
        "hub_remote": _get_hub_remote(),
        "hub_commit": _get_hub_commit(),
        "mode": mode,
        "attached_at": existing_state.get("attached_at", _utc_now_iso()) if existing_state else _utc_now_iso(),
        "updated_at": _utc_now_iso(),
        "managed_paths": sorted(set(managed_paths)),
    }
    if agents_md_fingerprint is not None:
        state["agents_md_fingerprint"] = agents_md_fingerprint
    _save_target_state(target, state)

    # 9. IP Protection Layer 1: .npmignore (for publishable npm packages) & .git/info/exclude
    npm_ignore_managed = _sync_target_npmignore(target, state["managed_paths"], force=force)
    if npm_ignore_managed:
        print(f"🛡️  Updated npm pack exclusions: {target / '.npmignore'}")

    if git_dir is not None:
        exclude_file = git_dir / "info" / "exclude"
        exclude_lines = [".agents/"]
        for rel in ROOT_ADAPTER_FILES + [
            ".cursorignore",
            ".claudeignore",
            ".qwenignore",
            ".mcp.json",
            ".vscode/mcp.json",
            "opencode.json",
            ".qwen/settings.json",
        ]:
            if rel in state["managed_paths"] and not _is_git_tracked(target, rel):
                exclude_lines.append(rel)
        if ("AGENTS.md" in state["managed_paths"] or (target / "AGENTS.md").exists()) and not _is_git_tracked(target, "AGENTS.md"):
            exclude_lines.append("AGENTS.md")
        if npm_ignore_managed and not _is_git_tracked(target, ".npmignore"):
            exclude_lines.append(".npmignore")
        _update_managed_block(exclude_file, EXCLUDE_START, EXCLUDE_END, exclude_lines)
        print(f"🛡️  Updated invisible Git exclusions: {exclude_file}")

    # 10. IP Protection Layer 2: Pre-commit anti-leak hook
    if not no_hook:
        hook_ok, hook_msg = _install_ip_guard_hook(target, git_dir)
        print(f"{'🛡️ ' if hook_ok else '⚠️ '} {hook_msg}")

    # 11. Post-attach leak verification & fleet registration
    if git_dir is not None:
        leaks = _check_target_git_leaks(target, state)
        if leaks:
            print("⚠️  [LEAK WARNING] Git still sees private AI paths:")
            for item in leaks:
                print(f"    - {item}")
        else:
            print("🎉 [IP SAFE] Verified via `git status`: ZERO private AI files visible to Git.")
    npm_risk = _check_target_npm_leaks(target, state)
    if npm_risk:
        print(f"⚠️  [NPM LEAK RISK] {npm_risk}")
        print('    Add a `"files"` allowlist (e.g. `"files": ["dist"]`) to package.json and verify with `npm pack --dry-run`.')
    _record_attached_repo(target, profile_name, mode)
    print("")


def cmd_profile(args: argparse.Namespace) -> None:
    """Adds, removes, or lists active profiles on an attached target repository."""
    action = getattr(args, "profile_action", "list")
    target = Path(args.target).expanduser().resolve() if getattr(args, "target", None) else Path.cwd().resolve()
    state = _load_target_state(target)
    if not state:
        print(f"❌ Target is not attached to ai-frontend-core: {target}")
        print("   Run `ai-core attach --profile <name[,name2]>` first.")
        sys.exit(1)

    if action == "list":
        active = _get_state_profiles(state)
        print(f"Active profile(s) in {target}: {', '.join(active) if active else '(none)'}")
        return

    names = getattr(args, "names", None)
    if not names:
        print(f"❌ Missing profile name(s) for `profile {action}`.")
        sys.exit(1)

    attach_args = argparse.Namespace(
        target=str(target),
        mode=getattr(args, "mode", None) or state.get("mode", "symlink"),
        profile=None,
        add_profile=names if action == "add" else None,
        remove_profile=names if action == "remove" else None,
        force=False,
        allow_non_git=(_resolve_git_dir(target) is None),
        no_hook=False,
    )
    cmd_attach(attach_args)


def cmd_detach(args: argparse.Namespace) -> None:
    """Cleanly removes the attached ai-frontend-core layer, exclusions, and hook from a target repo."""
    target = Path(args.target).expanduser().resolve() if args.target else Path.cwd().resolve()
    purge = getattr(args, "purge", False)

    if target == WORKSPACE_ROOT.resolve():
        print("❌ Refusing to detach ai-frontend-core from itself.")
        sys.exit(1)

    state = _load_target_state(target)
    if not state:
        print(f"⚠️  No ai-frontend-core attachment found in: {target}")
        return

    print(f"\n🧹 Detaching ai-frontend-core from: {target}")
    managed = state.get("managed_paths", [])
    removed_count = 0

    for rel in sorted(managed, key=len, reverse=True):
        if rel == CORE_STATE_REL:
            continue
        p = target / rel
        if p.is_symlink() or p.exists():
            _safe_remove_path(p)
            removed_count += 1

    state_file = target / CORE_STATE_REL
    if state_file.exists():
        state_file.unlink()

    target_agents = target / ".agents"
    if target_agents.exists():
        if purge:
            shutil.rmtree(target_agents)
            print("[*] Purged .agents/ directory including local memory files.")
        else:
            for sub in [
                target_agents / "skills",
                target_agents / "agents",
                target_agents / "prompts",
                target_agents / "instructions",
                target_agents / "context",
                target_agents,
            ]:
                if sub.exists() and sub.is_dir() and not sub.is_symlink():
                    try:
                        sub.rmdir()
                    except OSError:
                        pass
            if target_agents.exists():
                print("[INFO] Preserved non-managed local files under .agents/ (e.g., project memory). Use --purge to delete all.")

    for maybe_empty in [target / ".vscode", target / ".github", target / ".qwen"]:
        if maybe_empty.exists() and maybe_empty.is_dir():
            try:
                maybe_empty.rmdir()
            except OSError:
                pass

    npmignore_file = target / ".npmignore"
    if npmignore_file.exists() and not _is_git_tracked(target, ".npmignore"):
        if _remove_managed_block(npmignore_file, EXCLUDE_START, EXCLUDE_END):
            if not npmignore_file.read_text(encoding="utf-8").strip():
                npmignore_file.unlink()
            print("[*] Removed managed block from .npmignore.")

    git_dir = _resolve_git_dir(target)
    if git_dir is not None:
        if _remove_managed_block(git_dir / "info" / "exclude", EXCLUDE_START, EXCLUDE_END):
            print("[*] Removed managed block from .git/info/exclude.")
        if _remove_ip_guard_hook(git_dir):
            print("[*] Removed anti-leak guard from .git/hooks/pre-commit.")

    _unrecord_attached_repo(target)
    print(f"✅ Detached cleanly ({removed_count} managed path(s) removed).\n")


def cmd_status(args: argparse.Namespace) -> None:
    """Reports attachment mode, hub parity, broken symlinks, and Git IP leak check for a target repo."""
    if getattr(args, "all", False):
        cfg = _load_core_registry_config()
        attached = cfg.get("attached_repos", {})
        current_commit = _get_hub_commit() or "unknown"
        print("\n======================= 🌐 Attached Repositories Fleet Status =======================")
        print(f"Active Core hub : {WORKSPACE_ROOT} (HEAD: {current_commit[:8]})")
        print(f"Fleet config    : {_get_core_config_file()}")
        if not attached:
            print("\n  (No attached repositories recorded yet. Run `ai-core attach` inside target repos.)")
            print("=====================================================================================\n")
            return
        print("")
        for repo_str, meta in sorted(attached.items()):
            rpath = Path(repo_str)
            if not rpath.exists():
                print(f"  ❌ [MISSING] {repo_str} (last profile: {meta.get('profile', '?')})")
                continue
            rstate = _load_target_state(rpath)
            if not rstate:
                print(f"  ⚪ [DETACHED] {repo_str}")
                continue
            rcommit = rstate.get("hub_commit") or "unknown"
            parity = "🟢 Synced" if rcommit == current_commit else f"⚠️  Drift ({rcommit[:8]})"
            rgit = _resolve_git_dir(rpath)
            rleaks = _check_target_git_leaks(rpath, rstate) if rgit is not None else []
            ip_str = "🟢 IP Clean" if not rleaks else f"❌ EXPOSED ({len(rleaks)})"
            rnpm = _check_target_npm_leaks(rpath, rstate)
            npm_str = " | ⚠️ npm-pack" if rnpm else ""
            print(
                f"  • {repo_str}\n"
                f"    Mode: {rstate.get('mode', '?')} | Profile: {rstate.get('profile', 'all')} | {parity} | {ip_str}{npm_str}"
            )
        print("=====================================================================================\n")
        return

    target = Path(args.target).expanduser().resolve() if args.target else Path.cwd().resolve()
    print("\n======================= 🔗 AI Frontend Core Status =======================")
    print(f"Target workspace : {target}")
    print(f"Active Core hub  : {WORKSPACE_ROOT}")

    if target == WORKSPACE_ROOT.resolve():
        cfg_path = _get_core_config_file()
        print("Role             : 🏠 Core Hub Repository (SSOT)")
        print(f"Hub HEAD commit  : {(_get_hub_commit() or 'unknown')[:12]}")
        print(f"Global config    : {cfg_path} ({'registered' if cfg_path.exists() else 'not registered'})")
        print("==========================================================================\n")
        return

    state = _load_target_state(target)
    if not state:
        print("Attachment       : ⚪ Not attached (run `ai-core attach` to inject core layer)")
        print("==========================================================================\n")
        return

    mode = state.get("mode", "unknown")
    attached_commit = state.get("hub_commit") or "unknown"
    current_commit = _get_hub_commit() or "unknown"
    commit_status = (
        "🟢 Up to date"
        if attached_commit == current_commit
        else f"⚠️  Drift (attached: {attached_commit[:8]} vs hub: {current_commit[:8]}; run `ai-core pull`)"
    )

    broken: List[str] = []
    for rel in state.get("managed_paths", []):
        p = target / rel
        if p.is_symlink() and not p.exists():
            broken.append(rel)

    npmignore_file = target / ".npmignore"
    if npmignore_file.exists() and not _is_git_tracked(target, ".npmignore"):
        if _remove_managed_block(npmignore_file, EXCLUDE_START, EXCLUDE_END):
            if not npmignore_file.read_text(encoding="utf-8").strip():
                npmignore_file.unlink()
            print("[*] Removed managed block from .npmignore.")

    git_dir = _resolve_git_dir(target)
    exclude_ok = False
    hook_ok = False
    if git_dir is not None:
        excl = git_dir / "info" / "exclude"
        exclude_ok = excl.exists() and EXCLUDE_START in excl.read_text(encoding="utf-8", errors="ignore")
        hook = git_dir / "hooks" / "pre-commit"
        hook_ok = hook.exists() and HOOK_START in hook.read_text(encoding="utf-8", errors="ignore")

    leaks = _check_target_git_leaks(target, state) if git_dir is not None else []
    npm_risk = _check_target_npm_leaks(target, state)

    print(f"Attachment       : 🟢 Attached ({mode} mode)")
    print(f"Profile          : {state.get('profile', 'all')}")
    print(f"Hub parity       : {commit_status}")
    print(f"Broken symlinks  : {'🟢 None' if not broken else '❌ ' + ', '.join(broken)}")
    print(f".git/info/exclude: {'🟢 Protected' if exclude_ok else '⚠️  Missing managed block'}")
    print(f"Pre-commit guard : {'🟢 Installed' if hook_ok else '⚠️  Not installed (or custom core.hooksPath)'}")
    print(f"Git leak check   : {'🟢 Clean (0 private files visible)' if not leaks else '❌ EXPOSED: ' + ', '.join(leaks)}")
    if (target / "package.json").is_file():
        print(f"npm pack check   : {'🟢 Protected' if not npm_risk else '⚠️  [NPM LEAK RISK] ' + npm_risk}")
    print("==========================================================================\n")
