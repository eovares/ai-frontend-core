"""
Registry CRUD, remote Git import/update, cross-agent neutralization, skill anatomy
normalization, export packaging, and inspection commands for ai_core.
"""

import argparse
import datetime
import json
import os
import re
import shutil
import sys
import tarfile
import zipfile
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from .config import (
    MCP_FILE,
    RESOURCE_TYPES,
    WORKSPACE_ROOT,
    get_default_author,
    load_registry,
    normalize_type,
    run_cmd,
    save_registry,
)
from .mcp import cmd_mcp_sync, load_mcp_config, save_mcp_config

ALLOWED_SKILL_DIRS = {"scripts", "references", "assets"}
ALLOWED_SKILL_ROOT_FILES = {"SKILL.md", "LICENSE", "LICENSE.txt", "LICENSE.md"}
SKILL_SCRIPT_EXTS = {".py", ".sh", ".bash", ".js", ".cjs", ".mjs"}
SKILL_DOC_EXTS = {".md", ".txt", ".yml", ".yaml"}


def parse_github_url(url: str) -> Tuple[str, Optional[str], Optional[str]]:
    gh_tree_match = re.match(
        r"^https?://github\.com/([^/]+)/([^/]+)/(?:tree|blob)/([^/]+)/?(.*)$",
        url,
    )
    if gh_tree_match:
        owner, repo, ref, subpath = gh_tree_match.groups()
        repo_clean = repo[:-4] if repo.endswith(".git") else repo
        git_url = f"https://github.com/{owner}/{repo_clean}.git"
        return git_url, ref, subpath.rstrip("/") if subpath else None
    return url, None, None


def get_target_path(res_type: str, name: str) -> Path:
    if res_type == "mcp":
        return MCP_FILE
    meta = RESOURCE_TYPES[res_type]
    base_dir = meta["dir"]
    base_dir.mkdir(parents=True, exist_ok=True)
    if meta.get("is_dir"):
        return base_dir / name
    else:
        ext = meta.get("extension", "")
        if ext and not name.endswith(ext):
            return base_dir / f"{name}{ext}"
        return base_dir / name


def neutralize_text(content: str) -> Tuple[str, List[str]]:
    """
    Surgically standardizes content for universal cross-agent compatibility across
    Antigravity, Claude Code, Cursor, GitHub Copilot, Windsurf, Codex, and Gemini CLI.
    Preserves upstream functional logic and style 100% intact while neutralizing
    frontmatter model/vendor locks, vendor directory paths, and assistant-coupled phrasing.
    """
    changes: List[str] = []

    # 1. Frontmatter model / vendor / agent lock removal
    fm_match = re.match(r"^(---\r?\n)(.*?)(\r?\n---\r?\n)(.*)$", content, re.DOTALL)
    if fm_match:
        prefix, fm_body, suffix, rest = fm_match.groups()
        new_fm_lines = []
        for line in fm_body.splitlines():
            if re.match(r"^\s*(?:model|vendor|agent|provider)\s*:\s*.*", line, re.IGNORECASE):
                changes.append(f"Neutralize frontmatter lock '{line.strip()}' -> model/vendor-agnostic")
                continue
            new_fm_lines.append(line)
        content = prefix + "\n".join(new_fm_lines) + suffix + rest

    # 2. Path normalization to canonical .agents/ across ecosystems
    path_replacements = [
        (r"~/\.copilot/installed-plugins/[^/\s]*/skills/", ".agents/skills/"),
        (r"~/\.copilot/installed-plugins", ".agents/skills"),
        (r"(?:~/|\B)\.(?:claude|gemini|cursor|copilot|windsurf|codex)/skills/", ".agents/skills/"),
        (r"(?:~/|\B)\.(?:claude|gemini|cursor|copilot|windsurf|codex)/agents/", ".agents/agents/"),
        (r"(?:~/|\B)\.(?:claude|gemini|cursor|copilot|windsurf|codex)/(?:rules|instructions)/", ".agents/instructions/"),
        (r"(?:~/|\B)\.(?:claude|gemini|cursor|copilot|windsurf|codex)/prompts/", ".agents/prompts/"),
        (r"(?:~/|\B)\.(?:claude|gemini|cursor|copilot|windsurf|codex)/hooks/", ".agents/hooks/"),
        (r"\.github/prompts/", ".agents/prompts/"),
        (r"\.github/instructions/", ".agents/instructions/"),
        (r"(?:~/|\B)\.(?:claude|gemini|copilot|windsurf|codex)/", ".agents/"),
    ]
    for pattern, repl in path_replacements:
        if re.search(pattern, content):
            content = re.sub(pattern, repl, content)
            changes.append(f"Normalize vendor path '{pattern}' -> '{repl}'")

    # 3. Assistant / CLI / Tool persona generalization
    persona_replacements = [
        (
            r"\bYou are (?:Claude(?:\s+Code)?|GitHub\s+Copilot|Copilot|Cursor|Windsurf|Antigravity|Codex|Gemini(?:\s+CLI)?|ChatGPT)\b",
            "You are an AI coding assistant",
        ),
        (
            r"\bAs (?:Claude(?:\s+Code)?|GitHub\s+Copilot|Copilot|Cursor|Windsurf|Antigravity|Codex|Gemini),\b",
            "As an AI assistant,",
        ),
        (
            r"\bWhen you ask (?:GitHub\s+Copilot|Copilot|Claude(?:\s+Code)?|Cursor|Windsurf|Antigravity|Codex|Gemini(?:\s+CLI)?) to\b",
            "When asked to",
        ),
        (
            r"\b(?:ask|tell|instruct) (?:GitHub\s+Copilot|Copilot|Claude(?:\s+Code)?|Cursor|Windsurf|Antigravity|Codex|Gemini(?:\s+CLI)?) to\b",
            "ask the AI assistant to",
        ),
        (
            r"\b(?:Claude|Copilot|Cursor|Windsurf|Antigravity|Codex|Gemini)-specific\b",
            "Agent-specific",
        ),
    ]
    for pattern, repl in persona_replacements:
        if re.search(pattern, content, flags=re.IGNORECASE):
            content = re.sub(pattern, repl, content, flags=re.IGNORECASE)
            changes.append(f"Neutralize assistant-coupled phrasing: '{pattern}' -> '{repl}'")

    return content, changes


