"""
Repository conformance (`conform`), context auditing (`context audit`), and
safe `AGENTS.md` -> `PROJECT.md` migration (`migrate_agents_to_project`).
"""

import argparse
import json
import os
import posixpath
import re
import shutil
import subprocess
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional, Tuple

PROJECT_SECTIONS = [
    "1. Project",
    "2. Stack and template",
    "3. Structure",
    "4. Commands",
    "5. Tests",
    "6. Own rules",
    "7. Boundaries",
    "8. Decisions and links",
]

SECTION_KEYWORDS = (
    ("project", "overview"),
    ("stack", "template"),
    ("structure", "layout"),
    ("command", "build", "script"),
    ("test",),
    ("rule",),
    ("boundar", "always", "ask first", "never"),
    ("decision", "link", "adr"),
)

HUB_MARKERS = (
    "single source of truth (ssot)",
    "core-agents.md",
    "ai-frontend-core",
    "universal workspace customization directory",
    "core governance rules",
)

SECRET_PATTERNS = [
    re.compile(r"ghp_[A-Za-z0-9]{20,}"),
    re.compile(r"sk-[A-Za-z0-9]{20,}"),
    re.compile(r"AKIA[0-9A-Z]{16}"),
    re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
]

REQUIRED_TOPIC_HEADERS = ("status", "created", "tool", "promote-to")
NOTICE_MARKER = "<!-- conform-notice -->"
ALLOWED_ROOT_DOCS = {"README.md", "CHANGELOG.md", "LICENSE.md", "NOTICE.md", "AGENTS.md", "PROJECT.md", "CLAUDE.md", "GEMINI.md", "QWEN.md"}
LINK_INLINE = re.compile(r"(\]\()([^)\s#]*)([^)]*\))")
LINK_REF = re.compile(r"(?m)^(\[[^\]]+\]:[ \t]*)([^\s#]*)(.*)$")


def _clean_git_env() -> Dict[str, str]:
    return {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}


def _git(target: Path, *args: str, check: bool = False) -> subprocess.CompletedProcess:
    return subprocess.run(["git", *args], cwd=target, env=_clean_git_env(), capture_output=True, text=True, check=check)


def _is_git_repo(target: Path) -> bool:
    return (target / ".git").exists()


def _is_tracked(target: Path, rel_path: str) -> bool:
    if not _is_git_repo(target):
        return False
    return _git(target, "ls-files", "--error-unmatch", rel_path).returncode == 0


def _is_yes(answer: str) -> bool:
    return answer.strip().lower() in ("y", "yes")


def detect_active_worktrees(target: Path) -> List[str]:
    """Detect other active git worktrees or ORCA_* worktree environment variables."""
    warnings: List[str] = []
    for key in ("ORCA_WORKTREE", "ORCA_SESSION_ID", "ORCA_WORKSPACE"):
        if os.environ.get(key):
            warnings.append(f"Active Orca environment detected ({key}={os.environ[key]}).")
    if _is_git_repo(target):
        res = _git(target, "worktree", "list", "--porcelain")
        if res.returncode == 0:
            worktrees = [line for line in res.stdout.splitlines() if line.startswith("worktree ")]
            if len(worktrees) > 1:
                warnings.append(f"Multiple active git worktrees detected ({len(worktrees)}).")
    return warnings


def _other_worktree_roots(target: Path) -> List[Path]:
    """Worktrees checked out inside the target: their files are never read or rewritten."""
    if not _is_git_repo(target):
        return []
    res = _git(target, "worktree", "list", "--porcelain")
    if res.returncode != 0:
        return []
    current = target.resolve()
    roots: List[Path] = []
    for line in res.stdout.splitlines():
        if line.startswith("worktree "):
            path = Path(line[len("worktree "):]).resolve()
            if current in path.parents:
                roots.append(path)
    return roots


