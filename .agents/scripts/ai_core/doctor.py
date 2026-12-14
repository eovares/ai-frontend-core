"""
Workspace environment diagnostics (`doctor`) and scaffolding (`init`) for ai_core.
"""

import argparse
import hashlib
import json
import os
import re
import shutil
import sys
from pathlib import Path
from typing import List, Tuple

from .adapters import check_adapters, load_governance_adapters
from .conform import audit_context, detect_active_worktrees
from .config import (
    AGENTS_DIR,
    AIIGNORE_FILE,
    CORE_MANIFEST_FILE,
    MCP_FILE,
    SCHEMAS_DIR,
    WORKSPACE_ROOT,
)
from .ignore import check_aiignore_sync, sync_aiignore
from .manifest import _validate_core_manifest, load_core_manifest
from .mcp import check_mcp_sync, cmd_mcp_sync, load_mcp_config


def check_agents_md_fingerprint(target: Path) -> List[Tuple[str, str, str]]:
    """Warn if local AGENTS.md has been hand-edited compared to .agents/.core-state.json."""
    state_file = target / ".agents" / ".core-state.json"
    agents_md = target / "AGENTS.md"
    if not state_file.exists() or not agents_md.exists():
        return []
    try:
        state = json.loads(state_file.read_text(encoding="utf-8"))
    except Exception:
        return []
    expected_fp = state.get("agents_md_fingerprint")
    if not expected_fp:
        return []
    actual_fp = hashlib.sha256(agents_md.read_text(encoding="utf-8").encode("utf-8")).hexdigest()
    if actual_fp != expected_fp:
        return [(
            "WARN",
            "Architecture",
            "Local AGENTS.md has been hand-edited (fingerprint mismatch with .agents/.core-state.json); sync will not overwrite it.",
        )]
    return []


def check_shared_rules_current(target: Path) -> List[Tuple[str, str, str]]:
    """Warn when AGENTS.md does not contain the current shared rules (spec/shared-rules R7)."""
    shared = target / ".agents" / "instructions" / "shared-rules.md"
    agents_md = target / "AGENTS.md"
    if not shared.is_file() or not agents_md.is_file():
        return []
    shared_text = shared.read_text(encoding="utf-8").rstrip()
    if shared_text in agents_md.read_text(encoding="utf-8"):
        return []
    return [(
        "WARN",
        "Architecture",
        "AGENTS.md does not contain the current shared rules; run `generate-agents-md` (hub) or `ai-core pull` (attached repository).",
    )]


def check_context_dir(target: Path) -> List[Tuple[str, str, str]]:
    """Report missing headers, files outside index, and topics active > 30 days."""
    audit = audit_context(target)
    findings: List[Tuple[str, str, str]] = []
    for item in audit.get("missing_headers", []):
        findings.append(("WARN", "Context", f"Context topic missing header(s) {item['missing']}: {item['path']}"))
    for p in audit.get("outside_index", []):
        findings.append(("WARN", "Context", f"Context file outside index (README.md): {p}"))
    for p in audit.get("stale_active", []):
        findings.append(("WARN", "Context", f"Context topic active for more than 30 days: {p}"))
    return findings


def check_active_worktrees(target: Path) -> List[Tuple[str, str, str]]:
    """Report active git worktrees or Orca worktree sessions."""
    return [("WARN", "Worktrees", w) for w in detect_active_worktrees(target)]


