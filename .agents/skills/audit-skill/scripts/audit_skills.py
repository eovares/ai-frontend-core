#!/usr/bin/env python3
"""
Deterministic AI Agent Skill Auditor (Dual-Origin Policy: 'remote' vs 'user').

Enforces on ALL skills ('remote' and 'user'):
1. Mandatory SKILL.md entrypoint + agentskills.io frontmatter bounds.
2. Executable permissions (chmod +x) on scripts and zero leaked home paths.
3. Strict Cross-Agent Neutrality in Frontmatter AND Body across Antigravity,
   Claude Code, Cursor, GitHub Copilot, Windsurf, Codex, Gemini CLI, OpenCode,
   Qwen Code, Kimi Code CLI, Hermes Agent, and Grok (via host adapters).

Origin-Specific Directory & Authoring Policy:
- 'remote' (imported skills): Preserves upstream directory structure intact (guides/,
  templates/, tools/, etc.) for clean upstream Git sync ('agents-manager.py update');
  flags vendor metadata folders (e.g., agents/openai.yaml) as a non-blocking [WARN].
- 'user' (local skills, or --strict-all): Strictly enforces Standard Directory Anatomy
  at root (SKILL.md + optional {scripts/, references/, assets/}), 1-hop reference links
  from SKILL.md, < 500 lines, and description trigger optimization.
"""

import argparse
import json
import os
import re
import sys
from pathlib import Path
from typing import Any, Dict, List, Set, Tuple

NAME_REGEX = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")

ALLOWED_SKILL_DIRS = {"scripts", "references", "assets"}
ALLOWED_ROOT_FILES = {"SKILL.md", "LICENSE", "LICENSE.txt", "LICENSE.md"}
EXECUTABLE_SCRIPT_EXTS = {".py", ".sh", ".bash", ".js", ".cjs", ".mjs"}

META_GOVERNANCE_SKILLS = {
    "audit-skill",
    "manage-agent-resources",
    "create-agentsmd",
}

FM_FORBIDDEN_KEYS = {"model", "vendor", "agent", "provider"}

MODEL_LOCK_PATTERNS = [
    (
        re.compile(
            r"\b(claude-(?:3|4|sonnet|opus|haiku)[\w.-]*|gpt-(?:4|5)[\w.-]*|o[134]-(?:mini|preview|pro)[\w.-]*|gemini-(?:1\.5|2\.[05]|3)[\w.-]*|qwen-(?:2|3|coder)[\w.-]*|kimi-[\w.-]+|grok-(?:2|3|4|code)[\w.-]*)\b",
            re.IGNORECASE,
        ),
        "Hardcoded LLM model identifier",
    ),
]

VENDOR_PATH_PATTERNS = [
    (
        re.compile(
            r"(?:~/|\b)?\.(?:claude|gemini|cursor|copilot|windsurf|codex|qwen|opencode|kimi-code|hermes)/(?:skills|agents|rules|instructions|hooks|prompts|commands|installed-plugins|plugins)\b"
        ),
        "Vendor-specific directory path (use canonical .agents/)",
    ),
    (
        re.compile(r"\.github/(?:prompts|instructions|copilot-instructions\.md)\b"),
        "GitHub Copilot-specific config path (use canonical .agents/ or AGENTS.md)",
    ),
    (
        re.compile(r"\b(?:CLAUDE\.md|QWEN\.md|\.cursorrules|\.windsurfrules)\b"),
        "Assistant-specific rule file reference (use canonical AGENTS.md)",
    ),
]