def _is_executable_skill_script(fpath: Path, skill_dir: Path) -> bool:
    """True if fpath lives in scripts/tools/bin with a script extension or starts with a shebang."""
    if not fpath.is_file() or fpath.name.startswith(".") or "__pycache__" in fpath.parts:
        return False
    if fpath.name.endswith(".d.ts") or ".test." in fpath.name or ".spec." in fpath.name:
        return False
    rel_parts = fpath.relative_to(skill_dir).parts
    if len(rel_parts) > 1 and rel_parts[0] in ("scripts", "tools", "bin") and fpath.suffix in SKILL_SCRIPT_EXTS:
        return True
    if fpath.suffix in (SKILL_SCRIPT_EXTS | {".ts"}):
        try:
            with open(fpath, "rb") as f:
                return f.read(2) == b"#!"
        except Exception:
            return False
    return False


def normalize_skill_anatomy(skill_dir: Path, apply: bool = False, origin: str = "user") -> List[str]:
    """
    Dual-Origin Skill Directory & Permission Normalizer:
    - For 'remote' skills: preserves upstream folder/file layout 100% intact for clean
      upstream Git sync ('agents-manager.py update'), ensuring only chmod +x on executable scripts.
    - For 'user' skills: enforces mandatory Standard Directory Anatomy at the skill root
      (SKILL.md + optional {scripts/, references/, assets/}) and chmod +x on scripts.
    """
    actions: List[str] = []
    if not skill_dir.is_dir() or not (skill_dir / "SKILL.md").exists():
        return actions

    if origin == "user":
        planned_moves: List[Tuple[Path, Path, str, str]] = []
        dirs_to_remove: List[Path] = []
        reserved_targets: set = set()

        for bucket in ALLOWED_SKILL_DIRS:
            bdir = skill_dir / bucket
            if bdir.is_dir():
                for existing in bdir.rglob("*"):
                    if existing.is_file():
                        reserved_targets.add(existing.relative_to(skill_dir).as_posix())

        def alloc_dest(bucket: str, rel_subpath: str, fallback_prefix: str = "") -> Tuple[Path, str]:
            cand_rel = f"{bucket}/{rel_subpath}"
            if cand_rel in reserved_targets and fallback_prefix:
                p = Path(rel_subpath)
                prefixed_name = f"{fallback_prefix}--{p.name}"
                cand_rel = (
                    f"{bucket}/{(p.parent / prefixed_name).as_posix()}"
                    if str(p.parent) != "."
                    else f"{bucket}/{prefixed_name}"
                )
            reserved_targets.add(cand_rel)
            return skill_dir / cand_rel, cand_rel

        vendor_agents_dir = skill_dir / "agents"
        if vendor_agents_dir.is_dir():
            actions.append("Remove non-standard vendor metadata directory 'agents/'")
            dirs_to_remove.append(vendor_agents_dir)

        for item in sorted(skill_dir.iterdir(), key=lambda p: p.name):
            if item.name.startswith(".") or not item.is_dir():
                continue
            if item.name in ALLOWED_SKILL_DIRS or item.name == "agents":
                continue

            for subfile in sorted(item.rglob("*")):
                if not subfile.is_file() or subfile.name.startswith("."):
                    continue
                old_rel = subfile.relative_to(skill_dir).as_posix()
                rel_inside = subfile.relative_to(item).as_posix()
                if item.name in ("tools", "bin"):
                    bucket = "scripts"
                elif item.name in ("templates", "examples", "schemas", "resources"):
                    bucket = "assets"
                elif item.name in ("guides", "docs"):
                    bucket = "references"
                elif subfile.suffix in SKILL_SCRIPT_EXTS:
                    bucket = "scripts"
                elif subfile.suffix in SKILL_DOC_EXTS:
                    bucket = "references"
                else:
                    bucket = "assets"

                dst_path, new_rel = alloc_dest(bucket, rel_inside, fallback_prefix=item.name)
                planned_moves.append((subfile, dst_path, old_rel, new_rel))
                actions.append(f"Move '{old_rel}' -> '{new_rel}'")
            dirs_to_remove.append(item)

        for item in sorted(skill_dir.iterdir(), key=lambda p: p.name):
            if item.name.startswith(".") or not item.is_file():
                continue
            if item.name in ALLOWED_SKILL_ROOT_FILES:
                continue
            old_rel = item.name
            if item.suffix in SKILL_SCRIPT_EXTS:
                bucket = "scripts"
            elif item.suffix in SKILL_DOC_EXTS:
                bucket = "references"
            else:
                bucket = "assets"
            dst_path, new_rel = alloc_dest(bucket, item.name)
            planned_moves.append((item, dst_path, old_rel, new_rel))
            actions.append(f"Move loose root file '{old_rel}' -> '{new_rel}'")

        if apply and (planned_moves or dirs_to_remove):
            for src, dst, _, _ in planned_moves:
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.move(str(src), str(dst))
            for d in dirs_to_remove:
                if d.exists():
                    shutil.rmtree(d, ignore_errors=True)

            skill_md = skill_dir / "SKILL.md"
            if skill_md.exists():
                txt = skill_md.read_text(encoding="utf-8")
                orig_txt = txt
                for _, _, old_r, new_r in planned_moves:
                    if "/" in old_r:
                        txt = txt.replace(old_r, new_r)
                    else:
                        txt = txt.replace(f"]({old_r})", f"]({new_r})")
                        txt = txt.replace(f"](./{old_r})", f"]({new_r})")
                if txt != orig_txt:
                    skill_md.write_text(txt, encoding="utf-8")

    # Ensure chmod +x on executable scripts (both 'user' and 'remote' skills)
    for sfile in sorted(skill_dir.rglob("*"), key=lambda p: p.as_posix()):
        if _is_executable_skill_script(sfile, skill_dir) and not os.access(sfile, os.X_OK):
            rel_s = sfile.relative_to(skill_dir).as_posix()
            actions.append(f"Set executable permission (chmod +x) on '{rel_s}'")
            if apply:
                sfile.chmod(sfile.stat().st_mode | 0o111)

    return actions