def _markdown_files(target: Path, other_roots: List[Path]) -> List[Path]:
    files: List[Path] = []
    for md_file in sorted(target.rglob("*.md")):
        parts = set(md_file.relative_to(target).parts)
        if parts & {".git", "archive", "node_modules"}:
            continue
        resolved_parents = md_file.resolve().parents
        if any(root in resolved_parents for root in other_roots):
            continue
        files.append(md_file)
    return files


def _parse_frontmatter(text: str) -> Dict[str, str]:
    if not text.startswith("---"):
        return {}
    end = text.find("\n---", 3)
    if end == -1:
        return {}
    block = text[3:end].strip()
    meta: Dict[str, str] = {}
    for line in block.splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            meta[k.strip().lower()] = v.strip()
    return meta


def _scan_secrets(text: str) -> List[str]:
    return [f"Potential secret matching {pat.pattern}" for pat in SECRET_PATTERNS if pat.search(text)]


def _scan_secrets_and_hub_ip(text: str) -> List[str]:
    findings = _scan_secrets(text)
    lower = text.lower()
    for marker in HUB_MARKERS:
        if marker in lower:
            findings.append(f"Potential private hub content ({marker})")
    return findings


def _is_local_link(path_part: str) -> bool:
    return bool(path_part) and not path_part.startswith(("/", "#", "mailto:", "<")) and "://" not in path_part


def _linked_targets(text: str) -> set:
    matches = list(LINK_INLINE.finditer(text)) + list(LINK_REF.finditer(text))
    return {posixpath.normpath(m.group(2)) for m in matches if _is_local_link(m.group(2))}


def _mentions_name(name: str, text: str) -> bool:
    return re.search(rf"(?<![\w\-]){re.escape(name)}(?![\w\-]|\.\w)", text) is not None


def _section_number(heading: str) -> int:
    """Return the PROJECT.md section (1-8) a heading belongs to, or 0 when none matches."""
    numbered = re.match(r"^##\s*([1-8])\.", heading)
    if numbered:
        return int(numbered.group(1))
    title = heading.lstrip("#").strip().lower()
    for number, keywords in enumerate(SECTION_KEYWORDS, start=1):
        if any(keyword in title for keyword in keywords):
            return number
    return 0


def _build_project_preview(raw: str) -> Tuple[str, List[str]]:
    """Map AGENTS.md H2 sections onto the eight PROJECT.md sections (R1, R4)."""
    bodies: Dict[int, List[str]] = {number: [] for number in range(1, len(PROJECT_SECTIONS) + 1)}
    conflicts: List[str] = []
    for chunk in re.split(r"(?m)^(?=## )", raw):
        stripped = chunk.strip()
        if not stripped or stripped.startswith("# AGENTS.md"):
            continue
        heading, _, body = stripped.partition("\n")
        matched_markers = [m for m in HUB_MARKERS if m in stripped.lower()]
        if matched_markers:
            conflicts.append(f"Skipped section '{heading}' containing hub marker(s): {', '.join(matched_markers)}")
            continue
        number = _section_number(heading)
        if number == 0:
            number = 6
            conflicts.append(f"Section '{heading}' matches no PROJECT.md section; placed under '6. Own rules' for review.")
        if body.strip():
            bodies[number].append(body.strip())

    parts = ["# PROJECT.md", ""]
    for number, title in enumerate(PROJECT_SECTIONS, start=1):
        content = "\n\n".join(bodies[number]) or "(Pending: no content migrated for this section.)"
        parts.extend([f"## {title}", "", content, ""])
    preview = "\n".join(parts).rstrip() + "\n"
    return preview, conflicts


def _project_preview(target: Path) -> Tuple[str, List[str]]:
    preview, conflicts = _build_project_preview((target / "AGENTS.md").read_text(encoding="utf-8"))
    if (target / "PROJECT.md").exists():
        conflicts.append("PROJECT.md already exists and would be overwritten.")
    return preview, conflicts


