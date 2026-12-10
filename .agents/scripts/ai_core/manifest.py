"""
Manifest, JSON schema validators, and selective injection profiles for ai_core.
"""

import argparse
import json
import re
from pathlib import Path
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
        for legacy, canonical in (("repo_url", "source_url"), ("subpath", "source_subpath")):
            if legacy in entry:
                errs.append(
                    ("ERROR", f"Registry entry '{key}' uses legacy field '{legacy}'; rename to '{canonical}'")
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


def _parse_profile_list(raw: Any) -> List[str]:
    """Parses a comma-separated string or sequence of profile names into a deduplicated list."""
    if raw is None:
        return []
    items = raw.split(",") if isinstance(raw, str) else list(raw)
    result: List[str] = []
    for item in items:
        name = str(item).strip()
        if name and name not in result:
            result.append(name)
    return result


def _resolve_profiles(
    profile_names: Any,
    profiles_cfg: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    """Resolves and merges one or more profiles (comma-separated or list) into a single union."""
    names = _parse_profile_list(profile_names)
    if not names:
        raise ValueError("At least one profile name must be specified.")
    cfg = profiles_cfg if profiles_cfg is not None else load_profiles()

    resolved_list = [_resolve_profile(name, cfg) for name in names]
    if len(resolved_list) == 1:
        single = dict(resolved_list[0])
        single["names"] = names
        return single

    merged: Dict[str, Any] = {
        "name": ",".join(names),
        "names": names,
        "description": " + ".join(r.get("description", r["name"]) for r in resolved_list),
    }
    for cat in PROFILE_CATEGORIES:
        if any(r.get(cat) == "*" for r in resolved_list):
            merged[cat] = "*"
            continue
        combined: List[str] = []
        for r in resolved_list:
            for item in r.get(cat, []):
                if item not in combined:
                    combined.append(item)
        merged[cat] = combined
    return merged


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


def _estimate_path_metrics(path: Path) -> Tuple[int, int, int]:
    """Returns (file_count, total_lines, est_tokens) for a file or directory."""
    if not path.exists():
        return (0, 0, 0)
    files_to_scan: List[Path] = []
    if path.is_dir():
        for p in path.rglob("*"):
            if p.is_file() and not p.name.startswith(".") and "__pycache__" not in p.parts:
                files_to_scan.append(p)
    else:
        files_to_scan.append(path)

    file_count = 0
    total_lines = 0
    total_chars = 0
    for fpath in files_to_scan:
        file_count += 1
        try:
            content = fpath.read_text(encoding="utf-8", errors="ignore")
            total_lines += len(content.splitlines())
            total_chars += len(content)
        except Exception:
            pass
    return (file_count, total_lines, total_chars // 4)


def _estimate_profile_tokens(resolved_profile: Dict[str, Any]) -> Dict[str, Any]:
    """Computes approximate context token footprint per category for a resolved profile."""
    by_category: Dict[str, int] = {}
    items: List[Tuple[str, str, int]] = []
    category_specs = (
        ("skills", "skill", True, ""),
        ("agents", "agent", False, ".md"),
        ("instructions", "instruction", False, ".md"),
        ("prompts", "prompt", False, ".md"),
    )

    for cat, singular, is_dir, ext in category_specs:
        base_dir = AGENTS_DIR / cat
        cat_tokens = 0
        sel = resolved_profile.get(cat, [])
        candidates: List[Tuple[str, Path]] = []

        if not base_dir.exists():
            by_category[cat] = 0
            continue

        if sel == "*":
            for entry in sorted(base_dir.iterdir(), key=lambda p: p.name):
                if entry.name.startswith(".") or entry.name == "__pycache__":
                    continue
                if is_dir and entry.is_dir():
                    candidates.append((entry.name, entry))
                elif not is_dir and entry.is_file() and not entry.name.endswith("-memory.md"):
                    candidates.append((entry.stem, entry))
        elif isinstance(sel, list):
            for name in sel:
                target = base_dir / (name if is_dir else (name if name.endswith(ext) else f"{name}{ext}"))
                if target.exists():
                    candidates.append((name, target))

        for name, target in candidates:
            # Skills load SKILL.md into context; references and scripts are read on demand.
            measured = target / "SKILL.md" if is_dir else target
            _, _, tokens = _estimate_path_metrics(measured)
            cat_tokens += tokens
            items.append((name, singular, tokens))

        by_category[cat] = cat_tokens

    items.sort(key=lambda row: row[2], reverse=True)
    return {
        "total_tokens": sum(by_category.values()),
        "by_category": by_category,
        "resource_count": len(items),
        "top_resources": items[:5],
    }


def _detect_recommended_profile(target: Path) -> Tuple[str, List[str]]:
    """Inspects package.json and repository markers to recommend the best injection profile."""
    deps: set = set()
    scripts_text = ""
    reasons: List[str] = []

    pkg_file = target / "package.json"
    if pkg_file.exists():
        try:
            pkg = json.loads(pkg_file.read_text(encoding="utf-8"))
            for section in ("dependencies", "devDependencies", "peerDependencies", "optionalDependencies"):
                sec_val = pkg.get(section)
                if isinstance(sec_val, dict):
                    deps.update(str(k).lower() for k in sec_val.keys())
            scripts_val = pkg.get("scripts")
            if isinstance(scripts_val, dict):
                scripts_text = " ".join(f"{k} {v}" for k, v in scripts_val.items()).lower()
        except Exception:
            pass

    token_pkgs = {"style-dictionary", "terrazzo", "cobalt-ui", "@tokens-studio/sd-transforms", "@csstools/style-dictionary-utils"}
    lit_pkgs = {"lit", "lit-element", "lit-html", "@lit/reactive-element", "@lit/context", "@lit/task"}
    wc_tool_pkgs = {"@open-wc/testing", "@web/test-runner", "@custom-elements-manifest/analyzer"}
    app_pkgs = {"react", "react-dom", "next", "vue", "nuxt", "@angular/core", "svelte", "@sveltejs/kit", "vite", "webpack", "@playwright/test"}
    storybook_pkgs = {"storybook", "@storybook/web-components", "@storybook/react", "@storybook/html", "histoire"}

    has_tokens_markers = (
        bool(deps & token_pkgs)
        or (target / "tokens").is_dir()
        or any(target.glob("*.tokens.json"))
        or "style-dictionary" in scripts_text
    )
    has_lit = bool(deps & (lit_pkgs | wc_tool_pkgs))
    has_app = bool(deps & app_pkgs)
    has_storybook = bool(deps & storybook_pkgs) or any("storybook" in d for d in deps)
    has_figma = any("figma" in d for d in deps) or (target / "figma.config.json").exists()
    has_sdd = (target / "openspec").is_dir() or (target / "docs" / "adr").is_dir() or (target / "specs").is_dir()

    if has_tokens_markers and not has_lit and not has_app and not has_storybook:
        if deps & token_pkgs:
            reasons.append(f"token tooling ({', '.join(sorted(deps & token_pkgs))})")
        else:
            reasons.append("token files/directory detected without UI framework")
        return ("design-tokens", reasons)

    if has_lit and not ((deps & app_pkgs) - {"vite", "@playwright/test"}) and not has_storybook and not has_figma:
        reasons.append(f"Lit / Web Components packages ({', '.join(sorted(deps & (lit_pkgs | wc_tool_pkgs)))})")
        return ("web-components", reasons)

    if has_app or has_storybook or has_figma or (has_lit and (has_app or has_storybook or has_figma)):
        matched = sorted(deps & (lit_pkgs | app_pkgs | storybook_pkgs))
        if matched:
            reasons.append(f"frontend stack ({', '.join(matched[:5])})")
        if has_figma:
            reasons.append("Figma integration markers")
        return ("full-frontend", reasons or ["full frontend repository markers"])

    if has_sdd:
        reasons.append("spec-driven directories (openspec / docs/adr / specs)")
        return ("sdd", reasons)

    return ("minimal", ["no specialized frontend stack detected; defaulting to lean minimal baseline"])


def cmd_profiles(args: argparse.Namespace) -> None:
    """Lists available selective injection profiles from .agents/profiles.json."""
    cfg = load_profiles()
    profiles = cfg.get("profiles", {})
    default_prof = cfg.get("default_profile", "all")
    show_tokens = getattr(args, "tokens", False)

    print("\n======================= 🎯 AI Frontend Core Injection Profiles =======================")
    if not profiles:
        print("  (No profiles defined in .agents/profiles.json)")
    else:
        for pname, pdef in profiles.items():
            badge = "⭐ [DEFAULT]" if pname == default_prof else ""
            token_line = ""
            top_line = ""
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
                if show_tokens:
                    est = _estimate_profile_tokens(res)
                    bc = est["by_category"]
                    token_line = (
                        f"    Budget: ~{est['total_tokens']:,} tokens "
                        f"(skills: ~{bc.get('skills', 0):,}, agents: ~{bc.get('agents', 0):,}, "
                        f"inst: ~{bc.get('instructions', 0):,}, prompts: ~{bc.get('prompts', 0):,})"
                    )
                    if est["top_resources"]:
                        top_str = ", ".join(f"{n} (~{t:,})" for n, _, t in est["top_resources"][:3])
                        top_line = f"    Top   : {top_str}"
            except ValueError as exc:
                summary = f"ERROR: {exc}"
            print(f"  • {pname:<16} {badge}")
            print(f"    {pdef.get('description', '')}")
            print(f"    Scope : {summary}")
            if token_line:
                print(token_line)
            if top_line:
                print(top_line)
    print("======================================================================================\n")