def preview_neutralization(target_path: Path) -> Dict[Path, Tuple[str, List[str]]]:
    """
    Scans files and returns a mapping of path to (new_content, list_of_changes).
    Does NOT write any files to disk.
    """
    candidates: Dict[Path, Tuple[str, List[str]]] = {}
    files_to_check: List[Path] = []
    if target_path.is_file():
        files_to_check.append(target_path)
    elif target_path.is_dir():
        for ext in ("*.md", "*.json", "*.yaml", "*.yml", "*.txt"):
            files_to_check.extend(target_path.rglob(ext))

    for fpath in files_to_check:
        try:
            with open(fpath, "r", encoding="utf-8") as f:
                content = f.read()
            new_content, changes = neutralize_text(content)
            if changes:
                candidates[fpath] = (new_content, changes)
        except Exception as e:
            print(f"[WARN] Error scanning {fpath}: {e}", file=sys.stderr)

    return candidates


def prompt_and_apply_neutralization(
    target_path: Path,
    resource_name: str,
    auto_yes: bool = False,
) -> bool:
    """
    Prompts the user for explicit confirmation before applying cross-agent neutralization.
    Returns True if changes were applied, False otherwise.
    """
    candidates = preview_neutralization(target_path)
    if not candidates:
        print(f"[*] Verified: '{resource_name}' is already model-agnostic and vendor-neutral.")
        return False

    print("\n==========================================================================")
    print(f"⚠️  CROSS-AGENT NEUTRALIZATION PROMPT: '{resource_name}'")
    print("==========================================================================")
    print("The following vendor or model-specific locks were detected:")
    for fpath, (_, changes) in candidates.items():
        rel = fpath.relative_to(WORKSPACE_ROOT) if fpath.is_relative_to(WORKSPACE_ROOT) else fpath
        print(f"  📄 File: {rel}")
        for ch in changes:
            print(f"     • {ch}")
    print("--------------------------------------------------------------------------")
    print("Surgical neutralization removes ONLY frontmatter model/vendor locks,")
    print("vendor paths, and single-assistant phrasing so this resource runs identically on")
    print("Antigravity, Claude Code, Cursor, GitHub Copilot, Windsurf, Codex, and Gemini CLI.")
    print("Upstream functional logic, structure, and style are kept 100% intact.")
    print("==========================================================================")

    confirmed = False
    if auto_yes:
        print("[AUTO-ACCEPT] -y/--yes specified. Applying neutralization...\n")
        confirmed = True
    else:
        try:
            prompt_msg = f"Do you accept neutralizing '{resource_name}' for cross-agent compatibility? [y/N]: "
            answer = input(prompt_msg).strip().lower()
            confirmed = answer in ("y", "yes")
        except (KeyboardInterrupt, EOFError):
            print("\n[INFO] Prompt interrupted or non-interactive.")
            confirmed = False

    if not confirmed:
        print(f"\n[INFO] Neutralization DECLINED. '{resource_name}' is preserved in raw upstream format.\n")
        return False

    for fpath, (new_content, _) in candidates.items():
        try:
            with open(fpath, "w", encoding="utf-8") as f:
                f.write(new_content)
        except Exception as e:
            print(f"[ERROR] Failed writing {fpath}: {e}", file=sys.stderr)

    print(f"\n[SUCCESS] Neutralization ACCEPTED and applied to {len(candidates)} file(s) in '{resource_name}'.\n")
    return True


