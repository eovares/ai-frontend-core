"""
Manifest, JSON schema validators, and selective injection profiles for ai_core.
"""

import argparse
import json
import re
from typing import Any, Dict, List, Optional, Tuple

from .config import AGENTS_DIR, CORE_MANIFEST_FILE, MCP_FILE, PROFILES_FILE
from .mcp import load_mcp_config

VALID_REGISTRY_TYPES = {
    "skill",
    "agent",
    "instruction",
    "plugin",
    "prompt",
    "script",
    "hook",
    "schema",
    "mcp",
}
VALID_REGISTRY_ORIGINS = {"user", "remote"}
VALID_REGISTRY_LAYERS = {"base", "domain"}
REGISTRY_NAME_RE = re.compile(r"^[a-zA-Z0-9_-]+$")
CORE_NAME_RE = re.compile(r"^[a-z0-9-]+$")
SEMVER_RE = re.compile(r"^\d+\.\d+\.\d+([-.][a-zA-Z0-9.]+)?$")
PROFILE_CATEGORIES = ("skills", "agents", "instructions", "prompts", "mcp_servers")


def load_core_manifest() -> Dict[str, Any]:
    """Loads the repository core manifest from .agents/core.json."""
    if not CORE_MANIFEST_FILE.exists():
        return {}
    return json.loads(CORE_MANIFEST_FILE.read_text(encoding="utf-8"))


def _validate_core_manifest(manifest: Dict[str, Any]) -> List[Tuple[str, str]]:
    """Validates .agents/core.json against core.schema.json constraints."""
    errs: List[Tuple[str, str]] = []
    if not isinstance(manifest, dict) or not manifest:
        return [("ERROR", ".agents/core.json must be a non-empty JSON object")]

    allowed_keys = {
        "$schema",
        "name",
        "version",
        "engine",
        "requires",
        "priority",
        "description",
        "extra_verify_commands",
    }
    extra_keys = sorted(set(manifest.keys()) - allowed_keys)
    if extra_keys:
        errs.append(("ERROR", f".agents/core.json contains unsupported field(s): {', '.join(extra_keys)}"))

    for req in ("name", "version", "engine", "requires", "priority", "description"):
        if req not in manifest:
            errs.append(("ERROR", f".agents/core.json missing required field '{req}'"))

    name = manifest.get("name")
    if name is not None:
        if not isinstance(name, str) or not CORE_NAME_RE.match(name):
            errs.append(("ERROR", f".agents/core.json invalid 'name' '{name}' (must match ^[a-z0-9-]+$)"))

    version = manifest.get("version")
    if version is not None:
        if not isinstance(version, str) or not SEMVER_RE.match(version):
            errs.append(("ERROR", f".agents/core.json invalid 'version' '{version}' (expected SemVer, e.g. 1.0.0)"))

    engine = manifest.get("engine")
    if engine is not None:
        if not isinstance(engine, str) or not engine.strip():
            errs.append(("ERROR", ".agents/core.json field 'engine' must be a non-empty string"))

    requires = manifest.get("requires")
    if requires is not None:
        if not isinstance(requires, list) or not all(
            isinstance(item, str) and CORE_NAME_RE.match(item) for item in requires
        ):
            errs.append(("ERROR", ".agents/core.json field 'requires' must be an array of valid core names"))
        elif len(set(requires)) != len(requires):
            errs.append(("ERROR", ".agents/core.json field 'requires' must not contain duplicate entries"))

    priority = manifest.get("priority")
    if priority is not None:
        if isinstance(priority, bool) or not isinstance(priority, int) or priority < 0 or priority > 1000:
            errs.append(("ERROR", ".agents/core.json field 'priority' must be an integer between 0 and 1000"))

    description = manifest.get("description")
    if description is not None:
        if not isinstance(description, str) or not description.strip():
            errs.append(("ERROR", ".agents/core.json field 'description' must be a non-empty string"))

    hooks = manifest.get("extra_verify_commands")
    if hooks is not None:
        if not isinstance(hooks, list):
            errs.append(("ERROR", ".agents/core.json field 'extra_verify_commands' must be an array"))
        else:
            for idx, item in enumerate(hooks):
                if not isinstance(item, dict):
                    errs.append(("ERROR", f".agents/core.json extra_verify_commands[{idx}] must be an object"))
                    continue
                hname = item.get("name")
                hcmd = item.get("command")
                hopt = item.get("optional", False)
                if not isinstance(hname, str) or not hname.strip():
                    errs.append(("ERROR", f".agents/core.json extra_verify_commands[{idx}] missing non-empty 'name'"))
                if not isinstance(hcmd, list) or not hcmd or not all(isinstance(c, str) and c for c in hcmd):
                    errs.append(
                        ("ERROR", f".agents/core.json extra_verify_commands[{idx}] 'command' must be a non-empty list of strings")
                    )
                if not isinstance(hopt, bool):
                    errs.append(("ERROR", f".agents/core.json extra_verify_commands[{idx}] 'optional' must be a boolean"))

    return errs