ASSISTANT_COUPLING_PATTERNS = [
    (
        re.compile(
            r"\bYou are (?:Claude(?:\s+Code)?|GitHub\s+Copilot|Copilot|Cursor|Windsurf|Antigravity|Codex|Gemini(?:\s+CLI)?|ChatGPT|OpenCode|Qwen\s+Code|Kimi(?:\s+Code)?|Hermes\s+Agent|Grok(?:\s+CLI)?)\b",
            re.IGNORECASE,
        ),
        "Assistant-locked persona ('You are <Assistant>')",
    ),
    (
        re.compile(
            r"\b(?:ask|tell|prompt|instruct)\s+(?:GitHub\s+Copilot|Copilot|Claude(?:\s+Code)?|Cursor|Windsurf|Antigravity|Codex|Gemini(?:\s+CLI)?|OpenCode|Qwen\s+Code|Kimi(?:\s+Code)?|Hermes\s+Agent|Grok(?:\s+CLI)?)\b",
            re.IGNORECASE,
        ),
        "Assistant-coupled user instruction ('ask <Assistant>...')",
    ),
    (
        re.compile(
            r"\b(?:in|using|via|for)\s+(?:Claude\s+Code|Cursor\s+Composer|Cursor\s+Agent|GitHub\s+Copilot|Windsurf(?:\s+Cascade)?|Antigravity|Gemini\s+CLI|Codex\s+CLI|OpenCode|Qwen\s+Code|Kimi(?:\s+Code)?|Hermes\s+Agent|Grok(?:\s+CLI)?)\b",
            re.IGNORECASE,
        ),
        "Assistant/IDE-coupled workflow instruction",
    ),
    (
        re.compile(r"@[a-z0-9_-]*copilot-plugins\b", re.IGNORECASE),
        "Copilot-exclusive plugin reference (@copilot-plugins)",
    ),
]

PROPRIETARY_TOOL_PATTERNS = [
    (
        re.compile(r"\b(?:TodoWrite|AskUserQuestion|NotebookEdit|openSimpleBrowser)\b"),
        "Proprietary single-assistant tool name (prefer universal action description)",
    ),
    (
        re.compile(r"(?<!\w)(?:#codebase|@workspace)\b"),
        "IDE-specific context token (#codebase / @workspace)",
    ),
]

HOME_PATH_PATTERN = re.compile(r"(?:/Users/[a-zA-Z0-9._-]+/|/home/[a-zA-Z0-9._-]+/)")
FIRST_PERSON_PATTERN = re.compile(r"\b(I can|I will|I am|We can|We will|You should|You can)\b", re.IGNORECASE)
MD_LINK_PATTERN = re.compile(r"\]\(([^)#?\s]+)\)")


def is_executable_skill_script(fpath: Path, skill_dir: Path) -> bool:
    if not fpath.is_file() or fpath.name.startswith(".") or "__pycache__" in fpath.parts:
        return False
    if fpath.name.endswith(".d.ts") or ".test." in fpath.name or ".spec." in fpath.name:
        return False
    rel_parts = fpath.relative_to(skill_dir).parts
    if len(rel_parts) > 1 and rel_parts[0] in ("scripts", "tools", "bin") and fpath.suffix in EXECUTABLE_SCRIPT_EXTS:
        return True
    if fpath.suffix in (EXECUTABLE_SCRIPT_EXTS | {".ts"}):
        try:
            with open(fpath, "rb") as f:
                return f.read(2) == b"#!"
        except Exception:
            return False
    return False


def parse_frontmatter(content: str) -> Tuple[Dict[str, str], str, str, bool]:
    if not content.startswith("---"):
        return {}, "", content, False

    lines = content.splitlines()
    end_idx = None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            end_idx = i
            break

    if end_idx is None:
        return {}, "", content, False

    fm_lines = lines[1:end_idx]
    raw_fm = "\n".join(fm_lines)
    body = "\n".join(lines[end_idx + 1 :])
    fm: Dict[str, str] = {}

    current_key = None
    multiline_buf: List[str] = []
    in_multiline = False

    for line in fm_lines:
        if in_multiline:
            if line.startswith("  ") or line.startswith("\t") or line.strip() == "":
                multiline_buf.append(line.strip())
                continue
            else:
                if current_key:
                    fm[current_key] = " ".join(part for part in multiline_buf if part).strip()
                in_multiline = False
                multiline_buf = []

        if ":" in line and not line.startswith(" ") and not line.startswith("\t"):
            key, val = line.split(":", 1)
            key = key.strip()
            val = val.strip()
            if val in (">", "|", ">-", "|-"):
                current_key = key
                in_multiline = True
                multiline_buf = []
            else:
                fm[key] = val.strip("'\"")
                current_key = key

    if in_multiline and current_key:
        fm[current_key] = " ".join(part for part in multiline_buf if part).strip()

    return fm, raw_fm, body, True


