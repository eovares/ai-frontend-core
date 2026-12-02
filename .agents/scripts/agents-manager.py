#!/usr/bin/env python3
"""
agents-manager.py - Universal Agent Resource Manager for .agents/

Manages agents, hooks, instructions, plugins, prompts, scripts, and skills.
Tracks both user-created resources and external resources imported from GitHub/Git
repositories in .agents/registry.json for full traceability and updates.

Ensures cross-agent compatibility (Claude Code, Antigravity, GitHub Copilot, Codex)
by generalizing vendor-specific directives and neutralizing hardcoded LLM model locks,
always prompting the user for approval before making adjustments.
"""

import argparse
import datetime
import difflib
import json
import os
import re
import shutil
import stat
import subprocess
import sys
import tarfile
import zipfile
from pathlib import Path
from typing import Dict, Any, Optional, Tuple, List

WORKSPACE_ROOT = Path(__file__).resolve().parent.parent.parent
AGENTS_DIR = WORKSPACE_ROOT / ".agents"
REGISTRY_FILE = AGENTS_DIR / "registry.json"
MCP_FILE = AGENTS_DIR / "mcp.json"
PROFILES_FILE = AGENTS_DIR / "profiles.json"
AIIGNORE_FILE = AGENTS_DIR / "aiignore"
CURSORIGNORE_FILE = WORKSPACE_ROOT / ".cursorignore"
CLAUDEIGNORE_FILE = WORKSPACE_ROOT / ".claudeignore"
QWENIGNORE_FILE = WORKSPACE_ROOT / ".qwenignore"
OPENCODE_MCP_FILE = WORKSPACE_ROOT / "opencode.json"
QWEN_SETTINGS_FILE = WORKSPACE_ROOT / ".qwen" / "settings.json"
SCHEMAS_DIR = AGENTS_DIR / "schemas"

