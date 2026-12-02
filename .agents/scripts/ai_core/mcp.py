"""
Model Context Protocol (MCP) configuration SSOT, format translators, and CLI handler.
"""

import argparse
import datetime
import json
import sys
from typing import Any, Dict, List, Tuple

from .config import (
    MCP_FILE,
    OPENCODE_MCP_FILE,
    QWEN_SETTINGS_FILE,
    WORKSPACE_ROOT,
    get_default_author,
    load_registry,
    save_registry,
)

POPULAR_MCP_TEMPLATES: Dict[str, Dict[str, Any]] = {
    "filesystem": {
        "command": "npx",
        "args": ["-y", "@modelcontextprotocol/server-filesystem", "."],
        "env": {},
        "description": "Secure local workspace file read and edit tools",
    },
    "fetch": {
        "command": "uvx",
        "args": ["mcp-server-fetch"],
        "env": {},
        "description": "Fetch web pages and convert HTML to markdown for LLMs",
    },
    "sqlite": {
        "command": "uvx",
        "args": ["mcp-server-sqlite", "--db-path", "./data.db"],
        "env": {},
        "description": "Query and inspect SQLite databases",
    },
    "github": {
        "command": "npx",
        "args": ["-y", "@modelcontextprotocol/server-github"],
        "env": {"GITHUB_PERSONAL_ACCESS_TOKEN": "<your-token>"},
        "description": "GitHub issues, PRs, commits, and repository management",
    },
    "memory": {
        "command": "npx",
        "args": ["-y", "@modelcontextprotocol/server-memory"],
        "env": {},
        "description": "Knowledge graph-based associative long-term memory",
    },
    "brave-search": {
        "command": "npx",
        "args": ["-y", "@modelcontextprotocol/server-brave-search"],
        "env": {"BRAVE_API_KEY": "<your-brave-key>"},
        "description": "Web and local search using the Brave Search API",
    },
}