def create_boilerplate(res_type: str, name: str, author: str, description: str = "") -> Path:
    target = get_target_path(res_type, name)
    clean_desc = description or f"Custom {res_type} created by {author}."

    if res_type == "skill":
        target.mkdir(parents=True, exist_ok=True)
        skill_file = target / "SKILL.md"
        content = f"""---
name: {name}
description: {clean_desc}
---

# {name}

## Overview
{clean_desc}

## Author & Origin
- **Author**: {author}
- **Origin**: User-created workspace skill (Model-Agnostic)

## Workflow & Steps
1. Step 1: Define requirements.
2. Step 2: Execute task.
3. Step 3: Verify outputs.
"""
        with open(skill_file, "w", encoding="utf-8") as f:
            f.write(content)
        return skill_file

    elif res_type == "agent":
        content = f"""# Agent: {name}

## Persona & Purpose
{clean_desc}

## Metadata
- **Author**: {author}
- **Origin**: User-created agent persona (Compatible with Claude Code, Antigravity, Copilot, Cursor)

## Responsibilities
- Autonomous task execution within domain scope.
- Enforcing rules from AGENTS.md.

## Guidelines
- Follow project guidelines and standards from AGENTS.md.
"""
        with open(target, "w", encoding="utf-8") as f:
            f.write(content)
        return target

    elif res_type == "instruction":
        content = f"""# Instruction: {name}

> Guidelines created by {author} extending AGENTS.md.

## Overview
{clean_desc}

## Standards & Best Practices
- Define clear requirements and invariants.
"""
        with open(target, "w", encoding="utf-8") as f:
            f.write(content)
        return target

    elif res_type == "plugin":
        target.mkdir(parents=True, exist_ok=True)
        manifest = {
            "name": name,
            "version": "1.0.0",
            "description": clean_desc,
            "author": author,
            "origin": "user",
            "skills": [],
            "agents": [],
            "rules": [],
        }
        with open(target / "plugin.json", "w", encoding="utf-8") as f:
            json.dump(manifest, f, indent=2)
        return target

    elif res_type == "prompt":
        content = f"""# Prompt: {name}

{clean_desc}

## Author: {author}

## Template
```text
[Input Task Description]
```
"""
        with open(target, "w", encoding="utf-8") as f:
            f.write(content)
        return target

    elif res_type in ("script", "hook"):
        content = f"""#!/usr/bin/env bash
# {name} - {clean_desc}
# Author: {author}
set -euo pipefail

echo "Executing {name}..."
"""
        with open(target, "w", encoding="utf-8") as f:
            f.write(content)
        target.chmod(0o755)
        return target

    elif res_type == "schema":
        schema_obj = {
            "$schema": "https://json-schema.org/draft/2020-12/schema",
            "$id": f"./schemas/{name}.schema.json",
            "title": f"{name.replace('-', ' ').title()} Schema",
            "description": clean_desc or f"JSON Schema definition for {name}",
            "type": "object",
            "properties": {},
            "additionalProperties": True,
        }
        with open(target, "w", encoding="utf-8") as f:
            json.dump(schema_obj, f, indent=2)
            f.write("\n")
        return target

    elif res_type == "mcp":
        mcp_cfg = load_mcp_config()
        servers = mcp_cfg.setdefault("mcpServers", {})
        if name not in servers:
            servers[name] = {
                "command": "npx",
                "args": ["-y", f"@modelcontextprotocol/server-{name}"],
                "env": {},
                "disabled": False,
                "description": clean_desc or f"Custom MCP server '{name}'",
            }
            save_mcp_config(mcp_cfg)
            cmd_mcp_sync(mcp_cfg)
        return MCP_FILE

    return target