def check_one_hop_references(skill_dir: Path, skill_md_content: str) -> List[str]:
    warnings: List[str] = []
    refs_dir = skill_dir / "references"
    if not refs_dir.is_dir():
        return warnings

    direct_refs: Set[Path] = set()
    for m in re.finditer(r"references/[a-zA-Z0-9._/-]+", skill_md_content):
        cand = (skill_dir / m.group(0)).resolve()
        direct_refs.add(cand)

    for ref_file in sorted(refs_dir.rglob("*.md")):
        try:
            ref_txt = ref_file.read_text(encoding="utf-8", errors="replace")
        except Exception:
            continue
        for target_str in MD_LINK_PATTERN.findall(ref_txt):
            if target_str.startswith(("http://", "https://", "mailto:", "#")):
                continue
            resolved = (ref_file.parent / target_str).resolve()
            if resolved.is_file() and str(resolved).startswith(str(refs_dir.resolve())):
                if resolved not in direct_refs:
                    rel_src = ref_file.relative_to(skill_dir).as_posix()
                    rel_dst = resolved.relative_to(skill_dir).as_posix()
                    warnings.append(
                        f"Multi-hop reference chain: '{rel_src}' links to '{rel_dst}' which is not directly referenced in SKILL.md (keep references 1-hop deep from SKILL.md)"
                    )
    return warnings