def migrate_agents_to_project(
    target: Path,
    *,
    approve: Optional[bool] = None,
    input_fn: Callable[[str], str] = input,
) -> Dict[str, Any]:
    """Safely migrate an existing AGENTS.md to PROJECT.md (Issue #75 / R4).

    Nothing is written, not even the backup, unless the migration is approved.
    """
    agents_md = target / "AGENTS.md"
    if not agents_md.exists():
        raise FileNotFoundError(f"No AGENTS.md found in {target}")

    raw = agents_md.read_text(encoding="utf-8")
    preview, conflicts = _project_preview(target)
    project_md = target / "PROJECT.md"
    backup_path = target / "AGENTS.md.bak"

    if approve is None:
        print("=== Migration Preview (AGENTS.md -> PROJECT.md) ===")
        print(preview)
        if conflicts:
            print("Conflicts:", "; ".join(conflicts))
        should_write = _is_yes(input_fn("Write PROJECT.md? [y/N]: "))
    else:
        should_write = approve

    if should_write:
        sec = _scan_secrets_and_hub_ip(preview)
        if sec and not _is_yes(input_fn(f"Security/hub-IP findings in PROJECT.md preview: {sec}. Continue? [y/N]: ")):
            should_write = False
            conflicts.append(f"Aborted writing PROJECT.md due to security/hub-IP findings: {sec}")

    backup_created = False
    if should_write:
        if not backup_path.exists():
            backup_path.write_text(raw, encoding="utf-8")
            backup_created = True
        project_md.write_text(preview, encoding="utf-8")

    return {
        "backup_path": backup_path,
        "backup_created": backup_created,
        "preview": preview,
        "conflicts": conflicts,
        "written": should_write,
    }


def audit_context(target: Path) -> Dict[str, Any]:
    """Audit local context and the AGENTS.md / docs/ areas without modifying any file (#76, #81)."""
    ctx_dir = target / ".agents" / "context"
    result: Dict[str, Any] = {
        "exists": ctx_dir.exists(),
        "missing_headers": [],
        "outside_index": [],
        "stale_active": [],
        "skipped": [],
        "secrets_or_hub_ip": [],
    }
    if ctx_dir.exists():
        _audit_context_dir(ctx_dir, result)
    _audit_agents_and_docs(target, result)
    return result


def _audit_context_dir(ctx_dir: Path, result: Dict[str, Any]) -> None:
    readme = ctx_dir / "README.md"
    readme_text = readme.read_text(encoding="utf-8") if readme.exists() else ""
    handoff = ctx_dir / "handoff.md"
    handoff_text = handoff.read_text(encoding="utf-8") if handoff.exists() else ""
    index_targets = _linked_targets(readme_text)

    now = time.time()
    now_dt = datetime.now(timezone.utc)
    reserved = {"README.md", "environment.md", "handoff.md"}

    for path in sorted(ctx_dir.rglob("*.md")):
        rel = path.relative_to(ctx_dir).as_posix()
        if path.name in reserved or rel.startswith("archive/") or rel.startswith("conform/"):
            continue

        text = path.read_text(encoding="utf-8", errors="replace")
        if text.startswith(NOTICE_MARKER):
            continue
        meta = _parse_frontmatter(text)

        # Skip rules (R5)
        mtime = path.stat().st_mtime
        if (now - mtime) < 24 * 3600:
            result["skipped"].append({"path": str(path), "skip_reason": "modified_within_24h"})
        elif meta.get("status", "").lower() == "active":
            result["skipped"].append({"path": str(path), "skip_reason": "status_active"})
        elif path.name in handoff_text or rel in handoff_text:
            result["skipped"].append({"path": str(path), "skip_reason": "cited_in_handoff"})

        missing = [h for h in REQUIRED_TOPIC_HEADERS if h not in meta]
        if missing:
            result["missing_headers"].append({"path": str(path), "missing": missing})

        if rel not in index_targets and not _mentions_name(path.name, readme_text):
            result["outside_index"].append(str(path))

        if meta.get("status", "").lower() == "active" and "created" in meta:
            try:
                created_dt = datetime.strptime(meta["created"], "%Y-%m-%d").replace(tzinfo=timezone.utc)
                if (now_dt - created_dt) > timedelta(days=30):
                    result["stale_active"].append(str(path))
            except ValueError:
                pass

        sec = _scan_secrets_and_hub_ip(text)
        if sec:
            result["secrets_or_hub_ip"].append({"path": str(path), "findings": sec})


