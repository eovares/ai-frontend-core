"""
Core configuration, path constants, registry I/O, and multi-core hub registration
for the modular ai_core engine.
"""

import argparse
import datetime
import json
import os
import re
import stat
import subprocess
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

# config.py lives at <WORKSPACE_ROOT>/.agents/scripts/ai_core/config.py (4 parents to root)
WORKSPACE_ROOT = Path(__file__).resolve().parent.parent.parent.parent
AGENTS_DIR = WORKSPACE_ROOT / ".agents"
REGISTRY_FILE = AGENTS_DIR / "registry.json"
MCP_FILE = AGENTS_DIR / "mcp.json"
PROFILES_FILE = AGENTS_DIR / "profiles.json"
CORE_MANIFEST_FILE = AGENTS_DIR / "core.json"
AIIGNORE_FILE = AGENTS_DIR / "aiignore"
CURSORIGNORE_FILE = WORKSPACE_ROOT / ".cursorignore"
CLAUDEIGNORE_FILE = WORKSPACE_ROOT / ".claudeignore"
QWENIGNORE_FILE = WORKSPACE_ROOT / ".qwenignore"
OPENCODE_MCP_FILE = WORKSPACE_ROOT / "opencode.json"
QWEN_SETTINGS_FILE = WORKSPACE_ROOT / ".qwen" / "settings.json"
SCHEMAS_DIR = AGENTS_DIR / "schemas"

RESOURCE_TYPES: Dict[str, Dict[str, Any]] = {
    "skill": {
        "dir": AGENTS_DIR / "skills",
        "is_dir": True,
        "entry_file": "SKILL.md",
    },
    "agent": {
        "dir": AGENTS_DIR / "agents",
        "is_dir": False,
        "extension": ".md",
    },
    "instruction": {
        "dir": AGENTS_DIR / "instructions",
        "is_dir": False,
        "extension": ".md",
    },
    "plugin": {
        "dir": AGENTS_DIR / "plugins",
        "is_dir": True,
        "entry_file": "plugin.json",
    },
    "prompt": {
        "dir": AGENTS_DIR / "prompts",
        "is_dir": False,
        "extension": ".md",
    },
    "script": {
        "dir": AGENTS_DIR / "scripts",
        "is_dir": False,
        "extension": "",
    },
    "hook": {
        "dir": AGENTS_DIR / "hooks",
        "is_dir": False,
        "extension": "",
    },
    "schema": {
        "dir": AGENTS_DIR / "schemas",
        "is_dir": False,
        "extension": ".schema.json",
    },
    "mcp": {
        "dir": AGENTS_DIR,
        "is_dir": False,
        "file": MCP_FILE,
    },
}

TYPE_ALIASES: Dict[str, str] = {
    "skills": "skill",
    "agents": "agent",
    "instructions": "instruction",
    "plugins": "plugin",
    "prompts": "prompt",
    "scripts": "script",
    "hooks": "hook",
    "schemas": "schema",
    "schema": "schema",
    "mcp": "mcp",
    "mcps": "mcp",
    "mcp-server": "mcp",
    "mcp-servers": "mcp",
    "mcpserver": "mcp",
}

# Hub distribution & IP protection constants
CORE_CONFIG_DIR = Path.home() / ".config" / "ai-core"
CORE_CONFIG_FILE = CORE_CONFIG_DIR / "config.json"
CORE_STATE_REL = ".agents/.core-state.json"

EXCLUDE_START = "# >>> ai-frontend-core managed exclusions (DO NOT REMOVE) >>>"
EXCLUDE_END = "# <<< ai-frontend-core managed exclusions <<<"
HOOK_START = "# >>> ai-frontend-core ip-guard (DO NOT REMOVE) >>>"
HOOK_END = "# <<< ai-frontend-core ip-guard <<<"

SHARED_AGENT_SUBDIRS = [
    "skills",
    "agents",
    "hooks",
    "plugins",
    "prompts",
    "schemas",
    "scripts",
]
SHARED_AGENT_FILES = ["mcp.json", "aiignore", "registry.json", "governance.json"]
# Instruction files every attached repository receives, whatever its profile: the shared rules name them.
ALWAYS_INSTRUCTIONS = (
    "shared-rules.md",
    "document-locations.md",
    "sdd-spec-tracks.md",
    "delivery-workflow.md",
    "quality-iso25010.md",
)
ROOT_ADAPTER_FILES = [
    "CLAUDE.md",
    "GEMINI.md",
    "QWEN.md",
    ".cursorrules",
    ".windsurfrules",
    ".github/copilot-instructions.md",
]
LLM_VENDOR_EXCLUSIONS = [
    "CODEX.md",
    "KIMI.md",
    ".claude/",
    ".gemini/",
    ".cursor/",
    ".windsurf/",
    ".codex/",
    ".opencode/",
    ".qwen/",
    ".kimi/",
    ".hermes/",
]
PROTECTED_IP_PREFIXES = (
    ".agents/",
    ".agents",
    "CLAUDE.md",
    "GEMINI.md",
    "QWEN.md",
    ".cursorrules",
    ".windsurfrules",
    ".cursorignore",
    ".claudeignore",
    ".qwenignore",
    ".mcp.json",
    ".vscode/mcp.json",
    "opencode.json",
    ".qwen/settings.json",
    ".qwen/",
    ".github/copilot-instructions.md",
)