def install_from_repo(
    res_type: str,
    name: str,
    raw_url: str,
    ref: Optional[str] = None,
    subpath: Optional[str] = None,
    description: str = "",
    raw: bool = False,
    auto_yes: bool = False,
) -> bool:
    git_url, detected_ref, detected_subpath = parse_github_url(raw_url)
    effective_ref = ref or detected_ref or "main"
    effective_subpath = subpath or detected_subpath or ""

    temp_clone_dir = Path("/tmp") / f"agents_install_{name}_{int(datetime.datetime.now().timestamp())}"
    if temp_clone_dir.exists():
        shutil.rmtree(temp_clone_dir, ignore_errors=True)

    print(f"[*] Cloning {git_url} (ref: {effective_ref})...")
    clone_cmd = [
        "git",
        "clone",
        "--depth",
        "1",
        "--branch",
        effective_ref,
        git_url,
        str(temp_clone_dir),
    ]
    code, _, err = run_cmd(clone_cmd)
    if code != 0:
        clone_cmd = ["git", "clone", "--depth", "1", git_url, str(temp_clone_dir)]
        code, _, err = run_cmd(clone_cmd)
        if code != 0:
            print(f"[ERROR] Failed to clone {git_url}:\n{err}", file=sys.stderr)
            return False

    code, commit_hash, _ = run_cmd(["git", "rev-parse", "HEAD"], cwd=temp_clone_dir)
    if code != 0:
        commit_hash = "unknown"

    source_path = temp_clone_dir / effective_subpath if effective_subpath else temp_clone_dir
    if not source_path.exists():
        print(f"[ERROR] Subpath '{effective_subpath}' does not exist in repository.", file=sys.stderr)
        shutil.rmtree(temp_clone_dir, ignore_errors=True)
        return False

    target_path = get_target_path(res_type, name)
    is_dir = RESOURCE_TYPES[res_type].get("is_dir", False)
    desc = description

    try:
        if res_type == "mcp":
            mcp_source = None
            if effective_subpath:
                cand = temp_clone_dir / effective_subpath
                if cand.is_file():
                    mcp_source = cand
                elif cand.is_dir():
                    for sf in [cand / "mcp.json", cand / ".agents" / "mcp.json"]:
                        if sf.exists():
                            mcp_source = sf
                            break
            if not mcp_source:
                for sf in temp_clone_dir.rglob("mcp.json"):
                    if ".git" in sf.parts:
                        continue
                    mcp_source = sf
                    break

            server_payload = None
            if mcp_source and mcp_source.exists():
                try:
                    mcp_data = json.loads(mcp_source.read_text(encoding="utf-8"))
                    srvs = mcp_data.get("mcpServers", {})
                    if name in srvs:
                        server_payload = srvs[name]
                    elif len(srvs) == 1:
                        server_payload = list(srvs.values())[0]
                    elif "command" in mcp_data:
                        server_payload = mcp_data
                except Exception as e:
                    print(f"[WARN] Failed parsing {mcp_source}: {e}")

            if not server_payload:
                server_payload = {
                    "command": "npx",
                    "args": ["-y", name],
                    "env": {},
                    "disabled": False,
                    "description": description or f"Imported MCP server '{name}' from {git_url}",
                }

            desc = desc or server_payload.get("description", f"MCP server '{name}'")
            mcp_cfg = load_mcp_config()
            mcp_cfg.setdefault("mcpServers", {})[name] = server_payload
            save_mcp_config(mcp_cfg)
            cmd_mcp_sync(mcp_cfg)
            target_path = MCP_FILE
        elif is_dir:
            if target_path.exists():
                shutil.rmtree(target_path)
            if source_path.is_dir():
                shutil.copytree(source_path, target_path, ignore=shutil.ignore_patterns(".git"))
            else:
                target_path.mkdir(parents=True, exist_ok=True)
                entry_file = RESOURCE_TYPES[res_type].get("entry_file", source_path.name)
                shutil.copy2(source_path, target_path / entry_file)
        else:
            if target_path.exists():
                if target_path.is_dir():
                    shutil.rmtree(target_path)
                else:
                    target_path.unlink()
            if source_path.is_file():
                shutil.copy2(source_path, target_path)
            else:
                candidates = []
                if res_type in ("agent", "instruction", "prompt"):
                    candidates = [source_path / f"{name}.md", source_path / f"{res_type}.md", source_path / f"{name}.txt"]
                elif res_type == "schema":
                    candidates = [source_path / f"{name}.schema.json", source_path / f"{name}.json", source_path / "schema.json"]
                elif res_type in ("script", "hook"):
                    candidates = [source_path / f"{name}.py", source_path / f"{name}.sh", source_path / f"{name}.bash", source_path / name]

                default_file = None
                for cand in candidates:
                    if cand.exists() and cand.is_file():
                        default_file = cand
                        break

                if not default_file:
                    files = [f for f in source_path.iterdir() if f.is_file() and not f.name.startswith(".")]
                    default_file = files[0] if files else None

                if default_file:
                    shutil.copy2(default_file, target_path)
                else:
                    shutil.copytree(source_path, target_path, ignore=shutil.ignore_patterns(".git"))

            if res_type in ("script", "hook") and target_path.exists() and target_path.is_file():
                target_path.chmod(target_path.stat().st_mode | 0o111)
    except Exception as e:
        print(f"[ERROR] Failed copying resource to {target_path}: {e}", file=sys.stderr)
        shutil.rmtree(temp_clone_dir, ignore_errors=True)
        return False

    shutil.rmtree(temp_clone_dir, ignore_errors=True)

    if not raw and res_type == "skill" and target_path.exists():
        perm_actions = normalize_skill_anatomy(target_path, apply=True, origin="remote")
        if perm_actions:
            print(f"[*] Ensured executable permissions on '{name}' scripts ({len(perm_actions)} script(s)).")

    if not raw and res_type not in ("mcp", "schema") and target_path.exists():
        prompt_and_apply_neutralization(target_path, name, auto_yes=auto_yes)

    registry = load_registry()
    now_iso = datetime.datetime.now(datetime.timezone.utc).isoformat()
    existing_entry = registry.get("resources", {}).get(name, {})

    entry = {
        "name": name,
        "type": res_type,
        "layer": existing_entry.get("layer", "domain"),
        "origin": "remote",
        "source_url": git_url,
        "source_subpath": effective_subpath or None,
        "ref": effective_ref,
        "commit": commit_hash,
        "target_path": str(target_path.relative_to(WORKSPACE_ROOT)),
        "created_at": existing_entry.get("created_at", now_iso),
        "updated_at": now_iso,
        "description": desc or description or existing_entry.get("description", ""),
    }
    registry.setdefault("resources", {})[name] = entry
    save_registry(registry)

    print(f"[SUCCESS] Installed {res_type} '{name}' from {git_url} (commit {commit_hash[:7]})")
    print(f"          Target: {target_path.relative_to(WORKSPACE_ROOT)}")
    return True


def cmd_add(args: argparse.Namespace) -> None:
    res_type = normalize_type(args.type)
    if res_type not in RESOURCE_TYPES:
        print(f"[ERROR] Invalid type '{args.type}'. Valid types: {', '.join(RESOURCE_TYPES.keys())}", file=sys.stderr)
        sys.exit(1)

    if args.url:
        success = install_from_repo(
            res_type=res_type,
            name=args.name,
            raw_url=args.url,
            ref=args.ref,
            subpath=args.subpath,
            description=args.description or "",
            raw=args.raw,
            auto_yes=args.yes,
        )
        if not success:
            sys.exit(1)
    else:
        author = args.author or get_default_author()
        create_boilerplate(
            res_type=res_type,
            name=args.name,
            author=author,
            description=args.description or "",
        )
        registry = load_registry()
        now_iso = datetime.datetime.now(datetime.timezone.utc).isoformat()
        rel_target = str(get_target_path(res_type, args.name).relative_to(WORKSPACE_ROOT))

        entry = {
            "name": args.name,
            "type": res_type,
            "layer": "domain",
            "origin": "user",
            "author": author,
            "target_path": rel_target,
            "created_at": now_iso,
            "updated_at": now_iso,
            "description": args.description or f"Custom {res_type} created by {author}",
        }
        registry.setdefault("resources", {})[args.name] = entry
        save_registry(registry)
        print(f"[OK] Created and registered user {res_type} '{args.name}' at {rel_target}")