def _audit_agents_and_docs(target: Path, result: Dict[str, Any]) -> None:
    agents_md = target / "AGENTS.md"
    if agents_md.exists():
        # AGENTS.md is generated from the hub rules, so only secrets are flagged there.
        sec = _scan_secrets(agents_md.read_text(encoding="utf-8", errors="replace"))
        if sec:
            result["secrets_or_hub_ip"].append({"path": str(agents_md), "findings": sec})
    docs_dir = target / "docs"
    if docs_dir.exists():
        for path in sorted(docs_dir.rglob("*.md")):
            sec = _scan_secrets_and_hub_ip(path.read_text(encoding="utf-8", errors="replace"))
            if sec:
                result["secrets_or_hub_ip"].append({"path": str(path), "findings": sec})


def _retarget_link(
    path_part: str,
    base: str,
    here: str,
    old_rel: str,
    new_rel: str,
    moved: bool,
) -> Optional[str]:
    """Return the new link text relative to the file that holds it, or None when it stays valid."""
    resolved = posixpath.normpath(posixpath.join(base, path_part))
    if resolved == old_rel:
        destination = new_rel
    elif moved:
        destination = resolved
    else:
        return None
    new_link = posixpath.relpath(destination, here)
    if path_part.startswith("./") and not new_link.startswith("../"):
        new_link = f"./{new_link}"
    return None if new_link == path_part else new_link


def _rewrite_markdown_links(
    target: Path,
    old_rel: str,
    new_rel: str,
    other_roots: List[Path],
) -> List[Dict[str, Any]]:
    """Rewrite local links to a moved file (AC4).

    A link is resolved from the directory of the file that contains it, so the
    replacement is written relative to that file. The moved file's own links are
    resolved from its old directory and written from its new one.
    """
    rewrites: List[Dict[str, Any]] = []
    for md_file in _markdown_files(target, other_roots):
        rel = md_file.relative_to(target).as_posix()
        moved = rel == new_rel
        here = posixpath.dirname(rel) or "."
        base = posixpath.dirname(old_rel if moved else rel)
        before = md_file.read_text(encoding="utf-8", errors="replace")
        replacements: List[Dict[str, str]] = []

        def _sub(match: re.Match) -> str:
            path_part = match.group(2)
            if not _is_local_link(path_part):
                return match.group(0)
            new_link = _retarget_link(path_part, base, here, old_rel, new_rel, moved)
            if new_link is None:
                return match.group(0)
            new_full = f"{match.group(1)}{new_link}{match.group(3)}"
            replacements.append({"old_text": match.group(0), "new_text": new_full})
            return new_full

        updated = LINK_REF.sub(_sub, LINK_INLINE.sub(_sub, before))
        if updated != before:
            md_file.write_text(updated, encoding="utf-8")
            rewrites.append({"file": rel, "before": before, "replacements": replacements})
    return rewrites


def _scan_local_links(target: Path, other_roots: List[Path]) -> List[Dict[str, Any]]:
    """Every local markdown link, with its target resolved from the repository root."""
    found: List[Dict[str, Any]] = []
    for md_file in _markdown_files(target, other_roots):
        rel = md_file.relative_to(target).as_posix()
        here = posixpath.dirname(rel) or "."
        text = md_file.read_text(encoding="utf-8", errors="replace")
        for match in list(LINK_INLINE.finditer(text)) + list(LINK_REF.finditer(text)):
            path_part = match.group(2)
            if not _is_local_link(path_part):
                continue
            resolved = posixpath.normpath(posixpath.join(here, path_part))
            found.append({
                "file": rel,
                "link": path_part,
                "target": resolved,
                "broken": not (target / resolved).exists(),
            })
    return found