def cmd_doctor(args: argparse.Namespace) -> None:
    """Performs comprehensive diagnostics on environment, adapters, MCP, and security."""
    print("\n======================= 🩺 Agent Environment Diagnostics (Doctor) =======================")
    checks: List[Tuple[str, str, str]] = []  # (status, category, message)

    # 1. System environment
    py_ver = f"{sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}"
    if sys.version_info >= (3, 8):
        checks.append(("PASS", "System", f"Python version {py_ver} (>= 3.8 supported)"))
    else:
        checks.append(("FAIL", "System", f"Python version {py_ver} is too old (>= 3.8 required)"))

    node_found = shutil.which("node") is not None
    npx_found = shutil.which("npx") is not None
    if npx_found:
        checks.append(("PASS", "System", "npx executable is available for MCP servers"))
    elif node_found:
        checks.append(("WARN", "System", "node is available, but npx was not found in PATH"))
    else:
        checks.append(("WARN", "System", "Node.js / npx not detected (required for npx-based MCP servers)"))

    git_found = shutil.which("git") is not None
    if git_found:
        checks.append(("PASS", "System", "Git CLI is available"))
    else:
        checks.append(("FAIL", "System", "Git CLI not found in PATH"))

    # 2. SSOT, Core Manifest & Adapters
    agents_md = WORKSPACE_ROOT / "AGENTS.md"
    if agents_md.exists():
        checks.append(("PASS", "Architecture", "Canonical AGENTS.md (SSOT) exists in workspace root"))
    else:
        checks.append(("FAIL", "Architecture", "AGENTS.md (SSOT) is missing from workspace root"))

    checks.extend(check_agents_md_fingerprint(WORKSPACE_ROOT))
    checks.extend(check_shared_rules_current(WORKSPACE_ROOT))
    checks.extend(check_context_dir(WORKSPACE_ROOT))
    checks.extend(check_active_worktrees(WORKSPACE_ROOT))

    if CORE_MANIFEST_FILE.exists():
        try:
            manifest = load_core_manifest()
            m_errs = _validate_core_manifest(manifest)
            if m_errs:
                for _, merr in m_errs:
                    checks.append(("FAIL", "Architecture", merr))
            else:
                checks.append((
                    "PASS",
                    "Architecture",
                    f"Core manifest (.agents/core.json) valid: name={manifest['name']} v{manifest['version']} "
                    f"(priority={manifest['priority']}, requires={manifest['requires']})",
                ))
        except Exception as exc:
            checks.append(("FAIL", "Architecture", f"Invalid .agents/core.json: {exc}"))
    else:
        checks.append(("WARN", "Architecture", ".agents/core.json manifest is missing"))

    checks.extend(check_adapters(WORKSPACE_ROOT, load_governance_adapters()))
    editorconfig = WORKSPACE_ROOT / ".editorconfig"
    if editorconfig.exists():
        checks.append(("PASS", "Adapters", "EditorConfig (.editorconfig) configured"))
    else:
        checks.append(("WARN", "Adapters", "Adapter for EditorConfig is missing: .editorconfig"))

    # 3. AI Ignore SSOT
    if AIIGNORE_FILE.exists():
        checks.append(("PASS", "AI Ignore", ".agents/aiignore SSOT exists"))
        ign_ok, ign_errs = check_aiignore_sync()
        if ign_ok:
            checks.append(("PASS", "AI Ignore", ".cursorignore, .claudeignore, and .qwenignore are fully in sync"))
        else:
            for err in ign_errs:
                checks.append(("WARN", "AI Ignore", err))
    else:
        checks.append(("WARN", "AI Ignore", ".agents/aiignore is missing (create with default exclusion rules)"))

    # 4. MCP Configuration & Sync
    if MCP_FILE.exists():
        checks.append(("PASS", "MCP", ".agents/mcp.json SSOT exists"))
        try:
            mcp_cfg = load_mcp_config()
            srv_count = len(mcp_cfg.get("mcpServers", {}))
            checks.append(("PASS", "MCP", f"{srv_count} MCP server(s) configured in .agents/mcp.json"))
            mcp_ok, mcp_errs = check_mcp_sync(mcp_cfg)
            if mcp_ok:
                checks.append(("PASS", "MCP", "Adapters (.vscode/mcp.json, .mcp.json, opencode.json, .qwen/settings.json) in sync"))
            else:
                for err in mcp_errs:
                    checks.append(("FAIL", "MCP", err))
        except Exception as e:
            checks.append(("FAIL", "MCP", f"Error parsing .agents/mcp.json: {e}"))
    else:
        checks.append(("WARN", "MCP", ".agents/mcp.json is missing"))

    # 5. JSON Schemas
    required_schemas = (
        "registry.schema.json",
        "mcp.schema.json",
        "profiles.schema.json",
        "core.schema.json",
    )
    missing_schemas = [s for s in required_schemas if not (SCHEMAS_DIR / s).exists()]
    if not missing_schemas:
        checks.append(("PASS", "Schemas", "All 4 JSON schemas present in .agents/schemas/"))
    else:
        checks.append(("WARN", "Schemas", f"Missing schema(s) in .agents/schemas/: {', '.join(missing_schemas)}"))

    # 6. Security & Leaks
    leak_patterns = [
        (r"AIza[0-9A-Za-z-_]{35}", "Google API Key"),
        (r"(?<![A-Za-z0-9])sk-[a-zA-Z0-9_-]{20,}", "OpenAI/Anthropic API Key"),
        (r"ghp_[a-zA-Z0-9]{36}", "GitHub Personal Access Token"),
    ]
    leaks_found = 0
    for root, _, files in os.walk(AGENTS_DIR):
        for fname in files:
            if fname.endswith((".md", ".py", ".sh", ".json", ".yaml", ".yml")) and not fname.startswith("."):
                fpath = Path(root) / fname
                try:
                    text = fpath.read_text(encoding="utf-8", errors="ignore")
                    for pat, desc in leak_patterns:
                        if re.search(pat, text):
                            checks.append(("FAIL", "Security", f"Possible {desc} leaked in {fpath.relative_to(WORKSPACE_ROOT)}"))
                            leaks_found += 1
                except Exception:
                    pass
    if leaks_found == 0:
        checks.append(("PASS", "Security", "No exposed API keys or credentials detected in .agents/"))

    categories = ["System", "Architecture", "Adapters", "AI Ignore", "MCP", "Schemas", "Security"]
    total_passed = 0
    total_warn = 0
    total_fail = 0

    for cat in categories:
        cat_checks = [c for c in checks if c[1] == cat]
        if not cat_checks:
            continue
        print(f"\n📂 [{cat}]")
        for status, _, msg in cat_checks:
            if status == "PASS":
                print(f"  🟢 [OK] {msg}")
                total_passed += 1
            elif status == "WARN":
                print(f"  ⚠️  [WARN] {msg}")
                total_warn += 1
            else:
                print(f"  ❌ [FAIL] {msg}")
                total_fail += 1

    print("\n-------------------------------------------------------------------------------------")
    print(f"Diagnostics: {total_passed} passed, {total_warn} warning(s), {total_fail} failure(s).")
    if total_fail == 0:
        print("🎉 [HEALTHY] Your workspace configuration is in optimal shape!")
    else:
        print("⚠️  [ACTION REQUIRED] Address the failing checks above to ensure full agent capability.")
    print("=====================================================================================\n")