def _check_upstream_updates(
    resources: Dict[str, Any], target_names: Optional[List[str]] = None
) -> List[Dict[str, Any]]:
    """Checks remote Git upstream HEAD commits via deduplicated `git ls-remote` queries (no writes)."""
    names = target_names if target_names is not None else list(resources.keys())
    cache: Dict[Tuple[str, str], Tuple[int, str, str]] = {}
    results: List[Dict[str, Any]] = []

    for name in names:
        item = resources.get(name)
        if not item or item.get("origin") != "remote":
            continue
        remote_url = item.get("source_url") or item.get("repo_url")
        if not remote_url:
            continue
        ref = item.get("ref") or "main"
        local_commit = item.get("commit") or "unknown"

        cache_key = (remote_url, ref)
        if cache_key not in cache:
            code, out, err = run_cmd(["git", "ls-remote", remote_url, ref])
            if code == 0 and not out.strip():
                code, out, err = run_cmd(["git", "ls-remote", remote_url, "HEAD"])
            cache[cache_key] = (code, out, err)
        else:
            code, out, err = cache[cache_key]

        if code != 0 or not out.strip():
            results.append({
                "name": name,
                "source_url": remote_url,
                "ref": ref,
                "local_commit": local_commit,
                "remote_commit": None,
                "status": "error",
                "error": (err or "empty git ls-remote output").splitlines()[0],
            })
            continue

        remote_commit = out.strip().splitlines()[0].split()[0]
        status = "up_to_date" if remote_commit == local_commit else "outdated"
        results.append({
            "name": name,
            "source_url": remote_url,
            "ref": ref,
            "local_commit": local_commit,
            "remote_commit": remote_commit,
            "status": status,
        })
    return results


def cmd_update(args: argparse.Namespace) -> None:
    registry = load_registry()
    resources = registry.get("resources", {})

    targets = [args.name] if args.name else list(resources.keys())
    if not targets:
        print("[INFO] No external resources registered in registry.json to update.")
        return

    if getattr(args, "check", False):
        print("\n======================= 🔍 Upstream Resource Update Check (Dry-Run) =======================")
        results = _check_upstream_updates(resources, targets)
        outdated = [r for r in results if r["status"] == "outdated"]
        up_to_date = [r for r in results if r["status"] == "up_to_date"]
        errors = [r for r in results if r["status"] == "error"]

        if outdated:
            print(f"\n🆕 UPDATES AVAILABLE ({len(outdated)}):")
            for r in outdated:
                print(f"  • {r['name']} ({r['local_commit'][:7]} -> {r['remote_commit'][:7]} @ {r['ref']})")
                print(f"    {r['source_url']}")
        if errors:
            print(f"\n⚠️  UNREACHABLE ({len(errors)}):")
            for r in errors:
                print(f"  • {r['name']}: {r.get('error', 'unknown error')}")
        print(f"\nSummary: {len(up_to_date)} up to date, {len(outdated)} update(s) available, {len(errors)} error(s).")
        if outdated:
            print("👉 Run `python3 .agents/scripts/agents-manager.py update <name>` (or `update` for all) to apply.")
        print("==========================================================================================\n")
        return

    updated_count = 0
    for name in targets:
        item = resources.get(name)
        if not item:
            print(f"[WARN] Resource '{name}' is not in registry.json. Skipping.")
            continue

        if item.get("origin") == "user":
            if args.name:
                print(f"[INFO] '{name}' was created locally by '{item.get('author', 'user')}' (origin: user). It cannot be updated from remote.")
            continue

        remote_url = item.get("source_url") or item.get("repo_url")
        if not remote_url:
            continue

        print(f"[*] Updating remote resource '{name}' from {remote_url}...")
        success = install_from_repo(
            res_type=item["type"],
            name=name,
            raw_url=remote_url,
            ref=item.get("ref"),
            subpath=item.get("source_subpath") or item.get("subpath"),
            description=item.get("description", ""),
            raw=args.raw,
            auto_yes=args.yes,
        )
        if success:
            updated_count += 1

    print(f"[DONE] Updated {updated_count} remote resource(s).")


def extract_description(path: Path) -> str:
    target_file = path / "SKILL.md" if path.is_dir() and (path / "SKILL.md").exists() else path
    if not target_file.is_file():
        return ""
    try:
        with open(target_file, "r", encoding="utf-8") as f:
            lines = [f.readline() for _ in range(30)]
            content = "".join(lines)
            desc_match = re.search(r"description:\s*(?:>|\|)?\s*\n?\s*([^\n\r]+)", content)
            if desc_match:
                return desc_match.group(1).strip()
    except Exception:
        pass
    return ""


