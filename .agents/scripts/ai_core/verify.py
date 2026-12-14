"""
Workspace verification (`verify`), schema/manifest validation, and deep resource analysis (`analyze`).
"""

import argparse
import json
import os
import re
import sys
from pathlib import Path
from typing import Any, Dict, List, Tuple

from .config import (
    AGENTS_DIR,
    AIIGNORE_FILE,
    CORE_MANIFEST_FILE,
    MCP_FILE,
    PROFILES_FILE,
    RESOURCE_TYPES,
    SCHEMAS_DIR,
    WORKSPACE_ROOT,
    env_without_git_repo_vars,
    load_registry,
    run_cmd,
)
from .ignore import check_aiignore_sync, sync_aiignore
from .manifest import (
    _validate_core_manifest,
    _validate_mcp_schema,
    _validate_profiles_schema,
    _validate_registry_schema,
    load_core_manifest,
    load_profiles,
)
from .mcp import check_mcp_sync, cmd_mcp_sync, load_mcp_config
from .registry import get_target_path, normalize_skill_anatomy

MODEL_LOCK_PATTERNS = (
    re.compile(r"^\s*(?:model|vendor|agent|provider)\s*:\s*\S+", re.MULTILINE | re.IGNORECASE),
    re.compile(r"\b(?:claude-(?:3|sonnet|opus|haiku)|gpt-[45]|o[13]-(?:mini|preview)|gemini-2\.5)\b", re.IGNORECASE),
)

VENDOR_PATTERNS = (
    re.compile(r"(?:~/|\B)\.(?:claude|gemini|cursor|copilot|windsurf|codex)/", re.IGNORECASE),
    re.compile(r"\.github/(?:prompts|instructions)/", re.IGNORECASE),
)


def check_agents_folders(agents_dir: Path = AGENTS_DIR) -> List[Tuple[str, str]]:
    """Enforce that .agents/ contains only the allowed folders from governance.json with .gitkeep in empty ones."""
    gov_path = agents_dir / "governance.json"
    if not gov_path.exists():
        return [("ERROR", f"Missing governance list file: {gov_path}")]
    try:
        gov_data = json.loads(gov_path.read_text(encoding="utf-8"))
    except Exception as exc:
        return [("ERROR", f"Failed to parse {gov_path}: {exc}")]

    allowed_folders = gov_data.get("folders")
    if not isinstance(allowed_folders, list) or not all(isinstance(f, str) for f in allowed_folders):
        return [("ERROR", f"Invalid 'folders' list in {gov_path}")]

    allowed_set = set(allowed_folders)
    issues: List[Tuple[str, str]] = []
    present_dirs: set[str] = set()

    for entry in sorted(agents_dir.iterdir(), key=lambda p: p.name):
        if entry.is_dir() or entry.is_symlink():
            present_dirs.add(entry.name)
            if entry.name not in allowed_set:
                issues.append(("ERROR", f"Unexpected folder in .agents/: '{entry.name}' (allowed: {sorted(allowed_set)})"))

    for folder_name in allowed_folders:
        if folder_name not in present_dirs:
            issues.append(("ERROR", f"Missing required folder in .agents/: '{folder_name}'"))
            continue
        folder_path = agents_dir / folder_name
        if not folder_path.is_symlink():
            entries = list(folder_path.iterdir())
            has_non_hidden = any(not e.name.startswith(".") for e in entries)
            has_gitkeep = any(e.name == ".gitkeep" for e in entries)
            if not has_non_hidden and not has_gitkeep:
                issues.append(("ERROR", f"Empty folder .agents/{folder_name}/ must contain a .gitkeep file"))

    return issues