def _write_undo_manifest(undo_path: Path, undo_data: Dict[str, Any]) -> None:
    undo_path.parent.mkdir(parents=True, exist_ok=True)
    undo_path.write_text(json.dumps(undo_data, indent=2) + "\n", encoding="utf-8")


def _build_proposals(target: Path, ctx_audit: Dict[str, Any], today: str, migrate_agents: bool) -> Tuple[List[Dict[str, Any]], List[str]]:
    proposals: List[Dict[str, Any]] = []
    notes: List[str] = [f"Skipped {item['path']}: {item['skip_reason']}" for item in ctx_audit["skipped"]]
    skipped_paths = {item["path"] for item in ctx_audit["skipped"]}
    handoff_path = target / ".agents" / "context" / "handoff.md"
    handoff_text = handoff_path.read_text(encoding="utf-8", errors="replace") if handoff_path.exists() else ""
    now = time.time()
    archive_dir = f".agents/context/archive/{today[:7]}"

    for item in sorted(target.iterdir()):
        if not (item.is_file() and item.suffix == ".md" and item.name not in ALLOWED_ROOT_DOCS):
            continue
        if (now - item.stat().st_mtime) < 24 * 3600:
            continue
        text = item.read_text(encoding="utf-8", errors="replace")
        if text.startswith(NOTICE_MARKER):
            continue
        if _parse_frontmatter(text).get("status", "").lower() == "active":
            continue
        if item.name in handoff_text:
            continue
        proposals.append({
            "area": "docs",
            "source": item.name,
            "destination": f"docs/{item.name.lower()}",
            "alternatives": [f"{archive_dir}/{item.name}"],
            "archive_copy": f"{archive_dir}/{item.name}",
            "tracked": _is_tracked(target, item.name),
        })

    for outside_str in ctx_audit.get("outside_index", []):
        if outside_str in skipped_paths:
            continue
        src_rel = Path(outside_str).relative_to(target).as_posix()
        dst_rel = f"{archive_dir}/{Path(outside_str).name}"
        proposals.append({
            "area": "context",
            "source": src_rel,
            "destination": dst_rel,
            "alternatives": [],
            "archive_copy": dst_rel,
            "tracked": _is_tracked(target, src_rel),
        })

    if (target / "AGENTS.md").exists() and (migrate_agents or not (target / "PROJECT.md").exists()):
        if (target / "PROJECT.md").exists():
            notes.append("AGENTS.md -> PROJECT.md not proposed: PROJECT.md already exists and is never overwritten.")
        else:
            proposals.append({
                "area": "agents-to-project",
                "source": "AGENTS.md",
                "destination": "PROJECT.md",
                "alternatives": [],
                "archive_copy": None,
                "tracked": _is_tracked(target, "AGENTS.md"),
            })
    return proposals, notes


def _render_report(today: str, worktree_warnings: List[str], proposals: List[Dict[str, Any]], notes: List[str]) -> str:
    lines = [f"# Conform Report ({today})", "", "## Worktree Warnings", ""]
    lines.extend([f"- {w}" for w in worktree_warnings] or ["- None"])
    lines.extend(["", "## Proposed Moves", ""])
    for p in proposals:
        alts = f" (alternatives: {', '.join(p['alternatives'])})" if p["alternatives"] else ""
        lines.append(f"- [{p['area']}] `{p['source']}` -> `{p['destination']}`{alts}")
    if not proposals:
        lines.append("- No misplaced files or pending migrations found.")
    lines.extend(["", "## Notes", ""])
    lines.extend([f"- {n}" for n in notes] or ["- None"])
    return "\n".join(lines) + "\n"