def _validate_registry_schema(registry: Dict[str, Any]) -> List[Tuple[str, str]]:
    """Validates registry.json structure against registry.schema.json constraints."""
    errs: List[Tuple[str, str]] = []
    if not isinstance(registry, dict):
        return [("ERROR", "registry.json root must be a JSON object")]
    if not isinstance(registry.get("version"), str) or not registry.get("version"):
        errs.append(("ERROR", "registry.json missing required string field 'version'"))
    resources = registry.get("resources")
    if not isinstance(resources, dict):
        errs.append(("ERROR", "registry.json missing required object field 'resources'"))
        return errs

    for key, entry in resources.items():
        if not isinstance(entry, dict):
            errs.append(("ERROR", f"Registry entry '{key}' must be an object"))
            continue
        for req in ("name", "type", "origin", "target_path"):
            if not isinstance(entry.get(req), str) or not entry.get(req):
                errs.append(("ERROR", f"Registry entry '{key}' missing required string '{req}'"))
        rname = entry.get("name", "")
        if isinstance(rname, str) and rname and not REGISTRY_NAME_RE.match(rname):
            errs.append(("ERROR", f"Registry entry '{key}' has invalid name '{rname}' (must match ^[a-zA-Z0-9_-]+$)"))
        rtype = entry.get("type")
        if rtype and rtype not in VALID_REGISTRY_TYPES:
            errs.append(("ERROR", f"Registry entry '{key}' has invalid type '{rtype}'"))
        origin = entry.get("origin")
        if origin and origin not in VALID_REGISTRY_ORIGINS:
            errs.append(("ERROR", f"Registry entry '{key}' has invalid origin '{origin}'"))
        if "layer" in entry:
            layer = entry.get("layer")
            if layer not in VALID_REGISTRY_LAYERS:
                errs.append(
                    ("ERROR", f"Registry entry '{key}' has invalid layer '{layer}' (must be 'base' or 'domain')")
                )
    return errs


def _validate_mcp_schema(mcp_cfg: Dict[str, Any]) -> List[Tuple[str, str]]:
    """Validates .agents/mcp.json structure against mcp.schema.json constraints."""
    errs: List[Tuple[str, str]] = []
    if not isinstance(mcp_cfg, dict):
        return [("ERROR", ".agents/mcp.json root must be a JSON object")]
    servers = mcp_cfg.get("mcpServers")
    if not isinstance(servers, dict):
        errs.append(("ERROR", ".agents/mcp.json missing required object 'mcpServers'"))
        return errs

    for sname, cfg in servers.items():
        if not isinstance(cfg, dict):
            errs.append(("ERROR", f"MCP server '{sname}' must be an object"))
            continue
        if not cfg.get("command") and not cfg.get("url"):
            errs.append(("ERROR", f"MCP server '{sname}' must define either 'command' or 'url'"))
        if "args" in cfg:
            args_val = cfg["args"]
            if not isinstance(args_val, list) or not all(isinstance(a, str) for a in args_val):
                errs.append(("ERROR", f"MCP server '{sname}' field 'args' must be an array of strings"))
        if "env" in cfg:
            env_val = cfg["env"]
            if not isinstance(env_val, dict) or not all(isinstance(k, str) and isinstance(v, str) for k, v in env_val.items()):
                errs.append(("ERROR", f"MCP server '{sname}' field 'env' must be an object mapping strings to strings"))
    return errs


def load_profiles() -> Dict[str, Any]:
    """Loads selective injection profiles from .agents/profiles.json."""
    if not PROFILES_FILE.exists():
        return {
            "version": "1.0.0",
            "default_profile": "all",
            "profiles": {
                "all": {
                    "description": "All resources",
                    "skills": "*",
                    "agents": "*",
                    "instructions": "*",
                    "prompts": "*",
                    "mcp_servers": "*",
                }
            },
        }
    return json.loads(PROFILES_FILE.read_text(encoding="utf-8"))