RESOURCE_TYPES = {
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

TYPE_ALIASES = {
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


def run_cmd(cmd: list, cwd: Optional[Path] = None) -> Tuple[int, str, str]:
    proc = subprocess.run(
        cmd,
        cwd=cwd,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    return proc.returncode, proc.stdout.strip(), proc.stderr.strip()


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

    # 2. Path normalization to canonical .agents/ across all 7 ecosystems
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

    # 3. Assistant / CLI / Tool persona generalization (7 target assistants)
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


ALLOWED_SKILL_DIRS = {"scripts", "references", "assets"}
ALLOWED_SKILL_ROOT_FILES = {"SKILL.md", "LICENSE", "LICENSE.txt", "LICENSE.md"}
SKILL_SCRIPT_EXTS = {".py", ".sh", ".bash", ".js", ".cjs", ".mjs"}
SKILL_DOC_EXTS = {".md", ".txt", ".yml", ".yaml"}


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
    candidates = {}
    files_to_check = []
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

    print(f"\n==========================================================================")
    print(f"⚠️  CROSS-AGENT NEUTRALIZATION PROMPT: '{resource_name}'")
    print(f"==========================================================================")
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

    # Apply adjustments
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
            "rules": []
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
    code, out, err = run_cmd(clone_cmd)
    if code != 0:
        clone_cmd = ["git", "clone", "--depth", "1", git_url, str(temp_clone_dir)]
        code, out, err = run_cmd(clone_cmd)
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
                shutil.copytree(source_path, target_path)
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
                    shutil.copytree(source_path, target_path)

            if res_type in ("script", "hook") and target_path.exists() and target_path.is_file():
                target_path.chmod(target_path.stat().st_mode | 0o111)
    except Exception as e:
        print(f"[ERROR] Failed copying resource to {target_path}: {e}", file=sys.stderr)
        shutil.rmtree(temp_clone_dir, ignore_errors=True)
        return False

    shutil.rmtree(temp_clone_dir, ignore_errors=True)

    # Preserve upstream folder layout on imported ('remote') skills; only set chmod +x on scripts + neutralize locks
    if not raw and res_type == "skill" and target_path.exists():
        perm_actions = normalize_skill_anatomy(target_path, apply=True, origin="remote")
        if perm_actions:
            print(f"[*] Ensured executable permissions on '{name}' scripts ({len(perm_actions)} script(s)).")

    if not raw and res_type not in ("mcp", "schema") and target_path.exists():
        prompt_and_apply_neutralization(target_path, name, auto_yes=auto_yes)

    # Register in registry.json as remote
    registry = load_registry()
    now_iso = datetime.datetime.now(datetime.timezone.utc).isoformat()
    existing_entry = registry.get("resources", {}).get(name, {})

    entry = {
        "name": name,
        "type": res_type,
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
        target = create_boilerplate(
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


def cmd_update(args: argparse.Namespace) -> None:
    registry = load_registry()
    resources = registry.get("resources", {})

    targets = [args.name] if args.name else list(resources.keys())
    if not targets:
        print("[INFO] No external resources registered in registry.json to update.")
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

        if not item.get("source_url"):
            continue

        print(f"[*] Updating remote resource '{name}' from {item['source_url']}...")
        success = install_from_repo(
            res_type=item["type"],
            name=name,
            raw_url=item["source_url"],
            ref=item.get("ref"),
            subpath=item.get("source_subpath"),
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
                "origin": "user",
                "author": author,
                "target_path": rel_path,
                "created_at": now_iso,
                "updated_at": now_iso,
                "description": desc,
            }
            added_count += 1
            print(f"[SYNC] Registered existing {res_type} '{name}' as user resource (author: {author})")

    # Sync MCP servers in .agents/mcp.json
    if MCP_FILE.exists():
        try:
            mcp_cfg = load_mcp_config()
            for sname, sdata in mcp_cfg.get("mcpServers", {}).items():
                if sname not in resources:
                    resources[sname] = {
                        "name": sname,
                        "type": "mcp",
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

    # 1. Remote items
    print(f"\n🌐 REMOTE / UPSTREAM RESOURCES (GitHub / Git) [{len(remote_items)}]:")
    if not remote_items:
        print("  (None installed from external repositories)")
    else:
        for name, data in remote_items.items():
            print(f"  • [{data['type'].upper()}] {name}")
            print(f"    Source   : {data['source_url']}")
            if data.get("source_subpath"):
                print(f"    Subpath  : {data['source_subpath']}")
            print(f"    Commit   : {data.get('commit', 'unknown')[:7]} ({data.get('ref', 'main')})")
            print(f"    Target   : {data['target_path']}")
            print(f"    Updated  : {data.get('updated_at', 'unknown')}")
            if data.get("description"):
                print(f"    Desc     : {data['description']}")

    # 2. User-created items
    print(f"\n👤 USER-CREATED RESOURCES (Local Customizations) [{len(user_items)}]:")
    if not user_items:
        print("  (None registered)")
    else:
        for name, data in user_items.items():
            print(f"  • [{data['type'].upper()}] {name}")
            print(f"    Author   : {data.get('author', 'user')}")
            print(f"    Target   : {data['target_path']}")
            print(f"    Created  : {data.get('created_at', 'unknown')}")
            if data.get("description"):
                print(f"    Desc     : {data['description']}")

    # 3. Untracked items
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


VALID_REGISTRY_TYPES = {"skill", "agent", "instruction", "plugin", "prompt", "script", "hook", "schema", "mcp"}
VALID_REGISTRY_ORIGINS = {"user", "remote"}
REGISTRY_NAME_RE = re.compile(r"^[a-zA-Z0-9_-]+$")
PROFILE_CATEGORIES = ("skills", "agents", "instructions", "prompts", "mcp_servers")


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
        return {"version": "1.0.0", "default_profile": "all", "profiles": {"all": {"description": "All resources", "skills": "*", "agents": "*", "instructions": "*", "prompts": "*", "mcp_servers": "*"}}}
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


def cmd_verify(args: argparse.Namespace) -> None:
    """Verifies registry health, skill frontmatters, execution permissions, and structure."""
    registry = load_registry()
    tracked = registry.get("resources", {})
    fix = getattr(args, "fix", False)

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

    # 8. Check MCP synchronization parity (.vscode/mcp.json, .mcp.json, opencode.json, .qwen/settings.json vs .agents/mcp.json)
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

    # 9. Check AI ignore synchronization parity (.cursorignore, .claudeignore, .qwenignore vs .agents/aiignore)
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

    # 10. Check JSON Schemas existence & validate registry / MCP / profiles payloads
    if SCHEMAS_DIR.exists():
        for schema_name in ("registry.schema.json", "mcp.schema.json", "profiles.schema.json"):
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

    # Print summary report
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

    print("\n======================= .agents/ Deep Resource Analysis =======================")
    for res_name, data in targets.items():
        rel_target = data.get("target_path", "")
        full_path = WORKSPACE_ROOT / rel_target
        if not full_path.exists():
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
                if p.is_file() and not p.name.startswith("."):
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

        print(f"\n📦 Resource: {res_name} [{data.get('type', 'unknown').upper()}]")
        print(f"   • Origin            : {data.get('origin', 'unknown')} ({data.get('source_url', 'local')})")
        print(f"   • Size & Complexity : {file_count} file(s), {total_lines:,} lines, {total_chars:,} chars")
        print(f"   • Context Token Tier: {tier} (~{est_tokens:,} tokens)")
        print(f"   • Compatibility Matrix:")
        print(f"       - Claude Code   : {claude_ok}")
        print(f"       - Antigravity   : {antigravity_ok}")
        print(f"       - GitHub Copilot: {copilot_ok}")
        print(f"       - Cursor        : {cursor_ok}")

        if model_locks_found or vendor_locks_found:
            print(f"   • Detected Locks    : {len(model_locks_found) + len(vendor_locks_found)} potential locks (run 'neutralize {res_name}')")

    print("\n===============================================================================\n")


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
                for rname, rdata in target_items.items():
                    rpath = WORKSPACE_ROOT / rdata["target_path"]
                    if rpath.exists():
                        tar.add(rpath, arcname=rdata["target_path"])
        else:
            with zipfile.ZipFile(out_file, "w", zipfile.ZIP_DEFLATED) as zipf:
                zipf.write(temp_manifest, arcname="manifest.json")
                for rname, rdata in target_items.items():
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
    print(f"• Origin      : {data.get('origin')}")
    print(f"• Target Path : {data.get('target_path')} (Exists: {target_path.exists()})")
    if data.get("origin") == "remote":
        print(f"• Source URL  : {data.get('source_url')}")
        if data.get("source_subpath"):
            print(f"• Subpath     : {data.get('source_subpath')}")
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


# =====================================================================
# MCP (Model Context Protocol) Management
# =====================================================================

POPULAR_MCP_TEMPLATES = {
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


def sync_aiignore() -> Tuple[bool, str]:
    """Synchronizes .agents/aiignore SSOT to .cursorignore, .claudeignore, and .qwenignore."""
    if not AIIGNORE_FILE.exists():
        return False, f"Source ignore file missing: {AIIGNORE_FILE.relative_to(WORKSPACE_ROOT)}"
    content = AIIGNORE_FILE.read_text(encoding="utf-8")
    CURSORIGNORE_FILE.write_text(content, encoding="utf-8")
    CLAUDEIGNORE_FILE.write_text(content, encoding="utf-8")
    QWENIGNORE_FILE.write_text(content, encoding="utf-8")
    return True, "Synced .agents/aiignore to .cursorignore, .claudeignore, and .qwenignore"


def check_aiignore_sync() -> Tuple[bool, List[str]]:
    """Checks whether .cursorignore, .claudeignore, and .qwenignore match .agents/aiignore."""
    mismatches = []
    if not AIIGNORE_FILE.exists():
        return False, [".agents/aiignore does not exist"]
    content = AIIGNORE_FILE.read_text(encoding="utf-8")
    for fpath in [CURSORIGNORE_FILE, CLAUDEIGNORE_FILE, QWENIGNORE_FILE]:
        if not fpath.exists():
            mismatches.append(f"{fpath.name} is missing")
        else:
            if fpath.read_text(encoding="utf-8") != content:
                mismatches.append(f"{fpath.name} is out of sync with .agents/aiignore")
    return (len(mismatches) == 0, mismatches)


def cmd_ignore(args: argparse.Namespace) -> None:
    action = getattr(args, "ignore_action", "sync")
    if action == "sync":
        ok, msg = sync_aiignore()
        if ok:
            print(f"[*] {msg}")
        else:
            print(f"❌ {msg}")
    elif action == "check":
        ok, diffs = check_aiignore_sync()
        if ok:
            print("✅ All AI ignore files (.cursorignore, .claudeignore, .qwenignore) are in sync with .agents/aiignore.")
        else:
            for diff in diffs:
                print(f"⚠️  {diff}")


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


# =====================================================================
# Repository Discovery & Recommendation Engine
# =====================================================================

def cmd_discover(args: argparse.Namespace) -> None:
    raw_url = args.url
    git_url, detected_ref, _ = parse_github_url(raw_url)
    ref = args.ref or detected_ref or "main"

    temp_clone_dir = Path("/tmp") / f"agents_discover_{int(datetime.datetime.now().timestamp())}"
    if temp_clone_dir.exists():
        shutil.rmtree(temp_clone_dir, ignore_errors=True)

    print(f"\n[*] Scanning repository: {git_url} (ref: {ref})...")
    clone_cmd = ["git", "clone", "--depth", "1", "--branch", ref, git_url, str(temp_clone_dir)]
    code, _, err = run_cmd(clone_cmd)
    if code != 0:
        clone_cmd = ["git", "clone", "--depth", "1", git_url, str(temp_clone_dir)]
        code, _, err = run_cmd(clone_cmd)
        if code != 0:
            print(f"[ERROR] Failed to clone {git_url}:\n{err}", file=sys.stderr)
            return

    try:
        discovered: List[Dict[str, Any]] = []

        # 1. Scan for Skills: directories containing SKILL.md
        for p in temp_clone_dir.rglob("SKILL.md"):
            if ".git" in p.parts:
                continue
            skill_dir = p.parent
            subpath = skill_dir.relative_to(temp_clone_dir)
            name = skill_dir.name
            desc = "Skill workflow"
            try:
                content = p.read_text(encoding="utf-8", errors="ignore")
                if content.startswith("---") and "---" in content[3:]:
                    fm = content[3:].split("---", 1)[0]
                    for line in fm.splitlines():
                        if line.startswith("description:"):
                            desc = line.split(":", 1)[1].strip().strip('"').strip("'")
                        elif line.startswith("name:"):
                            name = line.split(":", 1)[1].strip()
            except Exception:
                pass

            chars = sum(f.stat().st_size for f in skill_dir.rglob("*") if f.is_file())
            discovered.append({
                "type": "skill",
                "name": name,
                "subpath": str(subpath) if str(subpath) != "." else "",
                "description": desc,
                "tokens": chars // 4,
            })

        # 2. Scan for Agents: md files in agents/ or with persona structures
        for cand in [temp_clone_dir / "agents", temp_clone_dir / ".agents" / "agents"]:
            if cand.exists() and cand.is_dir():
                for af in cand.glob("*.md"):
                    subpath = af.relative_to(temp_clone_dir)
                    desc = "Specialized agent persona"
                    try:
                        first_lines = af.read_text(encoding="utf-8", errors="ignore").splitlines()[:5]
                        for l in first_lines:
                            if l.startswith(">"):
                                desc = l.lstrip(">").strip()
                                break
                    except Exception:
                        pass
                    discovered.append({
                        "type": "agent",
                        "name": af.stem,
                        "subpath": str(subpath),
                        "description": desc,
                        "tokens": af.stat().st_size // 4,
                    })

        # 3. Scan for Instructions: md files in instructions/
        for cand in [temp_clone_dir / "instructions", temp_clone_dir / ".agents" / "instructions"]:
            if cand.exists() and cand.is_dir():
                for inf in cand.glob("*.md"):
                    subpath = inf.relative_to(temp_clone_dir)
                    discovered.append({
                        "type": "instruction",
                        "name": inf.stem,
                        "subpath": str(subpath),
                        "description": f"Instruction set for {inf.stem}",
                        "tokens": inf.stat().st_size // 4,
                    })

        # 4. Scan for Prompts: md files in prompts/
        for cand in [temp_clone_dir / "prompts", temp_clone_dir / ".agents" / "prompts"]:
            if cand.exists() and cand.is_dir():
                for pf in cand.glob("*.md"):
                    subpath = pf.relative_to(temp_clone_dir)
                    discovered.append({
                        "type": "prompt",
                        "name": pf.stem,
                        "subpath": str(subpath),
                        "description": f"Prompt template for {pf.stem}",
                        "tokens": pf.stat().st_size // 4,
                    })

        # 5. Scan for Plugins: folders with plugin.json
        for pf in temp_clone_dir.rglob("plugin.json"):
            if ".git" in pf.parts:
                continue
            plug_dir = pf.parent
            subpath = plug_dir.relative_to(temp_clone_dir)
            pname = plug_dir.name
            pdesc = "Plugin bundle"
            try:
                pdata = json.loads(pf.read_text(encoding="utf-8"))
                pname = pdata.get("name", pname)
                pdesc = pdata.get("description", pdesc)
            except Exception:
                pass
            chars = sum(f.stat().st_size for f in plug_dir.rglob("*") if f.is_file())
            discovered.append({
                "type": "plugin",
                "name": pname,
                "subpath": str(subpath),
                "description": pdesc,
                "tokens": chars // 4,
            })

        # 6. Scan for MCP Configs in repo
        for mcpf in temp_clone_dir.rglob("mcp.json"):
            if ".git" in mcpf.parts:
                continue
            try:
                mcp_data = json.loads(mcpf.read_text(encoding="utf-8"))
                srvs = mcp_data.get("mcpServers", {})
                for sname, sdata in srvs.items():
                    discovered.append({
                        "type": "mcp-server",
                        "name": sname,
                        "subpath": str(mcpf.relative_to(temp_clone_dir)),
                        "description": sdata.get("description", f"MCP server '{sname}'"),
                        "tokens": 200,
                        "mcp_payload": sdata,
                    })
            except Exception:
                pass

        # 7. Scan for Schemas: json files in schemas/ or .agents/schemas/
        for cand in [temp_clone_dir / "schemas", temp_clone_dir / ".agents" / "schemas"]:
            if cand.exists() and cand.is_dir():
                for sf in cand.glob("*.json"):
                    subpath = sf.relative_to(temp_clone_dir)
                    sname = sf.stem
                    if sname.endswith(".schema"):
                        sname = sname[:-7]
                    discovered.append({
                        "type": "schema",
                        "name": sname,
                        "subpath": str(subpath),
                        "description": f"JSON Schema definition for {sname}",
                        "tokens": sf.stat().st_size // 4,
                    })

        # 8. Scan for Scripts: files in scripts/ or .agents/scripts/
        for cand in [temp_clone_dir / "scripts", temp_clone_dir / ".agents" / "scripts"]:
            if cand.exists() and cand.is_dir():
                for scf in cand.iterdir():
                    if scf.is_file() and not scf.name.startswith("."):
                        subpath = scf.relative_to(temp_clone_dir)
                        discovered.append({
                            "type": "script",
                            "name": scf.name,
                            "subpath": str(subpath),
                            "description": f"Automation script {scf.name}",
                            "tokens": scf.stat().st_size // 4,
                        })

        # 9. Scan for Hooks: files in hooks/ or .agents/hooks/
        for cand in [temp_clone_dir / "hooks", temp_clone_dir / ".agents" / "hooks"]:
            if cand.exists() and cand.is_dir():
                for hf in cand.iterdir():
                    if hf.is_file() and not hf.name.startswith("."):
                        subpath = hf.relative_to(temp_clone_dir)
                        discovered.append({
                            "type": "hook",
                            "name": hf.name,
                            "subpath": str(subpath),
                            "description": f"Lifecycle hook {hf.name}",
                            "tokens": hf.stat().st_size // 4,
                        })

        if not discovered:
            print(f"[WARN] No standard agent resources found in {git_url}.")
            return

        unique_disc = {}
        for d in discovered:
            key = (d["type"], d["name"])
            if key not in unique_disc:
                unique_disc[key] = d
        items = list(unique_disc.values())

        print(f"\n======================= Discovered Agent Resources ({len(items)}) =======================")
        print(f"Repository: {git_url}\n")

        for idx, item in enumerate(items, 1):
            tok = item["tokens"]
            if tok < 4000:
                rec_badge = "⭐ Highly Recommended (Lightweight & Focused)"
                item["recommended"] = True
            elif tok < 15000:
                rec_badge = "📦 Standard"
                item["recommended"] = False
            else:
                rec_badge = "⚠️  Heavy (Large context footprint)"
                item["recommended"] = False

            print(f"[{idx}] [{item['type'].upper()}] {item['name']}")
            print(f"    • Subpath : {item['subpath'] or '(root)'}")
            print(f"    • Tokens  : ~{tok:,} tokens | {rec_badge}")
            print(f"    • Desc    : {item['description']}")
            print()

        print("==========================================================================================")

        auto_recommended = getattr(args, "import_recommended", False)
        auto_all = getattr(args, "import_all", False)
        auto_yes = getattr(args, "yes", False)

        selected_indices: List[int] = []
        if auto_all:
            selected_indices = list(range(1, len(items) + 1))
        elif auto_recommended:
            selected_indices = [i + 1 for i, it in enumerate(items) if it.get("recommended")]
        else:
            try:
                choice = input("Enter resource numbers to import (e.g. '1,3', 'recommended', 'all', or 'q' to quit): ").strip().lower()
                if choice in ("q", "quit", "exit", ""):
                    print("[INFO] Import cancelled.")
                    return
                elif choice == "all":
                    selected_indices = list(range(1, len(items) + 1))
                elif choice == "recommended":
                    selected_indices = [i + 1 for i, it in enumerate(items) if it.get("recommended")]
                else:
                    for part in choice.split(","):
                        part = part.strip()
                        if part.isdigit():
                            val = int(part)
                            if 1 <= val <= len(items):
                                selected_indices.append(val)
            except (KeyboardInterrupt, EOFError):
                print("\n[INFO] Cancelled.")
                return

        if not selected_indices:
            print("[INFO] No resources selected for import.")
            return

        print(f"\n[*] Importing {len(selected_indices)} selected resource(s)...")
        for num in selected_indices:
            res = items[num - 1]
            target_res_type = "mcp" if res["type"] == "mcp-server" else res["type"]
            install_from_repo(
                res_type=target_res_type,
                name=res["name"],
                raw_url=git_url,
                ref=ref,
                subpath=res["subpath"],
                description=res["description"],
                raw=False,
                auto_yes=auto_yes,
            )

        print("\n🎉 [SUCCESS] Selected resources successfully imported and registered!")
    finally:
        if temp_clone_dir.exists():
            shutil.rmtree(temp_clone_dir, ignore_errors=True)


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

    # 2. SSOT & Adapters
    agents_md = WORKSPACE_ROOT / "AGENTS.md"
    if agents_md.exists():
        checks.append(("PASS", "Architecture", "Canonical AGENTS.md (SSOT) exists in workspace root"))
    else:
        checks.append(("FAIL", "Architecture", "AGENTS.md (SSOT) is missing from workspace root"))

    adapters = [
        ("Claude Code", WORKSPACE_ROOT / "CLAUDE.md", "AGENTS.md"),
        ("Antigravity", WORKSPACE_ROOT / "GEMINI.md", "AGENTS.md"),
        ("Qwen Code", WORKSPACE_ROOT / "QWEN.md", "AGENTS.md"),
        ("Cursor", WORKSPACE_ROOT / ".cursorrules", "AGENTS.md"),
        ("Windsurf", WORKSPACE_ROOT / ".windsurfrules", "AGENTS.md"),
        ("GitHub Copilot", WORKSPACE_ROOT / ".github" / "copilot-instructions.md", "AGENTS.md"),
        ("EditorConfig", WORKSPACE_ROOT / ".editorconfig", None),
    ]
    for name, apath, ref in adapters:
        if not apath.exists():
            checks.append(("WARN", "Adapters", f"Adapter for {name} is missing: {apath.name}"))
        else:
            if ref:
                content = apath.read_text(encoding="utf-8", errors="ignore")
                if ref in content:
                    checks.append(("PASS", "Adapters", f"{name} adapter ({apath.name}) correctly links to {ref}"))
                else:
                    checks.append(("WARN", "Adapters", f"{name} adapter ({apath.name}) does not mention {ref}"))
            else:
                checks.append(("PASS", "Adapters", f"{name} ({apath.name}) configured"))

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
    if (SCHEMAS_DIR / "registry.schema.json").exists() and (SCHEMAS_DIR / "mcp.schema.json").exists():
        checks.append(("PASS", "Schemas", "Local JSON schemas present (.agents/schemas/)"))
    else:
        checks.append(("WARN", "Schemas", "One or more JSON schemas missing in .agents/schemas/"))

    # 6. Security & Leaks
    leak_patterns = [
        (r"AIza[0-9A-Za-z-_]{35}", "Google API Key"),
        (r"sk-[a-zA-Z0-9_-]{20,}", "OpenAI/Anthropic API Key"),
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

    # Print results grouped by category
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

    # Replace placeholders in AGENTS.md
    content = re.sub(r"- \*\*Project\*\*:.*", f"- **Project**: `{project_name}`", content)
    content = re.sub(r"- \*\*Stack / Technologies\*\*:.*", f"- **Stack / Technologies**: {stack}", content)
    content = re.sub(r"- \*\*Goal\*\*:.*", f"- **Goal**: {goal}", content)

    agents_md.write_text(content, encoding="utf-8")
    print(f"[*] Updated {agents_md.name} with project context:")
    print(f"    • Name : {project_name}")
    print(f"    • Stack: {stack}")
    print(f"    • Goal : {goal}")

    # Synchronize MCP
    if MCP_FILE.exists():
        cmd_mcp_sync(load_mcp_config())

    # Synchronize AI Ignore
    if AIIGNORE_FILE.exists():
        sync_aiignore()

    print("\n✅ Initialization complete. Running environment doctor...")
    cmd_doctor(args)


# =====================================================================================
# AI FRONTEND CORE — HUB DISTRIBUTION, MULTI-MACHINE SYNC & IP PROTECTION
# =====================================================================================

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
SHARED_AGENT_FILES = ["mcp.json", "aiignore", "registry.json"]
ROOT_ADAPTER_FILES = [
    "CLAUDE.md",
    "GEMINI.md",
    "QWEN.md",
    ".cursorrules",
    ".windsurfrules",
    ".github/copilot-instructions.md",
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


def _build_local_agents_md(project_name: str) -> str:
    return (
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
        "- Never commit any files under `.agents/`, assistant shims, `.mcp.json`, or `.vscode/mcp.json` to this repository.\n"
    )


def _write_target_mcp_and_ignore(
    target: Path,
    managed_paths: List[str],
    force: bool,
    allowed_mcp: Optional[Any] = None,
) -> None:
    # Sync MCP adapters into target without touching .vscode/settings.json
    if MCP_FILE.exists():
        mcp_cfg = load_mcp_config()
        all_servers = mcp_cfg.get("mcpServers", {})
        if isinstance(allowed_mcp, list):
            allowed_set = set(allowed_mcp)
            servers = {k: v for k, v in all_servers.items() if k in allowed_set}
        else:
            servers = all_servers

        mcp_targets: List[Tuple[str, Dict[str, Any]]] = [
            (".mcp.json", {"mcpServers": servers}),
            (".vscode/mcp.json", {"mcpServers": servers}),
            ("opencode.json", _build_opencode_mcp_payload(servers)),
            (".qwen/settings.json", {"mcpServers": _build_qwen_mcp_servers(servers)}),
        ]
        if isinstance(allowed_mcp, list):
            filtered_canonical = dict(mcp_cfg)
            filtered_canonical["mcpServers"] = servers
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

    # Sync AI ignore adapters into target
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


def _install_ip_guard_hook(target: Path, git_dir: Optional[Path]) -> Tuple[bool, str]:
    if git_dir is None:
        return False, "Target is not a Git repository; pre-commit IP guard skipped."

    rc, hooks_path, _ = _run_git(target, ["config", "--get", "core.hooksPath"])
    if rc == 0 and hooks_path:
        return (
            False,
            f"Target uses custom core.hooksPath ('{hooks_path}'). Skipped modifying tracked hooks; "
            ".git/info/exclude still protects unstaged IP, and you can invoke .agents/hooks/prevent-ai-ip-leak manually.",
        )

    pre_commit = git_dir / "hooks" / "pre-commit"
    hook_lines = [
        'AI_CORE_GUARD="$(git rev-parse --show-toplevel)/.agents/hooks/prevent-ai-ip-leak"',
        'if [ -x "$AI_CORE_GUARD" ]; then',
        '  "$AI_CORE_GUARD" || exit 1',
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
        path_str = line[3:].strip()
        if " -> " in path_str:
            path_str = path_str.split(" -> ", 1)[1].strip()
        if any(path_str == p or path_str.startswith(p) for p in PROTECTED_IP_PREFIXES):
            leaks.append(path_str)
        elif managed_agents_md and path_str == "AGENTS.md":
            leaks.append(path_str)
    return leaks


def _infer_core_name(hub_path: Path) -> str:
    """Infers a clean profile name (e.g., frontend, backend, database) from the hub directory name."""
    raw = hub_path.name.lower()
    raw = re.sub(r"^ai[-_]", "", raw)
    raw = re.sub(r"[-_](core|starter|hub)$", "", raw)
    return raw or "default"


def _load_core_registry_config() -> Dict[str, Any]:
    if not CORE_CONFIG_FILE.exists():
        return {"default_core": None, "cores": {}}
    try:
        data = json.loads(CORE_CONFIG_FILE.read_text(encoding="utf-8"))
        data.setdefault("cores", {})
        return data
    except Exception:
        return {"default_core": None, "cores": {}}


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

    CORE_CONFIG_DIR.mkdir(parents=True, exist_ok=True)
    cfg = _load_core_registry_config()
    cfg["cores"][core_name] = {
        "hub_path": str(hub_path),
        "remote": remote_url,
        "updated_at": _utc_now_iso(),
    }
    if set_default or not cfg.get("default_core") or len(cfg["cores"]) == 1:
        cfg["default_core"] = core_name
        cfg["hub_path"] = str(hub_path)  # Backward-compatible top-level pointer

    with open(CORE_CONFIG_FILE, "w", encoding="utf-8") as f:
        json.dump(cfg, f, indent=2)
        f.write("\n")

    is_def = " (default)" if cfg.get("default_core") == core_name else ""
    print(f"✅ Registered core profile '{core_name}'{is_def} -> {hub_path}")
    print(f"   Config saved to: {CORE_CONFIG_FILE}")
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
        print(f'   Add this to your shell profile (~/.zshrc or ~/.bashrc):')
        print(f'   export PATH="{bin_dir}:$PATH"')
    else:
        print(f"🚀 Ready! You can now run '{cli_name} attach' from any repository.")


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
    profile_name = (
        requested_profile
        or (existing_state.get("profile") if existing_state else None)
        or profiles_cfg.get("default_profile")
        or "all"
    )
    try:
        resolved_profile = _resolve_profile(profile_name, profiles_cfg)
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

    # 2. Mount .agents/instructions per-file (always excluding *-memory.md so project memory stays local)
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
            if allowed_inst is not None and item.name not in allowed_inst:
                continue
            rel = f".agents/instructions/{item.name}"
            _mount_file(item, target / rel, mode)
            track_managed(rel)

    # 3. Mount shared .agents root files + CORE-AGENTS.md
    # (When mcp_servers is filtered by a profile, _write_target_mcp_and_ignore writes filtered .agents/mcp.json.)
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

    # 4. Mount root assistant adapters (never clobbering tracked repo files unless --force)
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
    if _is_git_tracked(target, "AGENTS.md") and not force:
        print("[INFO] Preserving existing tracked AGENTS.md in target repo. Core rules are at .agents/CORE-AGENTS.md.")
    elif not target_agents_md.exists() or ("AGENTS.md" in old_managed and force):
        if target_agents_md.is_symlink():
            target_agents_md.unlink()
        target_agents_md.write_text(_build_local_agents_md(target.name), encoding="utf-8")
        track_managed("AGENTS.md")
        print("[*] Created project-local AGENTS.md overlay (excluded from Git).")
    elif "AGENTS.md" in old_managed and target_agents_md.exists():
        track_managed("AGENTS.md")
    else:
        print("[INFO] Existing untracked AGENTS.md preserved (not overwritten). Core rules are at .agents/CORE-AGENTS.md.")

    # 6. Sync MCP (.mcp.json, .vscode/mcp.json, opencode.json, .qwen/settings.json) and AI Ignore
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
        # Never delete a parent directory if active managed paths now live inside it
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
        "hub_path": str(WORKSPACE_ROOT.resolve()),
        "hub_remote": _get_hub_remote(),
        "hub_commit": _get_hub_commit(),
        "mode": mode,
        "attached_at": existing_state.get("attached_at", _utc_now_iso()) if existing_state else _utc_now_iso(),
        "updated_at": _utc_now_iso(),
        "managed_paths": sorted(set(managed_paths)),
    }
    _save_target_state(target, state)

    # 8. IP Protection Layer 1: .git/info/exclude (invisible to public Git)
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
            "AGENTS.md",
        ]:
            if rel in state["managed_paths"] and not _is_git_tracked(target, rel):
                exclude_lines.append(rel)
        _update_managed_block(exclude_file, EXCLUDE_START, EXCLUDE_END, exclude_lines)
        print(f"🛡️  Updated invisible Git exclusions: {exclude_file}")

    # 9. IP Protection Layer 2: Pre-commit anti-leak hook
    if not no_hook:
        hook_ok, hook_msg = _install_ip_guard_hook(target, git_dir)
        print(f"{'🛡️ ' if hook_ok else '⚠️ '} {hook_msg}")

    # 10. Post-attach leak verification
    if git_dir is not None:
        leaks = _check_target_git_leaks(target, state)
        if leaks:
            print("⚠️  [LEAK WARNING] Git still sees private AI paths:")
            for item in leaks:
                print(f"    - {item}")
        else:
            print("🎉 [IP SAFE] Verified via `git status`: ZERO private AI files visible to Git.")
    print("")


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

    # Remove state file
    state_file = target / CORE_STATE_REL
    if state_file.exists():
        state_file.unlink()

    # Clean up .agents/ directory (preserving local memory files unless --purge)
    target_agents = target / ".agents"
    if target_agents.exists():
        if purge:
            shutil.rmtree(target_agents)
            print("[*] Purged .agents/ directory including local memory files.")
        else:
            # Remove empty subdirectories first
            for sub in [
                target_agents / "skills",
                target_agents / "agents",
                target_agents / "prompts",
                target_agents / "instructions",
                target_agents,
            ]:
                if sub.exists() and sub.is_dir() and not sub.is_symlink():
                    try:
                        sub.rmdir()
                    except OSError:
                        pass
            if target_agents.exists():
                print("[INFO] Preserved non-managed local files under .agents/ (e.g., project memory). Use --purge to delete all.")

    # Clean empty .vscode, .github, or .qwen only if empty
    for maybe_empty in [target / ".vscode", target / ".github", target / ".qwen"]:
        if maybe_empty.exists() and maybe_empty.is_dir():
            try:
                maybe_empty.rmdir()
            except OSError:
                pass

    # Remove managed exclusions & pre-commit hook block
    git_dir = _resolve_git_dir(target)
    if git_dir is not None:
        if _remove_managed_block(git_dir / "info" / "exclude", EXCLUDE_START, EXCLUDE_END):
            print("[*] Removed managed block from .git/info/exclude.")
        if _remove_ip_guard_hook(git_dir):
            print("[*] Removed anti-leak guard from .git/hooks/pre-commit.")

    print(f"✅ Detached cleanly ({removed_count} managed path(s) removed).\n")


def cmd_pull(args: argparse.Namespace) -> None:
    """Downstream sync: updates an attached target repo from ai-frontend-core (and repairs symlinks)."""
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
    profile = getattr(args, "profile", None) or state.get("profile", "all")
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

    # If symlink points straight into the hub, changes are already live in the hub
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
    cmd_verify(argparse.Namespace(fix=False))
    print("📝 Reminder (Rule 6): If this is a brand-new resource, update docs/agent-resources-catalog.md in ai-frontend-core.")


def cmd_status(args: argparse.Namespace) -> None:
    """Reports attachment mode, hub parity, broken symlinks, and Git IP leak check for a target repo."""
    target = Path(args.target).expanduser().resolve() if args.target else Path.cwd().resolve()
    print("\n======================= 🔗 AI Frontend Core Status =======================")
    print(f"Target workspace : {target}")
    print(f"Active Core hub  : {WORKSPACE_ROOT}")

    if target == WORKSPACE_ROOT.resolve():
        print("Role             : 🏠 Core Hub Repository (SSOT)")
        print(f"Hub HEAD commit  : {(_get_hub_commit() or 'unknown')[:12]}")
        print(f"Global config    : {CORE_CONFIG_FILE} ({'registered' if CORE_CONFIG_FILE.exists() else 'not registered'})")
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
    commit_status = "🟢 Up to date" if attached_commit == current_commit else f"⚠️  Drift (attached: {attached_commit[:8]} vs hub: {current_commit[:8]}; run `ai-core pull`)"

    # Check broken symlinks
    broken: List[str] = []
    for rel in state.get("managed_paths", []):
        p = target / rel
        if p.is_symlink() and not p.exists():
            broken.append(rel)

    git_dir = _resolve_git_dir(target)
    exclude_ok = False
    hook_ok = False
    if git_dir is not None:
        excl = git_dir / "info" / "exclude"
        exclude_ok = excl.exists() and EXCLUDE_START in excl.read_text(encoding="utf-8", errors="ignore")
        hook = git_dir / "hooks" / "pre-commit"
        hook_ok = hook.exists() and HOOK_START in hook.read_text(encoding="utf-8", errors="ignore")

    leaks = _check_target_git_leaks(target, state) if git_dir is not None else []

    print(f"Attachment       : 🟢 Attached ({mode} mode)")
    print(f"Profile          : {state.get('profile', 'all')}")
    print(f"Hub parity       : {commit_status}")
    print(f"Broken symlinks  : {'🟢 None' if not broken else '❌ ' + ', '.join(broken)}")
    print(f".git/info/exclude: {'🟢 Protected' if exclude_ok else '⚠️  Missing managed block'}")
    print(f"Pre-commit guard : {'🟢 Installed' if hook_ok else '⚠️  Not installed (or custom core.hooksPath)'}")
    print(f"Git leak check   : {'🟢 Clean (0 private files visible)' if not leaks else '❌ EXPOSED: ' + ', '.join(leaks)}")
    print("==========================================================================\n")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Universal Agent Resource Manager & AI Frontend Core Hub CLI.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    # CORE HUB DISTRIBUTION & IP-PROTECTED INJECTION COMMANDS
    reg_p = subparsers.add_parser("register", help="Register a named AI core hub profile (e.g., frontend, backend, database).")
    reg_p.add_argument("--core-name", help="Profile name (defaults to inferred repo name, e.g., frontend)")
    reg_p.add_argument("--path", help="Optional explicit hub directory path (defaults to current core repo)")
    reg_p.add_argument("--default", action="store_true", help="Set this core profile as the default for `ai-core`")
    reg_p.set_defaults(func=cmd_register)

    cores_p = subparsers.add_parser("cores", help="List all registered AI core profiles (frontend, backend, database, etc.).")
    cores_p.set_defaults(func=cmd_cores)

    prof_p = subparsers.add_parser("profiles", help="List available selective injection profiles from .agents/profiles.json.")
    prof_p.set_defaults(func=cmd_profiles)

    icli_p = subparsers.add_parser("install-cli", help="Install the global 'ai-core' CLI launcher into PATH and register this core.")
    icli_p.add_argument("--core-name", help="Profile name to register (defaults to inferred repo name, e.g., frontend)")
    icli_p.add_argument("--bin-dir", default="~/.local/bin", help="Target directory in PATH (default: ~/.local/bin)")
    icli_p.add_argument("--name", default="ai-core", help="Executable name (default: ai-core)")
    icli_p.set_defaults(func=cmd_install_cli)

    att_p = subparsers.add_parser("attach", help="Inject private ai-frontend-core layer into a target repo with IP protection.")
    att_p.add_argument("target", nargs="?", help="Target repository directory (defaults to current working directory)")
    att_p.add_argument("--mode", choices=["symlink", "copy"], default="symlink", help="Injection mode: symlink (local live sync) or copy (remote/container isolation)")
    att_p.add_argument("--profile", help="Selective resource profile from .agents/profiles.json (e.g., minimal, design-tokens, web-components, full-frontend, all)")
    att_p.add_argument("--force", action="store_true", help="Overwrite existing tracked adapters if present")
    att_p.add_argument("--allow-non-git", action="store_true", help="Allow attaching to a directory without Git")
    att_p.add_argument("--no-hook", action="store_true", help="Skip installing the anti-leak pre-commit Git hook")
    att_p.set_defaults(func=cmd_attach)

    det_p = subparsers.add_parser("detach", help="Cleanly unmount ai-frontend-core files, exclusions, and hook from a target repo.")
    det_p.add_argument("target", nargs="?", help="Target repository directory (defaults to current working directory)")
    det_p.add_argument("--purge", action="store_true", help="Also delete project-local files under .agents/ (e.g., local memory)")
    det_p.set_defaults(func=cmd_detach)

    pull_p = subparsers.add_parser("pull", help="Downstream sync: refresh an attached target repo from ai-frontend-core.")
    pull_p.add_argument("target", nargs="?", help="Target repository directory (defaults to current working directory)")
    pull_p.add_argument("--mode", choices=["symlink", "copy"], help="Optionally switch injection mode during pull")
    pull_p.add_argument("--profile", help="Optionally switch selective injection profile during pull")
    pull_p.add_argument("--git-pull", action="store_true", help="Run `git pull --ff-only` inside ai-frontend-core first")
    pull_p.set_defaults(func=cmd_pull)

    prom_p = subparsers.add_parser("promote", help="Upstream sync: promote a new/updated resource from a target repo into ai-frontend-core.")
    prom_p.add_argument("name", help="Name of the resource to promote (e.g., skill or instruction name)")
    prom_p.add_argument("target", nargs="?", help="Target repository directory (defaults to current working directory)")
    prom_p.add_argument("--type", help="Optional resource type (skill, agent, instruction, prompt, hook, plugin, script, schema)")
    prom_p.add_argument("-y", "--yes", action="store_true", help="Apply promotion without interactive confirmation")
    prom_p.set_defaults(func=cmd_promote)

    stat_p = subparsers.add_parser("status", help="Inspect attachment state, hub parity, and Git IP leak safety for a target repo.")
    stat_p.add_argument("target", nargs="?", help="Target repository directory (defaults to current working directory)")
    stat_p.set_defaults(func=cmd_status)

    # DISCOVER & SUGGEST
    disc_p = subparsers.add_parser("discover", help="Scan a remote repo and suggest best resources to import.")
    disc_p.add_argument("url", help="GitHub or Git repository URL to inspect")
    disc_p.add_argument("--ref", help="Branch, tag, or commit to inspect (defaults to main)")
    disc_p.add_argument("--import-recommended", action="store_true", help="Automatically import all recommended resources")
    disc_p.add_argument("--import-all", action="store_true", help="Automatically import all discovered resources")
    disc_p.add_argument("-y", "--yes", action="store_true", help="Automatically accept cross-agent neutralization")
    disc_p.set_defaults(func=cmd_discover)

    # MCP MANAGEMENT
    mcp_p = subparsers.add_parser("mcp", help="Manage Model Context Protocol (MCP) server configurations.")
    mcp_sub = mcp_p.add_subparsers(dest="mcp_action", required=False)

    mcp_list_p = mcp_sub.add_parser("list", help="List configured MCP servers.")
    mcp_list_p.set_defaults(func=cmd_mcp, mcp_action="list")

    mcp_tmpl_p = mcp_sub.add_parser("templates", help="List popular MCP server presets.")
    mcp_tmpl_p.set_defaults(func=cmd_mcp, mcp_action="templates")

    mcp_add_tmpl = mcp_sub.add_parser("add-template", help="Add a popular MCP server preset.")
    mcp_add_tmpl.add_argument("template_name", help="Preset name (e.g. filesystem, fetch, sqlite, github, memory)")
    mcp_add_tmpl.set_defaults(func=cmd_mcp, mcp_action="add-template")

    mcp_add_p = mcp_sub.add_parser("add", help="Register a custom MCP server.")
    mcp_add_p.add_argument("name", help="Unique identifier for the MCP server")
    mcp_add_p.add_argument("--cmd", required=True, help="Command executable (e.g. npx, uvx, python3, node)")
    mcp_add_p.add_argument("--args", nargs="*", help="Arguments passed to the command")
    mcp_add_p.add_argument("--env", nargs="*", help="Environment variables in KEY=VALUE format")
    mcp_add_p.add_argument("--description", help="Description of the MCP server tools")
    mcp_add_p.set_defaults(func=cmd_mcp, mcp_action="add")

    mcp_rm_p = mcp_sub.add_parser("remove", help="Remove an MCP server.")
    mcp_rm_p.add_argument("name", help="Identifier of the MCP server to remove")
    mcp_rm_p.set_defaults(func=cmd_mcp, mcp_action="remove")

    mcp_sync_p = mcp_sub.add_parser("sync", help="Synchronize .agents/mcp.json to .vscode/mcp.json, .mcp.json, opencode.json, and .qwen/settings.json.")
    mcp_sync_p.set_defaults(func=cmd_mcp, mcp_action="sync")

    mcp_exp_p = mcp_sub.add_parser("export", help="Export .agents/mcp.json in a tool-specific format (hermes, opencode, qwen).")
    mcp_exp_p.add_argument("--format", choices=["hermes", "opencode", "qwen"], default="hermes", help="Target tool format (default: hermes)")
    mcp_exp_p.set_defaults(func=cmd_mcp, mcp_action="export")

    mcp_p.set_defaults(func=cmd_mcp, mcp_action="list")

    # ADD / CREATE / IMPORT
    add_p = subparsers.add_parser("add", help="Add or scaffold an agent resource (alias: create).")
    add_p.add_argument("type", help="Resource type: skill, agent, instruction, plugin, prompt, schema, script, hook, mcp")
    add_p.add_argument("name", help="Name or identifier of the resource")
    add_p.add_argument("--url", help="GitHub or Git repository URL to clone from")
    add_p.add_argument("--ref", help="Branch, tag, or commit to checkout (defaults to main)")
    add_p.add_argument("--subpath", help="Folder or file path inside the remote repository")
    add_p.add_argument("--author", help="Author name for user-created resources")
    add_p.add_argument("--description", help="Description of the resource")
    add_p.add_argument("--raw", action="store_true", help="Preserve raw upstream content without neutralization check")
    add_p.add_argument("-y", "--yes", action="store_true", help="Automatically accept cross-agent neutralization without prompting")
    add_p.set_defaults(func=cmd_add)

    # CREATE (Alias for add without --url)
    create_p = subparsers.add_parser("create", help="Scaffold a new user-created agent resource.")
    create_p.add_argument("type", help="Resource type: skill, agent, instruction, plugin, prompt, schema, script, hook, mcp")
    create_p.add_argument("name", help="Name or identifier of the resource")
    create_p.add_argument("--author", help="Author name for user-created resources")
    create_p.add_argument("--description", help="Description of the resource")
    create_p.set_defaults(func=cmd_add, url=None, ref=None, subpath=None, raw=False, yes=False)

    # SYNC
    sync_p = subparsers.add_parser("sync", help="Register existing untracked workspace resources as user-created.")
    sync_p.add_argument("--author", help="Author name to attribute untracked items to")
    sync_p.set_defaults(func=cmd_sync)

    # UPDATE
    update_p = subparsers.add_parser("update", help="Update tracked remote resource(s) from remote GitHub.")
    update_p.add_argument("name", nargs="?", help="Specific resource name to update (updates all remote if omitted)")
    update_p.add_argument("--raw", action="store_true", help="Preserve raw upstream content without neutralization check")
    update_p.add_argument("-y", "--yes", action="store_true", help="Automatically accept cross-agent neutralization without prompting")
    update_p.set_defaults(func=cmd_update)

    # NEUTRALIZE
    neut_p = subparsers.add_parser("neutralize", help="Audit and prompt to neutralize model/vendor locks on an existing resource.")
    neut_p.add_argument("name", help="Resource name to neutralize")
    neut_p.add_argument("-y", "--yes", action="store_true", help="Automatically accept cross-agent neutralization without prompting")
    neut_p.set_defaults(func=cmd_neutralize)

    # VERIFY / VALIDATE
    verify_p = subparsers.add_parser("verify", help="Audit, lint, and verify health of all agent resources.")
    verify_p.add_argument("--fix", action="store_true", help="Automatically resolve repairable issues (such as executable permissions)")
    verify_p.set_defaults(func=cmd_verify)

    # ANALYZE / INSPECT
    analyze_p = subparsers.add_parser("analyze", help="Deep inspection of token size, line count, and cross-agent compatibility.")
    analyze_p.add_argument("name", nargs="?", help="Specific resource name to analyze (analyzes all if omitted)")
    analyze_p.set_defaults(func=cmd_analyze)

    # EXPORT
    export_p = subparsers.add_parser("export", help="Package resource(s) into a portable bundle (.tar.gz or .zip).")
    export_p.add_argument("name", nargs="?", help="Resource name to export (or 'all' for complete library)")
    export_p.add_argument("--output", "-o", help="Target output file path")
    export_p.add_argument("--format", choices=["tar.gz", "zip"], default="tar.gz", help="Archive format")
    export_p.set_defaults(func=cmd_export)

    # INFO
    info_p = subparsers.add_parser("info", help="Display metadata card and files for a specific resource.")
    info_p.add_argument("name", help="Name of the resource")
    info_p.set_defaults(func=cmd_info)

    # LIST
    list_p = subparsers.add_parser("list", help="List all tracked and local agent resources.")
    list_p.set_defaults(func=cmd_list)

    # REMOVE
    remove_p = subparsers.add_parser("remove", help="Remove a resource and deregister it.")
    remove_p.add_argument("name", help="Name of the resource to remove")
    remove_p.set_defaults(func=cmd_remove)

    # DOCTOR (Diagnostics)
    doctor_p = subparsers.add_parser("doctor", help="Run comprehensive environment and configuration diagnostics.")
    doctor_p.set_defaults(func=cmd_doctor)

    # INIT (Workspace Scaffolding)
    init_p = subparsers.add_parser("init", help="Scaffold or initialize project context and stack in AGENTS.md.")
    init_p.add_argument("--name", help="Project name")
    init_p.add_argument("--stack", help="Target tech stack or framework")
    init_p.add_argument("--goal", help="Project objective or purpose")
    init_p.add_argument("--author", help="Author or maintainer name")
    init_p.add_argument("--non-interactive", action="store_true", help="Skip interactive prompts")
    init_p.set_defaults(func=cmd_init)

    # IGNORE (AI Exclusions)
    ignore_p = subparsers.add_parser("ignore", help="Manage AI assistant exclusion rules (.agents/aiignore).")
    ignore_sub = ignore_p.add_subparsers(dest="ignore_action", required=False)
    ignore_sync_p = ignore_sub.add_parser("sync", help="Synchronize .agents/aiignore to .cursorignore and .claudeignore.")
    ignore_sync_p.set_defaults(func=cmd_ignore, ignore_action="sync")
    ignore_check_p = ignore_sub.add_parser("check", help="Check parity between .agents/aiignore and adapter files.")
    ignore_check_p.set_defaults(func=cmd_ignore, ignore_action="check")
    ignore_p.set_defaults(func=cmd_ignore, ignore_action="sync")

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