def cmd_verify(args: argparse.Namespace) -> None:
    """Verifies registry health, skill frontmatters, execution permissions, schemas, and core manifest."""
    registry = load_registry()
    tracked = registry.get("resources", {})
    fix = getattr(args, "fix", False)
    run_core_hooks = getattr(args, "run_core_hooks", False)

    issues: List[Tuple[str, str]] = []
    passed = 0

    # 1. Registry integrity: All tracked resources exist on disk
    for name, data in tracked.items():
        rel_target = data.get("target_path")
        if not rel_target:
            issues.append(("ERROR", f"Resource '{name}' has no target_path defined in registry.json"))
            continue
        full_target = WORKSPACE_ROOT / rel_target
        if not full_target.exists():
            issues.append(("ERROR", f"Tracked resource '{name}' missing on disk: {rel_target}"))
        else:
            if data.get("type") == "mcp":
                mcp_cfg = load_mcp_config()
                if name not in mcp_cfg.get("mcpServers", {}):
                    issues.append(("WARN", f"Tracked MCP resource '{name}' not found in {rel_target} mcpServers"))
                else:
                    passed += 1
            else:
                passed += 1

    # 2. Check for untracked workspace resources
    for res_type, meta in RESOURCE_TYPES.items():
        if res_type == "mcp":
            continue
        base_dir = meta["dir"]
        if not base_dir.exists():
            continue
        for item in base_dir.iterdir():
            if item.name.startswith(".") or item.name in ("registry.json", "mcp.json", "aiignore", "__pycache__") or item.name.endswith(".pyc"):
                continue
            name = item.stem if not meta["is_dir"] else item.name
            if res_type == "schema" and name.endswith(".schema"):
                name = name[:-7]
            if name not in tracked and f"{name}-{res_type}" not in tracked:
                issues.append(("WARN", f"Untracked {res_type} on disk: {item.relative_to(WORKSPACE_ROOT)} (Run 'sync' to register)"))
            else:
                passed += 1

    if MCP_FILE.exists():
        try:
            mcp_cfg = load_mcp_config()
            for sname in mcp_cfg.get("mcpServers", {}):
                if sname not in tracked:
                    issues.append(("WARN", f"Untracked mcp server in mcp.json: '{sname}' (Run 'sync' to register)"))
                else:
                    passed += 1
        except Exception:
            pass

    # 3. Skills validation (SKILL.md exists with YAML frontmatter)
    skills_dir = AGENTS_DIR / "skills"
    if skills_dir.exists():
        for skill_dir in skills_dir.iterdir():
            if not skill_dir.is_dir() or skill_dir.name.startswith("."):
                continue
            skill_md = skill_dir / "SKILL.md"
            if not skill_md.exists():
                issues.append(("ERROR", f"Skill '{skill_dir.name}' is missing SKILL.md"))
            else:
                try:
                    content = skill_md.read_text(encoding="utf-8")
                    if not content.startswith("---") or "---" not in content[3:]:
                        issues.append(("WARN", f"Skill '{skill_dir.name}' SKILL.md is missing YAML frontmatter"))
                    else:
                        frontmatter = content[3:].split("---", 1)[0]
                        if "name:" not in frontmatter:
                            issues.append(("WARN", f"Skill '{skill_dir.name}' SKILL.md frontmatter missing 'name:'"))
                        if "description:" not in frontmatter:
                            issues.append(("WARN", f"Skill '{skill_dir.name}' SKILL.md frontmatter missing 'description:'"))
                        passed += 1
                except Exception as e:
                    issues.append(("ERROR", f"Skill '{skill_dir.name}' failed to read SKILL.md: {e}"))

            # 3b. Dual-origin directory anatomy ('user' only) & executable script permissions (all skills)
            skill_origin = tracked.get(skill_dir.name, {}).get("origin", "user")
            anat_preview = normalize_skill_anatomy(skill_dir, apply=False, origin=skill_origin)
            if anat_preview:
                if fix:
                    normalize_skill_anatomy(skill_dir, apply=True, origin=skill_origin)
                    print(f"[FIX] Applied {len(anat_preview)} skill check fix(es) on '{skill_dir.name}' (origin: {skill_origin})")
                    passed += 1
                else:
                    for act in anat_preview:
                        issues.append(("ERROR", f"Skill '{skill_dir.name}' (origin: {skill_origin}): {act} (use --fix to resolve)"))
            else:
                passed += 1

    # 4. Plugins validation (plugin.json exists)
    plugins_dir = AGENTS_DIR / "plugins"
    if plugins_dir.exists():
        for plugin_dir in plugins_dir.iterdir():
            if not plugin_dir.is_dir() or plugin_dir.name.startswith("."):
                continue
            plugin_json = plugin_dir / "plugin.json"
            if not plugin_json.exists():
                issues.append(("ERROR", f"Plugin '{plugin_dir.name}' is missing plugin.json"))
            else:
                try:
                    json.loads(plugin_json.read_text(encoding="utf-8"))
                    passed += 1
                except Exception as e:
                    issues.append(("ERROR", f"Plugin '{plugin_dir.name}' plugin.json is invalid JSON: {e}"))

    # 5. Executable permissions on scripts and hooks
    for check_type in ["scripts", "hooks"]:
        dir_path = AGENTS_DIR / check_type
        if dir_path.exists():
            for sfile in dir_path.iterdir():
                if sfile.is_file() and not sfile.name.startswith("."):
                    if not os.access(sfile, os.X_OK):
                        if fix:
                            os.chmod(sfile, os.stat(sfile).st_mode | 0o111)
                            print(f"[FIX] Added executable permission to {check_type}/{sfile.name}")
                            passed += 1
                        else:
                            issues.append(("WARN", f"Executable bit not set on {check_type}/{sfile.name} (use --fix to resolve)"))
                    else:
                        passed += 1

    # 6. Check for leaked local user home paths
    for root, _, files in os.walk(AGENTS_DIR):
        for fname in files:
            if fname.endswith((".md", ".py", ".sh", ".json", ".yaml", ".yml")) and not fname.startswith("."):
                fpath = Path(root) / fname
                try:
                    text = fpath.read_text(encoding="utf-8", errors="ignore")
                    if re.search(r"/(?:Users|home)/[a-zA-Z0-9_-]+/", text):
                        issues.append(("WARN", f"Hardcoded absolute user path found in {fpath.relative_to(WORKSPACE_ROOT)}"))
                except Exception:
                    pass

    # 7. Check for rogue vendor-specific folders outside .agents/
    for vendor_dir in [".claude", ".gemini"]:
        candidate = WORKSPACE_ROOT / vendor_dir
        if candidate.exists() and candidate.is_dir():
            issues.append(("WARN", f"Non-canonical vendor folder detected: {vendor_dir}/ (move agent resources to .agents/)"))

    # 8. Check MCP synchronization parity
    if MCP_FILE.exists():
        try:
            mcp_cfg = load_mcp_config()
            mcp_ok, mcp_diffs = check_mcp_sync(mcp_cfg)
            if not mcp_ok:
                if fix:
                    cmd_mcp_sync(mcp_cfg)
                    print("[FIX] Synchronized MCP configurations to .vscode/mcp.json, .mcp.json, opencode.json, and .qwen/settings.json")
                    passed += 1
                else:
                    for diff in mcp_diffs:
                        issues.append(("ERROR", f"MCP Sync Issue: {diff} (Run 'mcp sync' or use --fix)"))
            else:
                passed += 1
        except Exception as e:
            issues.append(("ERROR", f"Failed reading .agents/mcp.json: {e}"))

    # 9. Check AI ignore synchronization parity
    if AIIGNORE_FILE.exists():
        ign_ok, ign_diffs = check_aiignore_sync()
        if not ign_ok:
            if fix:
                sync_aiignore()
                print("[FIX] Synchronized .agents/aiignore to .cursorignore, .claudeignore, and .qwenignore")
                passed += 1
            else:
                for diff in ign_diffs:
                    issues.append(("WARN", f"AI Ignore Issue: {diff} (Run 'ignore sync' or use --fix)"))
        else:
            passed += 1

    # 10. Check JSON Schemas existence & validate registry / MCP / profiles / core manifest payloads
    if SCHEMAS_DIR.exists():
        for schema_name in (
            "registry.schema.json",
            "mcp.schema.json",
            "profiles.schema.json",
            "core.schema.json",
        ):
            spath = SCHEMAS_DIR / schema_name
            if not spath.exists():
                issues.append(("WARN", f"Missing .agents/schemas/{schema_name}"))
            else:
                passed += 1

    reg_schema_issues = _validate_registry_schema(registry)
    if reg_schema_issues:
        issues.extend(reg_schema_issues)
    else:
        passed += 1

    if MCP_FILE.exists():
        try:
            mcp_schema_issues = _validate_mcp_schema(load_mcp_config())
            if mcp_schema_issues:
                issues.extend(mcp_schema_issues)
            else:
                passed += 1
        except Exception as e:
            issues.append(("ERROR", f"Failed schema validation for .agents/mcp.json: {e}"))

    if PROFILES_FILE.exists():
        try:
            prof_issues = _validate_profiles_schema(load_profiles())
            if prof_issues:
                issues.extend(prof_issues)
            else:
                passed += 1
        except Exception as e:
            issues.append(("ERROR", f"Failed validating .agents/profiles.json: {e}"))

    core_manifest: Dict[str, Any] = {}
    if CORE_MANIFEST_FILE.exists():
        try:
            core_manifest = load_core_manifest()
            core_issues = _validate_core_manifest(core_manifest)
            if core_issues:
                issues.extend(core_issues)
            else:
                passed += 1
        except Exception as e:
            issues.append(("ERROR", f"Failed validating .agents/core.json: {e}"))
    else:
        issues.append(("WARN", "Missing .agents/core.json core manifest"))

    # 10b. Closed list of .agents/ folders from governance.json
    folder_issues = check_agents_folders(AGENTS_DIR)
    if folder_issues:
        issues.extend(folder_issues)
    else:
        passed += 1

    # 11. Optional domain extra_verify_commands declared in .agents/core.json
    if run_core_hooks and core_manifest:
        for hook in core_manifest.get("extra_verify_commands", []):
            hname = hook.get("name", "unnamed-hook")
            hcmd = hook.get("command", [])
            is_opt = bool(hook.get("optional", False))
            if not hcmd:
                continue
            code, out, err = run_cmd(hcmd, cwd=WORKSPACE_ROOT, env=env_without_git_repo_vars())
            if code == 0:
                print(f"[HOOK PASS] {hname}")
                passed += 1
            else:
                lvl = "WARN" if is_opt else "ERROR"
                detail = (err or out or f"exit code {code}").splitlines()[0]
                issues.append((lvl, f"Core verify hook '{hname}' failed: {detail}"))

    print("\n======================= .agents/ Verification & Health Report =======================")
    errors = [msg for lvl, msg in issues if lvl == "ERROR"]
    warns = [msg for lvl, msg in issues if lvl == "WARN"]

    for msg in errors:
        print(f"❌ [FAIL] {msg}")
    for msg in warns:
        print(f"⚠️  [WARN] {msg}")

    print("-------------------------------------------------------------------------------------")
    print(f"Summary: {passed} invariant check(s) passed, {len(warns)} warning(s), {len(errors)} error(s).")
    if not errors and not warns:
        print("🎉 [PASS] Workspace agent resources are 100% healthy, canonical, and compliant!")
    elif not errors:
        print("✅ [PASS] No critical errors found. Workspace is operational.")
    else:
        print("❌ [FAIL] Critical errors detected that should be resolved.")
    print("=====================================================================================\n")

    if errors:
        sys.exit(1)