def cmd_sync(args: argparse.Namespace) -> None:
    registry = load_registry()
    resources = registry.setdefault("resources", {})
    author = args.author or get_default_author()
    now_iso = datetime.datetime.now(datetime.timezone.utc).isoformat()
    added_count = 0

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

            if name in resources:
                existing_type = resources[name].get("type")
                if existing_type != res_type:
                    name = f"{name}-{res_type}"
                if name in resources:
                    continue

            desc = extract_description(item) or f"Custom {res_type} in workspace"
            rel_path = str(item.relative_to(WORKSPACE_ROOT))

            resources[name] = {
                "name": name,
                "type": res_type,
                "layer": "domain",
                "origin": "user",
                "author": author,
                "target_path": rel_path,
                "created_at": now_iso,
                "updated_at": now_iso,
                "description": desc,
            }
            added_count += 1
            print(f"[SYNC] Registered existing {res_type} '{name}' as user resource (author: {author})")

    if MCP_FILE.exists():
        try:
            mcp_cfg = load_mcp_config()
            for sname, sdata in mcp_cfg.get("mcpServers", {}).items():
                if sname not in resources:
                    resources[sname] = {
                        "name": sname,
                        "type": "mcp",
                        "layer": "domain",
                        "origin": "user",
                        "author": author,
                        "target_path": str(MCP_FILE.relative_to(WORKSPACE_ROOT)),
                        "created_at": now_iso,
                        "updated_at": now_iso,
                        "description": sdata.get("description", f"MCP server '{sname}'"),
                    }
                    added_count += 1
                    print(f"[SYNC] Registered existing mcp server '{sname}' as user resource (author: {author})")
        except Exception:
            pass

    save_registry(registry)
    print(f"\n[OK] Sync complete. Added {added_count} untracked resource(s) to registry.json.")


def cmd_neutralize(args: argparse.Namespace) -> None:
    """Manually audits and prompts to neutralize vendor/model locks on any existing resource."""
    registry = load_registry()
    tracked = registry.get("resources", {})
    name = args.name

    target_path = None
    if name in tracked:
        target_path = WORKSPACE_ROOT / tracked[name]["target_path"]
    else:
        for res_type in RESOURCE_TYPES:
            candidate = get_target_path(res_type, name)
            if candidate.exists():
                target_path = candidate
                break

    if not target_path or not target_path.exists():
        print(f"[ERROR] Could not find resource '{name}'.", file=sys.stderr)
        sys.exit(1)

    prompt_and_apply_neutralization(target_path, name, auto_yes=args.yes)


def cmd_list(args: argparse.Namespace) -> None:
    registry = load_registry()
    tracked = registry.get("resources", {})

    remote_items = {k: v for k, v in tracked.items() if v.get("origin") == "remote"}
    user_items = {k: v for k, v in tracked.items() if v.get("origin") == "user"}

    unregistered = []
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
                unregistered.append((res_type, name))

    if MCP_FILE.exists():
        try:
            mcp_cfg = load_mcp_config()
            for sname in mcp_cfg.get("mcpServers", {}):
                if sname not in tracked:
                    unregistered.append(("mcp", sname))
        except Exception:
            pass

    print("\n======================= .agents/ Resource Registry =======================")

    print(f"\n🌐 REMOTE / UPSTREAM RESOURCES (GitHub / Git) [{len(remote_items)}]:")
    if not remote_items:
        print("  (None installed from external repositories)")
    else:
        for name, data in remote_items.items():
            layer_str = f" [layer: {data['layer']}]" if data.get("layer") else ""
            src_url = data.get("source_url") or data.get("repo_url", "unknown")
            subp = data.get("source_subpath") or data.get("subpath")
            print(f"  • [{data['type'].upper()}] {name}{layer_str}")
            print(f"    Source   : {src_url}")
            if subp:
                print(f"    Subpath  : {subp}")
            print(f"    Commit   : {data.get('commit', 'unknown')[:7]} ({data.get('ref', 'main')})")
            print(f"    Target   : {data['target_path']}")
            print(f"    Updated  : {data.get('updated_at', 'unknown')}")
            if data.get("description"):
                print(f"    Desc     : {data['description']}")

    print(f"\n👤 USER-CREATED RESOURCES (Local Customizations) [{len(user_items)}]:")
    if not user_items:
        print("  (None registered)")
    else:
        for name, data in user_items.items():
            layer_str = f" [layer: {data['layer']}]" if data.get("layer") else ""
            print(f"  • [{data['type'].upper()}] {name}{layer_str}")
            print(f"    Author   : {data.get('author', 'user')}")
            print(f"    Target   : {data['target_path']}")
            print(f"    Created  : {data.get('created_at', 'unknown')}")
            if data.get("description"):
                print(f"    Desc     : {data['description']}")

    if unregistered:
        print(f"\n⚠️  UNREGISTERED WORKSPACE FILES [{len(unregistered)}]:")
        for res_type, name in unregistered:
            print(f"  • [{res_type.upper()}] {name}")
        print("  👉 Tip: Run 'python3 .agents/scripts/agents-manager.py sync' to register them.")

    print("\n=========================================================================\n")