def _collect_approvals(
    target: Path,
    proposals: List[Dict[str, Any]],
    approved_files: Optional[List[str]],
    input_fn: Callable[[str], str],
) -> Tuple[List[Dict[str, Any]], List[str]]:
    """Ask for approval of every proposal before anything is written."""
    approved: List[Dict[str, Any]] = []
    conflicts: List[str] = []
    for p in proposals:
        if p["area"] == "agents-to-project":
            preview, preview_conflicts = _project_preview(target)
            print("=== Migration Preview (AGENTS.md -> PROJECT.md) ===")
            print(preview)
            if preview_conflicts:
                print("Conflicts:", "; ".join(preview_conflicts))
            if _is_yes(input_fn("Write PROJECT.md from AGENTS.md? [y/N]: ")):
                approved.append(p)
            continue

        src_rel, dst_rel = p["source"], p["destination"]
        if (target / dst_rel).exists():
            conflicts.append(f"Refused to overwrite existing destination: {dst_rel}")
            continue
        archive_copy = p.get("archive_copy")
        if archive_copy and archive_copy != dst_rel and (target / archive_copy).exists():
            conflicts.append(f"Refused to overwrite existing archive copy: {archive_copy}")
            continue

        pre_approved = bool(approved_files) and src_rel in approved_files
        if not pre_approved and not _is_yes(input_fn(f"Apply {p['area']}: {src_rel} -> {dst_rel}? [y/N]: ")):
            continue
        findings = _scan_secrets_and_hub_ip((target / src_rel).read_text(encoding="utf-8", errors="replace"))
        if findings and not _is_yes(input_fn(f"Security/hub-IP findings in {src_rel}: {findings}. Continue? [y/N]: ")):
            continue
        approved.append(p)
    return approved, conflicts


def _doctor_findings(target: Path) -> List[str]:
    from .doctor import check_agents_md_fingerprint, check_context_dir

    return [f"[{status}] {message}" for status, _, message in check_context_dir(target) + check_agents_md_fingerprint(target)]


def _commit_changes(target: Path, paths: List[str], message: str) -> bool:
    unique = list(dict.fromkeys(paths))
    if not unique:
        return False
    _git(target, "add", "--", *unique, check=True)
    if _git(target, "diff", "--cached", "--quiet").returncode == 0:
        return False
    _git(target, "commit", "-m", message, check=True)
    return True