def _resolve_profile(
    profile_name: str,
    profiles_cfg: Optional[Dict[str, Any]] = None,
    _visited: Optional[Tuple[str, ...]] = None,
) -> Dict[str, Any]:
    """Resolves a profile with recursive `extends` inheritance and cycle detection."""
    cfg = profiles_cfg if profiles_cfg is not None else load_profiles()
    profiles = cfg.get("profiles", {})
    if profile_name not in profiles:
        avail = ", ".join(sorted(profiles.keys())) if profiles else "(none)"
        raise ValueError(f"Unknown profile '{profile_name}'. Available profiles: {avail}")

    visited = _visited or ()
    if profile_name in visited:
        cycle = " -> ".join(visited + (profile_name,))
        raise ValueError(f"Circular profile inheritance detected: {cycle}")

    node = profiles[profile_name]
    if not isinstance(node, dict):
        raise ValueError(f"Profile '{profile_name}' must be an object")

    parent_name = node.get("extends")
    if parent_name:
        base = _resolve_profile(parent_name, cfg, visited + (profile_name,))
    else:
        base = {cat: [] for cat in PROFILE_CATEGORIES}

    resolved: Dict[str, Any] = {
        "name": profile_name,
        "description": node.get("description", ""),
    }
    for cat in PROFILE_CATEGORIES:
        parent_val = base.get(cat, [])
        own_val = node.get(cat)
        if own_val is None:
            resolved[cat] = "*" if parent_val == "*" else list(parent_val)
        elif own_val == "*" or parent_val == "*":
            resolved[cat] = "*"
        elif isinstance(own_val, list):
            merged: List[str] = list(parent_val)
            for item in own_val:
                if item not in merged:
                    merged.append(item)
            resolved[cat] = merged
        else:
            raise ValueError(f"Profile '{profile_name}' field '{cat}' must be '*' or a list")
    return resolved


def _validate_profiles_schema(profiles_cfg: Dict[str, Any]) -> List[Tuple[str, str]]:
    """Validates .agents/profiles.json structure, inheritance, and referenced resources on disk."""
    errs: List[Tuple[str, str]] = []
    if not isinstance(profiles_cfg, dict):
        return [("ERROR", ".agents/profiles.json root must be a JSON object")]
    if not isinstance(profiles_cfg.get("version"), str) or not profiles_cfg.get("version"):
        errs.append(("ERROR", ".agents/profiles.json missing required string 'version'"))
    profiles = profiles_cfg.get("profiles")
    if not isinstance(profiles, dict) or not profiles:
        errs.append(("ERROR", ".agents/profiles.json missing non-empty object 'profiles'"))
        return errs

    default_prof = profiles_cfg.get("default_profile")
    if default_prof is not None and default_prof not in profiles:
        errs.append(("ERROR", f".agents/profiles.json default_profile '{default_prof}' not found in profiles"))

    mcp_servers = load_mcp_config().get("mcpServers", {}) if MCP_FILE.exists() else {}

    for pname, pdef in profiles.items():
        if not isinstance(pdef, dict) or not isinstance(pdef.get("description"), str) or not pdef.get("description"):
            errs.append(("ERROR", f"Profile '{pname}' missing required non-empty 'description'"))
            continue
        try:
            resolved = _resolve_profile(pname, profiles_cfg)
        except ValueError as exc:
            errs.append(("ERROR", str(exc)))
            continue

        if resolved["skills"] != "*":
            for sname in resolved["skills"]:
                if not (AGENTS_DIR / "skills" / sname / "SKILL.md").exists():
                    errs.append(("ERROR", f"Profile '{pname}' references missing skill: {sname}"))
        if resolved["agents"] != "*":
            for aname in resolved["agents"]:
                if not (AGENTS_DIR / "agents" / f"{aname}.md").exists():
                    errs.append(("ERROR", f"Profile '{pname}' references missing agent: {aname}"))
        if resolved["instructions"] != "*":
            for iname in resolved["instructions"]:
                if not (AGENTS_DIR / "instructions" / f"{iname}.md").exists():
                    errs.append(("ERROR", f"Profile '{pname}' references missing instruction: {iname}"))
        if resolved["prompts"] != "*":
            for prname in resolved["prompts"]:
                if not (AGENTS_DIR / "prompts" / f"{prname}.md").exists():
                    errs.append(("ERROR", f"Profile '{pname}' references missing prompt: {prname}"))
        if resolved["mcp_servers"] != "*":
            for mname in resolved["mcp_servers"]:
                if mname not in mcp_servers:
                    errs.append(("ERROR", f"Profile '{pname}' references unknown MCP server: {mname}"))
    return errs


def cmd_profiles(args: argparse.Namespace) -> None:
    """Lists available selective injection profiles from .agents/profiles.json."""
    cfg = load_profiles()
    profiles = cfg.get("profiles", {})
    default_prof = cfg.get("default_profile", "all")

    print("\n======================= 🎯 AI Frontend Core Injection Profiles =======================")
    if not profiles:
        print("  (No profiles defined in .agents/profiles.json)")
    else:
        for pname, pdef in profiles.items():
            badge = "⭐ [DEFAULT]" if pname == default_prof else ""
            try:
                res = _resolve_profile(pname, cfg)
                counts = []
                for cat, label in (
                    ("skills", "skills"),
                    ("agents", "agents"),
                    ("instructions", "inst"),
                    ("prompts", "prompts"),
                    ("mcp_servers", "mcp"),
                ):
                    val = res[cat]
                    counts.append(f"{label}: {'all' if val == '*' else len(val)}")
                summary = " | ".join(counts)
            except ValueError as exc:
                summary = f"ERROR: {exc}"
            print(f"  • {pname:<16} {badge}")
            print(f"    {pdef.get('description', '')}")
            print(f"    Scope: {summary}")
    print("======================================================================================\n")