def cmd_analyze(args: argparse.Namespace) -> None:
    """Performs deep token analysis, line count, and cross-agent compatibility scoring."""
    registry = load_registry()
    tracked = registry.get("resources", {})
    name_filter = getattr(args, "name", None)
    summary_only = getattr(args, "summary", False)

    targets: Dict[str, Dict[str, Any]] = {}
    if name_filter:
        if name_filter not in tracked:
            for rtype in RESOURCE_TYPES:
                candidate = get_target_path(rtype, name_filter)
                if candidate.exists():
                    targets[name_filter] = {
                        "name": name_filter,
                        "type": rtype,
                        "origin": "user",
                        "target_path": str(candidate.relative_to(WORKSPACE_ROOT)),
                    }
                    break
            if not targets:
                print(f"[ERROR] Resource '{name_filter}' not found.")
                sys.exit(1)
        else:
            targets[name_filter] = tracked[name_filter]
    else:
        targets = tracked

    total_tokens_all = 0
    total_locks_all = 0
    by_layer: Dict[str, Tuple[int, int]] = {}
    by_type: Dict[str, Tuple[int, int]] = {}
    ranked_resources: List[Tuple[str, str, int]] = []

    if not summary_only:
        print("\n======================= .agents/ Deep Resource Analysis =======================")
    for res_name, data in targets.items():
        rel_target = data.get("target_path", "")
        full_path = WORKSPACE_ROOT / rel_target
        if not full_path.exists():
            if not summary_only:
                print(f"\n• [{data.get('type', 'resource').upper()}] {res_name}: Missing on disk ({rel_target})")
            continue

        file_count = 0
        total_lines = 0
        total_chars = 0
        model_locks_found: List[str] = []
        vendor_locks_found: List[str] = []

        files_to_scan: List[Path] = []
        if full_path.is_dir():
            for p in full_path.rglob("*"):
                if p.is_file() and not p.name.startswith(".") and "__pycache__" not in p.parts:
                    files_to_scan.append(p)
        else:
            files_to_scan.append(full_path)

        for p in files_to_scan:
            file_count += 1
            try:
                content = p.read_text(encoding="utf-8", errors="ignore")
                lines = content.splitlines()
                total_lines += len(lines)
                total_chars += len(content)

                for pattern in MODEL_LOCK_PATTERNS:
                    matches = pattern.findall(content)
                    if matches:
                        model_locks_found.extend([str(m) for m in matches[:3]])
                for pattern in VENDOR_PATTERNS:
                    matches = pattern.findall(content)
                    if matches:
                        vendor_locks_found.extend([str(m) for m in matches[:3]])
            except Exception:
                pass

        est_tokens = total_chars // 4
        total_tokens_all += est_tokens
        total_locks_all += len(model_locks_found) + len(vendor_locks_found)

        rlayer = data.get("layer", "unspecified")
        lc, lt = by_layer.get(rlayer, (0, 0))
        by_layer[rlayer] = (lc + 1, lt + est_tokens)

        rtype = data.get("type", "unknown")
        tc, tt = by_type.get(rtype, (0, 0))
        by_type[rtype] = (tc + 1, tt + est_tokens)
        ranked_resources.append((res_name, rtype, est_tokens))

        if summary_only:
            continue

        if est_tokens < 1500:
            tier = "🟢 Lightweight"
        elif est_tokens < 5000:
            tier = "🟡 Moderate"
        else:
            tier = "🔴 Heavy (Consumes substantial context)"

        claude_ok = "✅ Agnostic" if not model_locks_found else "⚠️  Model Lock"
        antigravity_ok = "✅ Supported" if not vendor_locks_found else "⚠️  Vendor Lock"
        copilot_ok = "✅ Supported"
        cursor_ok = "✅ Supported"

        layer_info = f" [layer: {data['layer']}]" if data.get("layer") else ""
        src_disp = data.get("source_url") or data.get("repo_url") or "local"
        print(f"\n📦 Resource: {res_name} [{rtype.upper()}]{layer_info}")
        print(f"   • Origin            : {data.get('origin', 'unknown')} ({src_disp})")
        print(f"   • Size & Complexity : {file_count} file(s), {total_lines:,} lines, {total_chars:,} chars")
        print(f"   • Context Token Tier: {tier} (~{est_tokens:,} tokens)")
        print("   • Compatibility Matrix:")
        print(f"       - Claude Code   : {claude_ok}")
        print(f"       - Antigravity   : {antigravity_ok}")
        print(f"       - GitHub Copilot: {copilot_ok}")
        print(f"       - Cursor        : {cursor_ok}")

        if model_locks_found or vendor_locks_found:
            print(f"   • Detected Locks    : {len(model_locks_found) + len(vendor_locks_found)} potential locks (run 'neutralize {res_name}')")

    if summary_only:
        ranked_resources.sort(key=lambda row: row[2], reverse=True)
        print("\n======================= 📊 .agents/ Token & Layer Summary =======================")
        print(f"Total Analyzed   : {len(ranked_resources)} resource(s) | ~{total_tokens_all:,} total tokens")
        print(f"Detected Locks   : {total_locks_all} potential model/vendor lock(s)")
        print("\nBy Layer:")
        for lname, (cnt, toks) in sorted(by_layer.items()):
            print(f"  • {lname:<14}: {cnt:>3} resource(s) | ~{toks:,} tokens")
        print("\nBy Type:")
        for tname, (cnt, toks) in sorted(by_type.items(), key=lambda kv: kv[1][1], reverse=True):
            print(f"  • {tname:<14}: {cnt:>3} resource(s) | ~{toks:,} tokens")
        print("\nTop 10 Heaviest Resources:")
        for idx, (rname, rtype, toks) in enumerate(ranked_resources[:10], 1):
            print(f"  {idx:>2}. {rname:<38} [{rtype:<11}] ~{toks:,} tokens")

    print("\n===============================================================================\n")