def conform_repo(
    target: Path,
    *,
    execute: bool = False,
    approved_files: Optional[List[str]] = None,
    migrate_agents: bool = False,
    input_fn: Callable[[str], str] = input,
) -> Dict[str, Any]:
    """Analyze or execute repository conformance (Issues #81-#83 / R1-R7).

    Report mode writes only the report under .agents/context/conform/. Execute
    mode asks for approval of every proposal first and writes nothing unless
    something is approved.
    """
    worktree_warnings = detect_active_worktrees(target)
    for warning in worktree_warnings:
        print(f"[WARN] {warning}")
    if execute and worktree_warnings:
        if not _is_yes(input_fn("Active worktrees detected. Continue anyway? [y/N]: ")):
            return {
                "executed": False,
                "aborted_reason": "active_worktrees",
                "worktree_warnings": worktree_warnings,
                "proposals": [],
                "report_markdown": "",
                "context_audit": {},
            }

    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    conform_dir = target / ".agents" / "context" / "conform"
    report_path = conform_dir / f"report-{today}.md"
    undo_path = conform_dir / f"undo-{today}.json"
    branch_name = f"chore/conform-{today}"

    ctx_audit = audit_context(target)
    proposals, notes = _build_proposals(target, ctx_audit, today, migrate_agents)
    report_markdown = _render_report(today, worktree_warnings, proposals, notes)

    if not execute:
        conform_dir.mkdir(parents=True, exist_ok=True)
        report_path.write_text(report_markdown, encoding="utf-8")
        return {
            "executed": False,
            "report_path": str(report_path),
            "report_markdown": report_markdown,
            "proposals": proposals,
            "notes": notes,
            "worktree_warnings": worktree_warnings,
            "context_audit": ctx_audit,
        }

    if _is_git_repo(target):
        dirty_lines = [line for line in _git(target, "status", "--porcelain", "--untracked-files=no").stdout.splitlines() if line.strip()]
        if dirty_lines:
            print("[ERROR] Working tree is dirty. Commit or stash changes before running conform --execute:")
            for dl in dirty_lines:
                print(f"  {dl}")
            return {
                "executed": False,
                "aborted_reason": "dirty_working_tree",
                "dirty_paths": [dl[3:] if len(dl) > 3 else dl for dl in dirty_lines],
                "worktree_warnings": worktree_warnings,
                "proposals": proposals,
                "report_markdown": report_markdown,
                "context_audit": ctx_audit,
            }

    other_roots = _other_worktree_roots(target)
    pre_links = _scan_local_links(target, other_roots)
    approved, conflicts = _collect_approvals(target, proposals, approved_files, input_fn)
    if not approved:
        return {
            "executed": False,
            "aborted_reason": "nothing_approved",
            "conflicts": conflicts,
            "notes": notes,
            "proposals": proposals,
            "report_markdown": report_markdown,
            "worktree_warnings": worktree_warnings,
            "context_audit": ctx_audit,
        }

    conform_dir.mkdir(parents=True, exist_ok=True)
    report_path.write_text(report_markdown, encoding="utf-8")
    if _is_git_repo(target):
        branch_exists = _git(target, "rev-parse", "--verify", branch_name).returncode == 0
        checkout_args = ["checkout", branch_name] if branch_exists else ["checkout", "-b", branch_name]
        _git(target, *checkout_args, check=True)

    moves: List[Dict[str, str]] = []
    notices: List[str] = []
    link_rewrites: List[Dict[str, Any]] = []
    migrations: List[Dict[str, Any]] = []
    operations: List[Dict[str, Any]] = []
    undo_data: Dict[str, Any] = {
        "date": today,
        "branch": branch_name,
        "operations": operations,
        "moves": moves,
        "notices": notices,
        "link_rewrites": link_rewrites,
    }
    _write_undo_manifest(undo_path, undo_data)

    for p in approved:
        if p["area"] == "agents-to-project":
            mig_res = migrate_agents_to_project(target, approve=True, input_fn=input_fn)
            if mig_res["written"]:
                operations.append({
                    "op": "migration",
                    "created": "PROJECT.md",
                    "backup_created": mig_res["backup_created"],
                })
            migrations.append({
                "area": "agents-to-project",
                "written": mig_res["written"],
                "backup_created": mig_res["backup_created"],
                "conflicts": mig_res["conflicts"],
            })
            _write_undo_manifest(undo_path, undo_data)
            continue

        src_rel, dst_rel = p["source"], p["destination"]
        src_path, dst_path = target / src_rel, target / dst_rel
        dst_path.parent.mkdir(parents=True, exist_ok=True)
        if p["tracked"]:
            _git(target, "mv", src_rel, dst_rel, check=True)
            operations.append({"op": "move", "source": src_rel, "destination": dst_rel, "tracked": True, "archived_copy": None})
        else:
            archived = None
            archive_copy = target / p["archive_copy"]
            if archive_copy.resolve() != dst_path.resolve():
                archive_copy.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(src_path, archive_copy)
                archived = p["archive_copy"]
            shutil.move(str(src_path), str(dst_path))
            operations.append({"op": "move", "source": src_rel, "destination": dst_rel, "tracked": False, "archived_copy": archived})

        moves.append({"source": src_rel, "destination": dst_rel, "tracked": str(p["tracked"])})
        notice_link = posixpath.relpath(dst_rel, posixpath.dirname(src_rel) or ".")
        src_path.write_text(f"{NOTICE_MARKER}\nMoved to [{dst_rel}]({notice_link}).\n", encoding="utf-8")
        operations.append({"op": "notice", "path": src_rel})
        notices.append(src_rel)

        for rewrite in _rewrite_markdown_links(target, src_rel, dst_rel, other_roots):
            operations.append({"op": "rewrite", "file": rewrite["file"], "before": rewrite["before"]})
            link_rewrites.append({"file": rewrite["file"], "replacements": rewrite["replacements"]})
        _write_undo_manifest(undo_path, undo_data)

    reverse_moves = {m["destination"]: m["source"] for m in moves}
    pre_broken = {(d["file"], d["target"]) for d in pre_links if d["broken"]}
    broken_links = [
        {"file": d["file"], "link": d["link"]}
        for d in _scan_local_links(target, other_roots)
        if d["broken"]
        and (reverse_moves.get(d["file"], d["file"]), reverse_moves.get(d["target"], d["target"])) not in pre_broken
    ]
    for bl in broken_links:
        print(f"[ERROR] Broken link in {bl['file']}: {bl['link']}")

    committed = False
    if _is_git_repo(target) and (moves or migrations) and not broken_links:
        paths: List[str] = []
        for m in moves:
            paths.extend([m["destination"], m["source"]])
        paths.extend(lr["file"] for lr in link_rewrites)
        for mig in migrations:
            if mig["written"]:
                paths.append("PROJECT.md")
            if mig["backup_created"]:
                paths.append("AGENTS.md.bak")
        paths.extend([report_path.relative_to(target).as_posix(), undo_path.relative_to(target).as_posix()])
        committed = _commit_changes(target, paths, f"chore(conform): apply governance conformance ({today})")

    return {
        "executed": True,
        "branch": branch_name,
        "committed": committed,
        "report_path": str(report_path),
        "undo_manifest": str(undo_path),
        "moves": moves,
        "migrations": migrations,
        "conflicts": conflicts,
        "broken_links": broken_links,
        "doctor_findings": _doctor_findings(target),
        "worktree_warnings": worktree_warnings,
    }