def cmd_remove(args: argparse.Namespace) -> None:
    registry = load_registry()
    tracked = registry.get("resources", {})
    name = args.name

    target_path = None
    if name in tracked:
        res_info = tracked[name]
        res_type = res_info.get("type")
        origin = res_info.get("origin", "unknown")
        rel_target = res_info.get("target_path")
        target_path = WORKSPACE_ROOT / rel_target if rel_target else None
        del tracked[name]
        save_registry(registry)
        print(f"[*] Deregistered '{name}' ({origin}) from registry.json.")

        if res_type == "mcp":
            mcp_cfg = load_mcp_config()
            if name in mcp_cfg.get("mcpServers", {}):
                del mcp_cfg["mcpServers"][name]
                save_mcp_config(mcp_cfg)
                cmd_mcp_sync(mcp_cfg)
                print(f"[OK] Removed MCP server '{name}' from .agents/mcp.json and synced adapters.")
            return

    if not target_path:
        for res_type in RESOURCE_TYPES:
            if res_type == "mcp":
                continue
            candidate = get_target_path(res_type, name)
            if candidate.exists():
                target_path = candidate
                break

    if target_path and target_path.exists() and target_path != MCP_FILE:
        if target_path.is_dir():
            shutil.rmtree(target_path)
        else:
            target_path.unlink()
        print(f"[OK] Removed files at {target_path.relative_to(WORKSPACE_ROOT)}.")
    else:
        print(f"[WARN] No matching file or folder found for '{name}'.")


def cmd_export(args: argparse.Namespace) -> None:
    """Exports a single resource or the entire .agents/ directory into a bundle."""
    registry = load_registry()
    tracked = registry.get("resources", {})
    name = getattr(args, "name", None)
    output_path = getattr(args, "output", None)
    fmt = getattr(args, "format", "tar.gz")

    if name and name != "all":
        if name not in tracked:
            print(f"[ERROR] Resource '{name}' is not registered.")
            sys.exit(1)
        target_items = {name: tracked[name]}
        default_filename = f"agent-resource-{name}.{fmt}"
    else:
        target_items = tracked
        default_filename = f"agents-bundle-{datetime.datetime.now().strftime('%Y%m%d-%H%M%S')}.{fmt}"

    out_file = Path(output_path) if output_path else WORKSPACE_ROOT / default_filename

    manifest = {
        "export_version": "1.0.0",
        "exported_at": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "resources_count": len(target_items),
        "resources": target_items,
    }

    temp_manifest = WORKSPACE_ROOT / ".export_manifest.json"
    temp_manifest.write_text(json.dumps(manifest, indent=2), encoding="utf-8")

    try:
        if fmt in ("tar.gz", "tgz"):
            with tarfile.open(out_file, "w:gz") as tar:
                tar.add(temp_manifest, arcname="manifest.json")
                for _, rdata in target_items.items():
                    rpath = WORKSPACE_ROOT / rdata["target_path"]
                    if rpath.exists():
                        tar.add(rpath, arcname=rdata["target_path"])
        else:
            with zipfile.ZipFile(out_file, "w", zipfile.ZIP_DEFLATED) as zipf:
                zipf.write(temp_manifest, arcname="manifest.json")
                for _, rdata in target_items.items():
                    rpath = WORKSPACE_ROOT / rdata["target_path"]
                    if rpath.exists():
                        if rpath.is_dir():
                            for subp in rpath.rglob("*"):
                                if subp.is_file():
                                    zipf.write(subp, arcname=str(subp.relative_to(WORKSPACE_ROOT)))
                        else:
                            zipf.write(rpath, arcname=rdata["target_path"])

        rel_out = out_file.relative_to(WORKSPACE_ROOT) if out_file.is_relative_to(WORKSPACE_ROOT) else out_file
        print(f"\n[SUCCESS] Exported {len(target_items)} resource(s) to: {rel_out}")
    finally:
        if temp_manifest.exists():
            temp_manifest.unlink()


def cmd_info(args: argparse.Namespace) -> None:
    """Displays detailed metadata card of a specific resource."""
    registry = load_registry()
    tracked = registry.get("resources", {})
    name = args.name

    if name not in tracked:
        print(f"[ERROR] Resource '{name}' is not registered in registry.json.")
        sys.exit(1)

    data = tracked[name]
    target_path = WORKSPACE_ROOT / data.get("target_path", "")

    print(f"\n======================= Resource Card: {name} =======================")
    print(f"• Name        : {name}")
    print(f"• Type        : {data.get('type')}")
    print(f"• Layer       : {data.get('layer', 'unspecified')}")
    print(f"• Origin      : {data.get('origin')}")
    print(f"• Target Path : {data.get('target_path')} (Exists: {target_path.exists()})")
    if data.get("origin") == "remote":
        print(f"• Source URL  : {data.get('source_url') or data.get('repo_url')}")
        subp = data.get("source_subpath") or data.get("subpath")
        if subp:
            print(f"• Subpath     : {subp}")
        print(f"• Ref / Commit: {data.get('ref')} / {data.get('commit')}")
        print(f"• Installed At: {data.get('created_at', data.get('installed_at'))}")
    else:
        print(f"• Author      : {data.get('author', 'user')}")
        print(f"• Created At  : {data.get('created_at')}")
    print(f"• Updated At  : {data.get('updated_at')}")
    print(f"• Description : {data.get('description', '-')}")

    if target_path.exists():
        if target_path.is_dir():
            files = [str(f.relative_to(target_path)) for f in target_path.rglob("*") if f.is_file()]
            print(f"• Files ({len(files)}):")
            for f in files[:10]:
                print(f"    - {f}")
            if len(files) > 10:
                print(f"    ... and {len(files) - 10} more files.")
        else:
            print(f"• Size: {target_path.stat().st_size} bytes")
    print("====================================================================\n")