def cmd_init(args: argparse.Namespace) -> None:
    """Scaffold or initialize project context and stack in AGENTS.md."""
    print("\n======================= 🚀 Initialize Universal AI Workspace =======================")
    agents_md = WORKSPACE_ROOT / "AGENTS.md"
    if not agents_md.exists():
        print("❌ AGENTS.md not found in workspace root.")
        return

    content = agents_md.read_text(encoding="utf-8")

    project_name = getattr(args, "name", None)
    stack = getattr(args, "stack", None)
    goal = getattr(args, "goal", None)
    author = getattr(args, "author", None)
    non_interactive = getattr(args, "non_interactive", False)

    if not non_interactive:
        if not project_name:
            try:
                def_name = WORKSPACE_ROOT.name
                val = input(f"Enter project name [{def_name}]: ").strip()
                project_name = val if val else def_name
            except (KeyboardInterrupt, EOFError):
                print("\n[INFO] Cancelled.")
                return

        if not stack:
            try:
                val = input("Enter technologies / stack (e.g. React 19, Vite, TypeScript, Tailwind): ").strip()
                stack = val if val else "To be defined based on project requirements"
            except (KeyboardInterrupt, EOFError):
                print("\n[INFO] Cancelled.")
                return

        if not goal:
            try:
                val = input("Enter project goal / purpose: ").strip()
                goal = val if val else "Provide a clean, scalable workspace architecture"
            except (KeyboardInterrupt, EOFError):
                print("\n[INFO] Cancelled.")
                return

        if not author:
            try:
                val = input("Enter author / maintainer name (optional): ").strip()
                author = val if val else ""
            except (KeyboardInterrupt, EOFError):
                pass
    else:
        project_name = project_name or WORKSPACE_ROOT.name
        stack = stack or "To be defined based on project requirements"
        goal = goal or "Provide a clean, scalable workspace architecture"

    content = re.sub(r"- \*\*Project\*\*:.*", f"- **Project**: `{project_name}`", content)
    content = re.sub(r"- \*\*Stack / Technologies\*\*:.*", f"- **Stack / Technologies**: {stack}", content)
    content = re.sub(r"- \*\*Goal\*\*:.*", f"- **Goal**: {goal}", content)

    agents_md.write_text(content, encoding="utf-8")
    print(f"[*] Updated {agents_md.name} with project context:")
    print(f"    • Name : {project_name}")
    print(f"    • Stack: {stack}")
    print(f"    • Goal : {goal}")

    if MCP_FILE.exists():
        cmd_mcp_sync(load_mcp_config())

    if AIIGNORE_FILE.exists():
        sync_aiignore()

    print("\n✅ Initialization complete. Running environment doctor...")
    cmd_doctor(args)