def load_mcp_config() -> Dict[str, Any]:
    if not MCP_FILE.exists():
        return {
            "$schema": "https://json-schema.org/draft/2020-12/schema",
            "version": "1.0.0",
            "mcpServers": {},
        }
    try:
        with open(MCP_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return {"version": "1.0.0", "mcpServers": {}}


def save_mcp_config(data: Dict[str, Any]) -> None:
    MCP_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(MCP_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)
        f.write("\n")


def _build_opencode_mcp_payload(servers: Dict[str, Any]) -> Dict[str, Any]:
    """Translates canonical .agents/mcp.json servers into OpenCode's opencode.json format."""
    opencode_mcp: Dict[str, Any] = {}
    for name, cfg in servers.items():
        srv_type = cfg.get("type")
        if cfg.get("url") or srv_type in ("http", "sse", "remote"):
            entry: Dict[str, Any] = {
                "type": "remote",
                "url": cfg.get("url", ""),
                "enabled": True,
            }
            if cfg.get("headers"):
                entry["headers"] = cfg["headers"]
            opencode_mcp[name] = entry
        else:
            cmd = cfg.get("command", "")
            args = list(cfg.get("args", []))
            entry = {
                "type": "local",
                "command": ([cmd] + args) if cmd else args,
                "enabled": True,
            }
            if cfg.get("env"):
                entry["environment"] = cfg["env"]
            opencode_mcp[name] = entry
    return {
        "$schema": "https://opencode.ai/config.json",
        "mcp": opencode_mcp,
    }


def _build_qwen_mcp_servers(servers: Dict[str, Any]) -> Dict[str, Any]:
    """Translates canonical .agents/mcp.json servers into Qwen Code's .qwen/settings.json format."""
    qwen_servers: Dict[str, Any] = {}
    for name, cfg in servers.items():
        if cfg.get("type") == "http" and cfg.get("url"):
            entry: Dict[str, Any] = {"httpUrl": cfg["url"]}
            if cfg.get("headers"):
                entry["headers"] = cfg["headers"]
            if cfg.get("description"):
                entry["description"] = cfg["description"]
            qwen_servers[name] = entry
        else:
            qwen_servers[name] = dict(cfg)
    return qwen_servers


def _format_hermes_mcp_yaml(servers: Dict[str, Any]) -> str:
    """Formats canonical .agents/mcp.json servers as a YAML mcp_servers block for Hermes Agent."""
    lines = ["mcp_servers:"]
    for name, cfg in servers.items():
        lines.append(f"  {name}:")
        if cfg.get("url"):
            lines.append(f"    url: {json.dumps(cfg['url'])}")
        if cfg.get("command"):
            lines.append(f"    command: {json.dumps(cfg['command'])}")
        if cfg.get("args"):
            lines.append("    args:")
            for arg in cfg["args"]:
                lines.append(f"      - {json.dumps(arg)}")
        if cfg.get("env"):
            lines.append("    env:")
            for ek, ev in cfg["env"].items():
                lines.append(f"      {ek}: {json.dumps(ev)}")
    return "\n".join(lines) + "\n"


def cmd_mcp_sync(config: Dict[str, Any]) -> None:
    """Syncs .agents/mcp.json to .vscode/mcp.json, .mcp.json, opencode.json, and .qwen/settings.json."""
    servers = config.get("mcpServers", {})
    payload = {"mcpServers": servers}

    # 1. VS Code / Copilot: .vscode/mcp.json
    vscode_dir = WORKSPACE_ROOT / ".vscode"
    if vscode_dir.exists():
        vscode_mcp = vscode_dir / "mcp.json"
        with open(vscode_mcp, "w", encoding="utf-8") as f:
            json.dump(payload, f, indent=2)
            f.write("\n")
        print("[*] Synced MCP configuration to .vscode/mcp.json")

    # 2. Root .mcp.json (Cursor & Claude Code compatible)
    root_mcp = WORKSPACE_ROOT / ".mcp.json"
    with open(root_mcp, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2)
        f.write("\n")
    print("[*] Synced MCP configuration to .mcp.json (Cursor & Claude Code compatible)")

    # 3. OpenCode: opencode.json (preserving any non-mcp keys if present)
    opencode_payload = _build_opencode_mcp_payload(servers)
    if OPENCODE_MCP_FILE.exists():
        try:
            existing_oc = json.loads(OPENCODE_MCP_FILE.read_text(encoding="utf-8"))
            if isinstance(existing_oc, dict):
                existing_oc["$schema"] = opencode_payload["$schema"]
                existing_oc["mcp"] = opencode_payload["mcp"]
                opencode_payload = existing_oc
        except Exception:
            pass
    with open(OPENCODE_MCP_FILE, "w", encoding="utf-8") as f:
        json.dump(opencode_payload, f, indent=2)
        f.write("\n")
    print("[*] Synced MCP configuration to opencode.json (OpenCode compatible)")

    # 4. Qwen Code: .qwen/settings.json (preserving any non-mcpServers keys if present)
    QWEN_SETTINGS_FILE.parent.mkdir(parents=True, exist_ok=True)
    qwen_payload: Dict[str, Any] = {"mcpServers": _build_qwen_mcp_servers(servers)}
    if QWEN_SETTINGS_FILE.exists():
        try:
            existing_qw = json.loads(QWEN_SETTINGS_FILE.read_text(encoding="utf-8"))
            if isinstance(existing_qw, dict):
                existing_qw["mcpServers"] = qwen_payload["mcpServers"]
                qwen_payload = existing_qw
        except Exception:
            pass
    with open(QWEN_SETTINGS_FILE, "w", encoding="utf-8") as f:
        json.dump(qwen_payload, f, indent=2)
        f.write("\n")
    print("[*] Synced MCP configuration to .qwen/settings.json (Qwen Code compatible)")


def check_mcp_sync(config: Dict[str, Any]) -> Tuple[bool, List[str]]:
    """Checks whether .vscode/mcp.json, .mcp.json, opencode.json, and .qwen/settings.json match .agents/mcp.json."""
    servers = config.get("mcpServers", {})
    mismatches = []

    vscode_mcp = WORKSPACE_ROOT / ".vscode" / "mcp.json"
    if not vscode_mcp.exists():
        mismatches.append(".vscode/mcp.json is missing")
    else:
        try:
            vdata = json.loads(vscode_mcp.read_text(encoding="utf-8"))
            if vdata.get("mcpServers") != servers:
                mismatches.append(".vscode/mcp.json out of sync with .agents/mcp.json")
        except Exception as e:
            mismatches.append(f".vscode/mcp.json invalid JSON: {e}")

    root_mcp = WORKSPACE_ROOT / ".mcp.json"
    if not root_mcp.exists():
        mismatches.append(".mcp.json is missing")
    else:
        try:
            rdata = json.loads(root_mcp.read_text(encoding="utf-8"))
            if rdata.get("mcpServers") != servers:
                mismatches.append(".mcp.json out of sync with .agents/mcp.json")
        except Exception as e:
            mismatches.append(f".mcp.json invalid JSON: {e}")

    expected_opencode = _build_opencode_mcp_payload(servers)
    if not OPENCODE_MCP_FILE.exists():
        mismatches.append("opencode.json is missing")
    else:
        try:
            odata = json.loads(OPENCODE_MCP_FILE.read_text(encoding="utf-8"))
            if odata.get("mcp") != expected_opencode["mcp"]:
                mismatches.append("opencode.json out of sync with .agents/mcp.json")
        except Exception as e:
            mismatches.append(f"opencode.json invalid JSON: {e}")

    expected_qwen = _build_qwen_mcp_servers(servers)
    if not QWEN_SETTINGS_FILE.exists():
        mismatches.append(".qwen/settings.json is missing")
    else:
        try:
            qdata = json.loads(QWEN_SETTINGS_FILE.read_text(encoding="utf-8"))
            if qdata.get("mcpServers") != expected_qwen:
                mismatches.append(".qwen/settings.json out of sync with .agents/mcp.json")
        except Exception as e:
            mismatches.append(f".qwen/settings.json invalid JSON: {e}")

    return (len(mismatches) == 0, mismatches)


def cmd_mcp(args: argparse.Namespace) -> None:
    action = getattr(args, "mcp_action", "list")
    config = load_mcp_config()
    servers = config.setdefault("mcpServers", {})

    if action == "list":
        print("\n======================= Configured MCP Servers (.agents/mcp.json) =======================")
        if not servers:
            print("  (No MCP servers configured yet)")
            print("  👉 Tip: Run 'python3 .agents/scripts/agents-manager.py mcp templates' to explore presets.")
        else:
            for sname, sdata in servers.items():
                status = "🔴 Disabled" if sdata.get("disabled") else "🟢 Enabled"
                cmd_str = f"{sdata.get('command', '')} {' '.join(sdata.get('args', []))}"
                print(f"• [{sname}] ({status})")
                print(f"    Command: {cmd_str}")
                if sdata.get("description"):
                    print(f"    Desc   : {sdata['description']}")
                if sdata.get("env"):
                    print(f"    Env    : {list(sdata['env'].keys())}")
        print("=========================================================================================\n")

    elif action == "templates":
        print("\n======================= Popular MCP Server Presets =======================")
        for tname, tdata in POPULAR_MCP_TEMPLATES.items():
            cmd_str = f"{tdata['command']} {' '.join(tdata['args'])}"
            print(f"• {tname}:")
            print(f"    Desc   : {tdata['description']}")
            print(f"    Command: {cmd_str}")
            if tdata.get("env"):
                print(f"    Env    : {tdata['env']}")
            print(f"    👉 Install: python3 .agents/scripts/agents-manager.py mcp add-template {tname}")
            print()
        print("==========================================================================\n")

    elif action == "add-template":
        tname = args.template_name
        if tname not in POPULAR_MCP_TEMPLATES:
            print(f"[ERROR] Template '{tname}' not found. Run 'mcp templates' to see available presets.")
            sys.exit(1)
        servers[tname] = POPULAR_MCP_TEMPLATES[tname]
        save_mcp_config(config)
        print(f"[SUCCESS] Added MCP server preset '{tname}' to .agents/mcp.json.")
        cmd_mcp_sync(config)

        reg = load_registry()
        now_iso = datetime.datetime.now(datetime.timezone.utc).isoformat()
        author = get_default_author()
        reg.setdefault("resources", {})[tname] = {
            "name": tname,
            "type": "mcp",
            "layer": "base" if tname == "filesystem" else "domain",
            "origin": "user",
            "author": author,
            "target_path": str(MCP_FILE.relative_to(WORKSPACE_ROOT)),
            "created_at": now_iso,
            "updated_at": now_iso,
            "description": POPULAR_MCP_TEMPLATES[tname].get("description", f"MCP server '{tname}'"),
        }
        save_registry(reg)
        print(f"[*] Registered MCP server '{tname}' in registry.json.")

    elif action == "add":
        sname = args.name
        command = args.cmd
        args_list = args.args or []
        env_dict = {}
        if args.env:
            for item in args.env:
                if "=" in item:
                    k, v = item.split("=", 1)
                    env_dict[k.strip()] = v.strip()

        servers[sname] = {
            "command": command,
            "args": args_list,
            "env": env_dict,
            "disabled": False,
            "description": args.description or "",
        }
        save_mcp_config(config)
        print(f"[SUCCESS] Registered MCP server '{sname}' in .agents/mcp.json.")
        cmd_mcp_sync(config)

        reg = load_registry()
        now_iso = datetime.datetime.now(datetime.timezone.utc).isoformat()
        author = get_default_author()
        reg.setdefault("resources", {})[sname] = {
            "name": sname,
            "type": "mcp",
            "layer": "domain",
            "origin": "user",
            "author": author,
            "target_path": str(MCP_FILE.relative_to(WORKSPACE_ROOT)),
            "created_at": now_iso,
            "updated_at": now_iso,
            "description": args.description or f"Custom MCP server '{sname}'",
        }
        save_registry(reg)
        print(f"[*] Registered MCP server '{sname}' in registry.json.")

    elif action == "remove":
        sname = args.name
        if sname in servers:
            del servers[sname]
            save_mcp_config(config)
            print(f"[SUCCESS] Removed MCP server '{sname}' from .agents/mcp.json.")
            cmd_mcp_sync(config)

            reg = load_registry()
            if sname in reg.get("resources", {}):
                del reg["resources"][sname]
                save_registry(reg)
                print(f"[*] Deregistered MCP server '{sname}' from registry.json.")
        else:
            print(f"[WARN] MCP server '{sname}' not found in configuration.")

    elif action == "sync":
        cmd_mcp_sync(config)

    elif action == "export":
        fmt = getattr(args, "format", "hermes")
        if fmt == "hermes":
            print("# Paste into ~/.hermes/config.yaml (Hermes Agent uses global mcp_servers configuration):")
            print(_format_hermes_mcp_yaml(servers), end="")
        elif fmt == "opencode":
            print(json.dumps(_build_opencode_mcp_payload(servers), indent=2))
        elif fmt == "qwen":
            print(json.dumps({"mcpServers": _build_qwen_mcp_servers(servers)}, indent=2))