def normalize_type(raw_type: str) -> str:
    cleaned = raw_type.lower().strip()
    return TYPE_ALIASES.get(cleaned, cleaned)


def get_default_author() -> str:
    try:
        proc = subprocess.run(
            ["git", "config", "user.name"],
            stdout=subprocess.PIPE,
            text=True,
            check=False,
        )
        name = proc.stdout.strip()
        if name:
            return name
    except Exception:
        pass
    return "user"


def load_registry() -> Dict[str, Any]:
    if not REGISTRY_FILE.exists():
        return {
            "$schema": "https://json-schema.org/draft/2020-12/schema",
            "version": "1.1.0",
            "description": "Registry tracking all agent resources (.agents/), including user-created items and external repository sources.",
            "resources": {},
        }
    try:
        with open(REGISTRY_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            data.setdefault("version", "1.1.0")
            data.setdefault("resources", {})
            return data
    except Exception as e:
        print(f"[WARN] Error reading registry.json: {e}", file=sys.stderr)
        return {"version": "1.1.0", "resources": {}}


def save_registry(data: Dict[str, Any]) -> None:
    REGISTRY_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(REGISTRY_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
        f.write("\n")


def env_without_git_repo_vars() -> Dict[str, str]:
    """Environment without the repository variables Git exports to hooks (GIT_DIR, GIT_INDEX_FILE, ...)."""
    names = subprocess.run(
        ["git", "rev-parse", "--local-env-vars"], capture_output=True, text=True, check=True
    ).stdout.split()
    return {key: value for key, value in os.environ.items() if key not in names}


def run_cmd(cmd: list, cwd: Optional[Path] = None, env: Optional[Dict[str, str]] = None) -> Tuple[int, str, str]:
    proc = subprocess.run(
        cmd,
        cwd=cwd,
        env=env,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    return proc.returncode, proc.stdout.strip(), proc.stderr.strip()


def _utc_now_iso() -> str:
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _run_git(repo: Path, git_args: List[str]) -> Tuple[int, str, str]:
    proc = subprocess.run(
        ["git", "-C", str(repo)] + git_args,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        check=False,
    )
    return proc.returncode, proc.stdout.strip(), proc.stderr.strip()


def _resolve_git_dir(target: Path) -> Optional[Path]:
    rc, out, _ = _run_git(target, ["rev-parse", "--git-dir"])
    if rc != 0 or not out:
        return None
    git_dir = Path(out)
    if not git_dir.is_absolute():
        git_dir = (target / git_dir).resolve()
    return git_dir


def _is_git_tracked(target: Path, rel_path: str) -> bool:
    rc, _, _ = _run_git(target, ["ls-files", "--error-unmatch", rel_path])
    return rc == 0


def _get_hub_commit() -> Optional[str]:
    rc, out, _ = _run_git(WORKSPACE_ROOT, ["rev-parse", "HEAD"])
    return out if rc == 0 and out else None


def _get_hub_remote() -> Optional[str]:
    rc, out, _ = _run_git(WORKSPACE_ROOT, ["remote", "get-url", "origin"])
    return out if rc == 0 and out else None


def _infer_core_name(hub_path: Path) -> str:
    """Infers a clean profile name (e.g., frontend, backend, database) from the hub directory name."""
    raw = hub_path.name.lower()
    raw = re.sub(r"^ai[-_]", "", raw)
    raw = re.sub(r"[-_](core|starter|hub)$", "", raw)
    return raw or "default"


def _get_core_config_file() -> Path:
    """Returns AI_CORE_CONFIG_FILE override if set, else ~/.config/ai-core/config.json."""
    env_cfg = os.environ.get("AI_CORE_CONFIG_FILE", "").strip()
    if env_cfg:
        return Path(env_cfg).expanduser().resolve()
    return CORE_CONFIG_FILE


def _load_core_registry_config() -> Dict[str, Any]:
    cfg_file = _get_core_config_file()
    if not cfg_file.exists():
        return {"default_core": None, "cores": {}, "attached_repos": {}}
    try:
        data = json.loads(cfg_file.read_text(encoding="utf-8"))
        data.setdefault("cores", {})
        data.setdefault("attached_repos", {})
        return data
    except Exception:
        return {"default_core": None, "cores": {}, "attached_repos": {}}


def _save_core_registry_config(cfg: Dict[str, Any]) -> Path:
    cfg_file = _get_core_config_file()
    cfg_file.parent.mkdir(parents=True, exist_ok=True)
    with open(cfg_file, "w", encoding="utf-8") as f:
        json.dump(cfg, f, indent=2)
        f.write("\n")
    return cfg_file


def _record_attached_repo(
    target: Path, profile: str, mode: str, core_name: Optional[str] = None
) -> None:
    """Records an attached target repository in the fleet index of AI core config."""
    try:
        cfg = _load_core_registry_config()
        cfg.setdefault("attached_repos", {})[str(target.resolve())] = {
            "core": core_name or _infer_core_name(WORKSPACE_ROOT),
            "hub_path": str(WORKSPACE_ROOT.resolve()),
            "profile": profile,
            "mode": mode,
            "updated_at": _utc_now_iso(),
        }
        _save_core_registry_config(cfg)
    except OSError as exc:
        print(f"[WARN] Could not update fleet registry ({_get_core_config_file()}): {exc}", file=sys.stderr)


def _unrecord_attached_repo(target: Path) -> bool:
    """Removes a target repository from the fleet index of AI core config."""
    try:
        cfg = _load_core_registry_config()
        attached = cfg.get("attached_repos", {})
        key = str(target.resolve())
        if key in attached:
            del attached[key]
            _save_core_registry_config(cfg)
            return True
    except OSError:
        pass
    return False


def cmd_register(args: argparse.Namespace) -> None:
    """Registers a named core hub profile (e.g., frontend, backend, database) in ~/.config/ai-core/config.json."""
    hub_path = Path(args.path).expanduser().resolve() if getattr(args, "path", None) else WORKSPACE_ROOT.resolve()
    if not (hub_path / ".agents" / "scripts" / "agents-manager.py").exists():
        print(f"❌ Invalid core hub path (missing .agents/scripts/agents-manager.py): {hub_path}")
        sys.exit(1)

    core_name = getattr(args, "core_name", None) or _infer_core_name(hub_path)
    set_default = getattr(args, "default", False)

    rc, remote_out, _ = _run_git(hub_path, ["remote", "get-url", "origin"])
    remote_url = remote_out if rc == 0 and remote_out else None

    cfg = _load_core_registry_config()
    cfg["cores"][core_name] = {
        "hub_path": str(hub_path),
        "remote": remote_url,
        "updated_at": _utc_now_iso(),
    }
    if set_default or not cfg.get("default_core") or len(cfg["cores"]) == 1:
        cfg["default_core"] = core_name
        cfg["hub_path"] = str(hub_path)  # Backward-compatible top-level pointer

    cfg_file = _save_core_registry_config(cfg)

    is_def = " (default)" if cfg.get("default_core") == core_name else ""
    print(f"✅ Registered core profile '{core_name}'{is_def} -> {hub_path}")
    print(f"   Config saved to: {cfg_file}")
    print(f"   Usage: ai-core --core {core_name} attach  (or omit --core for default)")


def cmd_cores(args: argparse.Namespace) -> None:
    """Lists all registered AI core profiles (e.g., frontend, backend, database)."""
    cfg = _load_core_registry_config()
    cores = cfg.get("cores", {})
    default_core = cfg.get("default_core")

    print("\n======================= 🌐 Registered AI Core Profiles =======================")
    if not cores:
        print("  (No cores registered yet. Run `register --core-name frontend` inside a core repo.)")
    else:
        for name, meta in sorted(cores.items()):
            hpath = meta.get("hub_path", "")
            ok = Path(hpath).exists() and (Path(hpath) / ".agents" / "scripts" / "agents-manager.py").exists()
            badge = "⭐ [DEFAULT]" if name == default_core else "   "
            health = "🟢" if ok else "❌ (missing)"
            print(f"  {health} {name:<14} {badge:<12} -> {hpath}")
            if meta.get("remote"):
                print(f"     remote: {meta['remote']}")
    print("==============================================================================\n")


def cmd_install_cli(args: argparse.Namespace) -> None:
    """Installs the global ai-core CLI launcher into PATH and registers this hub."""
    cmd_register(
        argparse.Namespace(
            path=str(WORKSPACE_ROOT),
            core_name=getattr(args, "core_name", None),
            default=True,
        )
    )

    bin_dir = Path(args.bin_dir).expanduser().resolve()
    cli_name = args.name
    bin_dir.mkdir(parents=True, exist_ok=True)

    launcher_src = AGENTS_DIR / "scripts" / "ai-core"
    if not launcher_src.exists():
        print(f"❌ Missing CLI launcher script: {launcher_src}")
        sys.exit(1)

    os.chmod(launcher_src, os.stat(launcher_src).st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)
    dest = bin_dir / cli_name
    if dest.is_symlink() or dest.exists():
        dest.unlink()
    os.symlink(launcher_src.resolve(), dest)

    print(f"✅ Installed global CLI: {dest} -> {launcher_src.resolve()}")
    path_entries = [Path(p).expanduser().resolve() for p in os.environ.get("PATH", "").split(os.pathsep) if p]
    if bin_dir not in path_entries:
        print(f"⚠️  '{bin_dir}' is not currently in your PATH.")
        print('   Add this to your shell profile (~/.zshrc or ~/.bashrc):')
        print(f'   export PATH="{bin_dir}:$PATH"')
    else:
        print(f"🚀 Ready! You can now run '{cli_name} attach' from any repository.")