def audit_skill(
    skill_dir: Path,
    registry_resources: Dict[str, Any],
    catalog_text: str,
    strict_all: bool = False,
) -> Dict[str, Any]:
    skill_name = skill_dir.name
    skill_md = skill_dir / "SKILL.md"
    errors: List[str] = []
    warnings: List[str] = []

    reg_entry = registry_resources.get(skill_name, {})
    origin = reg_entry.get("origin", "user")
    enforce_user_standards = (origin == "user") or strict_all
    is_meta_skill = skill_name in META_GOVERNANCE_SKILLS

    if not skill_md.exists():
        return {
            "name": skill_name,
            "origin": origin,
            "path": str(skill_dir),
            "status": "ERROR",
            "errors": ["Missing mandatory SKILL.md file"],
            "warnings": [],
            "lines": 0,
        }

    # 1. Directory Structure Checks ('user' = strict Standard Directory Anatomy; 'remote' = preserve upstream)
    if enforce_user_standards:
        for item in sorted(skill_dir.iterdir(), key=lambda p: p.name):
            if item.name.startswith("."):
                continue
            if item.is_dir():
                if item.name not in ALLOWED_SKILL_DIRS:
                    errors.append(
                        f"Standard Directory Anatomy violation: non-standard root directory '{item.name}/' "
                        f"(allowed: scripts/, references/, assets/)"
                    )
            elif item.is_file():
                if item.name not in ALLOWED_ROOT_FILES:
                    errors.append(
                        f"Standard Directory Anatomy violation: loose root file '{item.name}' "
                        f"(move to scripts/, references/, or assets/)"
                    )
    else:
        # On 'remote' skills, preserve upstream layout intact; only surface vendor metadata dir as informational warning
        if (skill_dir / "agents" / "openai.yaml").exists():
            warnings.append("Upstream contains vendor metadata 'agents/openai.yaml' (kept intact for upstream sync)")

    # Check executable permissions & home paths on scripts (ALL skills)
    for fpath in sorted(skill_dir.rglob("*"), key=lambda p: p.as_posix()):
        if not fpath.is_file() or fpath.name.startswith(".") or "__pycache__" in fpath.parts:
            continue
        rel_s = fpath.relative_to(skill_dir).as_posix()
        if is_executable_skill_script(fpath, skill_dir):
            if not os.access(fpath, os.X_OK):
                errors.append(f"Script '{rel_s}' is not executable (run chmod +x or verify --fix)")
            script_text = fpath.read_text(encoding="utf-8", errors="replace")
            if HOME_PATH_PATTERN.search(script_text):
                errors.append(f"Script '{rel_s}' contains hardcoded local home path")

    content = skill_md.read_text(encoding="utf-8", errors="replace")
    total_lines = len(content.splitlines())
    fm, raw_fm, body, has_fm = parse_frontmatter(content)

    # 2. Open Standard Frontmatter Contract (ALL skills)
    if not has_fm:
        errors.append("Missing or malformed YAML frontmatter (must start and end with '---')")
    else:
        for key in fm:
            if key.lower() in FM_FORBIDDEN_KEYS:
                errors.append(f"Frontmatter Cross-Agent Neutrality violation: forbidden key '{key}: {fm[key]}'")
            if key.lower() == "tools":
                warnings.append(
                    f"Frontmatter uses IDE-specific 'tools:' key ('{fm[key]}'); prefer standard 'allowed-tools' or omit"
                )

        fm_name = fm.get("name", "")
        if not fm_name:
            errors.append("Frontmatter missing required 'name' field")
        else:
            if len(fm_name) > 64:
                errors.append(f"Frontmatter 'name' exceeds 64 chars ({len(fm_name)})")
            if not NAME_REGEX.match(fm_name):
                errors.append(f"Frontmatter 'name' ('{fm_name}') must be lowercase alphanumeric + hyphens only")
            if fm_name != skill_name:
                errors.append(f"Frontmatter 'name' ('{fm_name}') does not match directory name ('{skill_name}')")

        desc = fm.get("description", "")
        if not desc:
            errors.append("Frontmatter missing required non-empty 'description' field")
        else:
            if len(desc) > 1024:
                errors.append(f"Frontmatter 'description' exceeds 1024 chars ({len(desc)})")

            if not is_meta_skill:
                for pattern, label in MODEL_LOCK_PATTERNS + VENDOR_PATH_PATTERNS + ASSISTANT_COUPLING_PATTERNS:
                    m = pattern.search(desc)
                    if m:
                        errors.append(f"Frontmatter 'description' neutrality violation: {label} ('{m.group(0)}')")

            if enforce_user_standards:
                if FIRST_PERSON_PATTERN.search(desc):
                    warnings.append("Description uses 1st/2nd person phrasing; prefer 3rd person per agentskills.io")
                if not re.search(r"\b(use when|trigger|when the user|when asked)\b", desc, re.IGNORECASE):
                    warnings.append("Description lacks explicit activation trigger ('Use when...')")
                if not re.search(r"\b(do not use|don't use|not for|avoid using)\b", desc, re.IGNORECASE):
                    warnings.append("Description lacks negative trigger ('Do not use for...') to prevent false activations")

        compat = fm.get("compatibility", "")
        if compat and len(compat) > 500:
            errors.append(f"Frontmatter 'compatibility' exceeds 500 chars ({len(compat)})")

    # 3. Body Cross-Agent Neutrality Checks (ALL non-meta skills)
    if not is_meta_skill:
        for pattern, label in MODEL_LOCK_PATTERNS:
            m = pattern.search(body)
            if m:
                errors.append(f"Body Cross-Agent Neutrality violation: {label} ('{m.group(0)}')")

        for pattern, label in VENDOR_PATH_PATTERNS:
            m = pattern.search(body)
            if m:
                errors.append(f"Body Cross-Agent Neutrality violation: {label} ('{m.group(0)}')")

        for pattern, label in ASSISTANT_COUPLING_PATTERNS:
            m = pattern.search(body)
            if m:
                warnings.append(f"Body Assistant/Tool coupling: {label} ('{m.group(0)}')")

        for pattern, label in PROPRIETARY_TOOL_PATTERNS:
            m = pattern.search(body)
            if m:
                warnings.append(f"Body Proprietary IDE tool reference: {label} ('{m.group(0)}')")

    # 4. Security Hygiene (ALL skills)
    if HOME_PATH_PATTERN.search(content):
        errors.append("Hardcoded local user home path detected (/Users/... or /home/...)")

    # 5. Authoring Prose Budget & 1-Hop Reference Depth (ONLY 'user' skills or --strict-all)
    if enforce_user_standards:
        if total_lines > 500:
            warnings.append(f"SKILL.md has {total_lines} lines (> 500); consider offloading details to references/")
        warnings.extend(check_one_hop_references(skill_dir, content))

    # 6. Governance Registry & Catalog Parity (ALL skills)
    if registry_resources and skill_name not in registry_resources:
        warnings.append("Skill is not registered in .agents/registry.json (run agents-manager.py sync)")
    if catalog_text and f"`{skill_name}`" not in catalog_text:
        warnings.append("Skill is not documented in docs/agent-resources-catalog.md (AGENTS.md Rule 6)")

    status = "ERROR" if errors else ("WARN" if warnings else "PASS")
    return {
        "name": skill_name,
        "origin": origin,
        "path": str(skill_dir),
        "status": status,
        "errors": errors,
        "warnings": warnings,
        "lines": total_lines,
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Audit AI Agent Skills with Dual-Origin policy (remote=preserve upstream layout + neutrality; user=full anatomy + spec)."
    )
    parser.add_argument("skill", nargs="?", help="Optional specific skill name to audit.")
    parser.add_argument(
        "--strict-all",
        action="store_true",
        help="Enforce local 'user' anatomy & authoring heuristics on imported 'remote' skills as well.",
    )
    parser.add_argument("--json", action="store_true", help="Output structured JSON report.")
    args = parser.parse_args()

    repo_root = Path.cwd()
    skills_root = repo_root / ".agents" / "skills"
    if not skills_root.exists():
        print(f"Error: {skills_root} not found. Run from repository root.", file=sys.stderr)
        return 1

    registry_path = repo_root / ".agents" / "registry.json"
    registry_resources: Dict[str, Any] = {}
    if registry_path.exists():
        try:
            registry_resources = json.loads(registry_path.read_text(encoding="utf-8")).get("resources", {})
        except json.JSONDecodeError:
            pass

    catalog_path = repo_root / "docs" / "agent-resources-catalog.md"
    catalog_text = catalog_path.read_text(encoding="utf-8") if catalog_path.exists() else ""

    if args.skill:
        target_dir = skills_root / args.skill
        if not target_dir.is_dir():
            print(f"Error: Skill '{args.skill}' not found in {skills_root}", file=sys.stderr)
            return 1
        targets = [target_dir]
    else:
        targets = sorted(
            [d for d in skills_root.iterdir() if d.is_dir() and not d.name.startswith(".")],
            key=lambda p: p.name,
        )

    results = [audit_skill(t, registry_resources, catalog_text, strict_all=args.strict_all) for t in targets]

    if args.json:
        print(json.dumps({"total": len(results), "results": results}, indent=2))
    else:
        pass_count = sum(1 for r in results if r["status"] == "PASS")
        warn_count = sum(1 for r in results if r["status"] == "WARN")
        err_count = sum(1 for r in results if r["status"] == "ERROR")

        mode_label = "STRICT-ALL" if args.strict_all else "DUAL-ORIGIN (remote=upstream-layout+neutrality, user=canonical-anatomy+spec)"
        print(f"\n=== Agent Skills Audit Report [{mode_label}] ({len(results)} skill(s)) ===")
        for r in results:
            icon = "✅" if r["status"] == "PASS" else ("⚠️" if r["status"] == "WARN" else "❌")
            print(f"{icon} [{r['status']}] {r['name']} (origin: {r['origin']}, {r['lines']} lines)")
            for e in r["errors"]:
                print(f"    ❌ ERROR: {e}")
            for w in r["warnings"]:
                print(f"    ⚠️  WARN:  {w}")

        print(f"\nSummary: {pass_count} PASS | {warn_count} WARN | {err_count} ERROR")

    return 1 if any(r["status"] == "ERROR" for r in results) else 0


if __name__ == "__main__":
    sys.exit(main())