def undo_conform(target: Path, manifest_path: Path) -> None:
    """Undo an executed conform run by replaying its operations in reverse (AC2)."""
    data = json.loads(manifest_path.read_text(encoding="utf-8"))
    if "operations" not in data:
        raise ValueError(f"{manifest_path} has no operations list and cannot be undone safely.")
    for op in reversed(data["operations"]):
        kind = op["op"]
        if kind == "rewrite":
            (target / op["file"]).write_text(op["before"], encoding="utf-8")
        elif kind == "notice":
            notice = target / op["path"]
            if notice.exists():
                notice.unlink()
        elif kind == "move":
            if op.get("archived_copy") and (target / op["archived_copy"]).exists():
                (target / op["archived_copy"]).unlink()
            (target / op["source"]).parent.mkdir(parents=True, exist_ok=True)
            if op.get("tracked"):
                _git(target, "mv", op["destination"], op["source"], check=True)
            else:
                shutil.move(str(target / op["destination"]), str(target / op["source"]))
        elif kind == "migration":
            created = target / op["created"]
            if created.exists():
                created.unlink()
            if op.get("backup_created") and (target / "AGENTS.md.bak").exists():
                (target / "AGENTS.md.bak").unlink()


def cmd_conform(args: argparse.Namespace) -> None:
    target = Path(args.target or os.getcwd()).resolve()
    if getattr(args, "undo", None):
        undo_conform(target, Path(args.undo).resolve())
        print(f"Undid conform from {args.undo}")
        return
    res = conform_repo(
        target,
        execute=bool(getattr(args, "execute", False)),
        migrate_agents=bool(getattr(args, "migrate_agents", False)),
    )
    print(json.dumps(res, indent=2, default=str))
    if res.get("broken_links"):
        sys.exit(1)


def cmd_context(args: argparse.Namespace) -> None:
    target = Path(args.target or os.getcwd()).resolve()
    res = audit_context(target)
    print(json.dumps(res, indent=2, default=str))
