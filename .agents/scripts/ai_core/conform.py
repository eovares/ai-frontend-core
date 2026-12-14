"""
Repository conformance (`conform`), context auditing (`context audit`), and
safe `AGENTS.md` -> `PROJECT.md` migration (`migrate_agents_to_project`).
"""

import argparse
import json
import os
import re
import shutil
import subprocess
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


def _clean_git_env() -> Dict[str, str]:
    return {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}


def _is_git_repo(target: Path) -> bool:
    return (target / ".git").exists()


def _is_tracked(target: Path, rel_path: str) -> bool:
    if not _is_git_repo(target):
        return False
    res = subprocess.run(
        ["git", "ls-files", "--error-unmatch", rel_path],
        cwd=target,
        env=_clean_git_env(),
        capture_output=True,
        text=True,
    )
    return res.returncode == 0


def detect_active_worktrees(target: Path) -> List[str]:
    """Detect other active git worktrees or ORCA_* worktree environment variables."""
    warnings: List[str] = []
    for key in ("ORCA_WORKTREE", "ORCA_SESSION_ID", "ORCA_WORKSPACE"):
        if os.environ.get(key):
            warnings.append(f"Active Orca environment detected ({key}={os.environ[key]}).")
    if _is_git_repo(target):
        res = subprocess.run(
            ["git", "worktree", "list", "--porcelain"],
            cwd=target,
            env=_clean_git_env(),
            capture_output=True,
            text=True,
        )
        if res.returncode == 0:
            worktrees = [line for line in res.stdout.splitlines() if line.startswith("worktree ")]
            if len(worktrees) > 1:
                warnings.append(f"Multiple active git worktrees detected ({len(worktrees)}).")
    return warnings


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


def _scan_secrets_and_hub_ip(text: str) -> List[str]:
    findings: List[str] = []
    for pat in SECRET_PATTERNS:
        if pat.search(text):
            findings.append(f"Potential secret matching {pat.pattern}")
    lower = text.lower()
    for marker in HUB_MARKERS:
        if marker in lower:
            findings.append(f"Potential private hub content ({marker})")
    return findings


def migrate_agents_to_project(
    target: Path,
    *,
    approve: Optional[bool] = None,
    input_fn: Callable[[str], str] = input,
) -> Dict[str, Any]:
    """Safely migrate an existing AGENTS.md to PROJECT.md (Issue #75 / R4)."""
    agents_md = target / "AGENTS.md"
    if not agents_md.exists():
        raise FileNotFoundError(f"No AGENTS.md found in {target}")

    raw = agents_md.read_text(encoding="utf-8")
    backup_path = target / "AGENTS.md.bak"
    if not backup_path.exists():
        backup_path.write_text(raw, encoding="utf-8")

    # Separate project content from hub/template content by splitting on H2 headings
    sections = re.split(r"(?m)^(?=## )", raw)
    project_chunks: List[str] = []
    conflicts: List[str] = []
    for chunk in sections:
        stripped = chunk.strip()
        if not stripped or stripped.startswith("# AGENTS.md"):
            continue
        matched_markers = [m for m in HUB_MARKERS if m in stripped.lower()]
        if matched_markers:
            heading = stripped.splitlines()[0]
            conflicts.append(f"Skipped section '{heading}' containing hub marker(s): {', '.join(matched_markers)}")
            continue
        project_chunks.append(stripped)

    preview = "# PROJECT.md\n\n" + ("\n\n".join(project_chunks) if project_chunks else "## 1. Project\n\n(Migrated from AGENTS.md)\n")
    if not preview.endswith("\n"):
        preview += "\n"

    project_md = target / "PROJECT.md"
    if project_md.exists():
        conflicts.append("PROJECT.md already exists and would be overwritten.")

    if approve is None:
        print("=== Migration Preview (AGENTS.md -> PROJECT.md) ===")
        print(preview)
        if conflicts:
            print("Conflicts:", "; ".join(conflicts))
        ans = input_fn("Write PROJECT.md? [y/N]: ").strip().lower()
        should_write = ans in ("y", "yes")
    else:
        should_write = approve

    if should_write:
        sec = _scan_secrets_and_hub_ip(preview)
        if sec:
            ans = input_fn(f"Security/hub-IP findings in PROJECT.md preview: {sec}. Continue? [y/N]: ").strip().lower()
            if ans not in ("y", "yes"):
                should_write = False
                conflicts.append(f"Aborted writing PROJECT.md due to security/hub-IP findings: {sec}")

    if should_write:
        project_md.write_text(preview, encoding="utf-8")

    return {
        "backup_path": backup_path,
        "preview": preview,
        "conflicts": conflicts,
        "written": should_write,
    }


def audit_context(target: Path) -> Dict[str, Any]:
    """Audit .agents/context/ without modifying any files (Issue #76 & #81)."""
    ctx_dir = target / ".agents" / "context"
    result: Dict[str, Any] = {
        "exists": ctx_dir.exists(),
        "missing_headers": [],
        "outside_index": [],
        "stale_active": [],
        "skipped": [],
        "secrets_or_hub_ip": [],
    }
    if not ctx_dir.exists():
        return result

    readme = ctx_dir / "README.md"
    readme_text = readme.read_text(encoding="utf-8") if readme.exists() else ""
    handoff = ctx_dir / "handoff.md"
    handoff_text = handoff.read_text(encoding="utf-8") if handoff.exists() else ""

    now = time.time()
    now_dt = datetime.now(timezone.utc)
    reserved = {"README.md", "environment.md", "handoff.md"}

    for path in sorted(ctx_dir.rglob("*.md")):
        rel = path.relative_to(ctx_dir).as_posix()
        if path.name in reserved or rel.startswith("archive/") or rel.startswith("conform/"):
            continue

        text = path.read_text(encoding="utf-8", errors="replace")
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

        if path.name not in readme_text and rel not in readme_text:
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

    return result


def _rewrite_markdown_links(target: Path, old_rel: str, new_rel: str) -> List[Dict[str, str]]:
    """Rewrite markdown links pointing to old_rel (including anchors, ../, and reference-style)."""
    rewrites: List[Dict[str, str]] = []
    old_name = Path(old_rel).name
    escaped_rel = re.escape(old_rel)
    escaped_name = re.escape(old_name)
    # Match inline links ](...) and reference-style links ]: ...
    if old_rel != old_name:
        path_alt = f"(?:\\.\\/|\\.\\.\\/)*(?:{escaped_rel}|{escaped_name})"
    else:
        path_alt = f"(?:\\.\\/|\\.\\.\\/)*{escaped_rel}"

    inline_pat = re.compile(rf"(\]\()({path_alt})((?:#[^)\s]*)?\))")
    ref_pat = re.compile(rf"(?m)^(\[[^\]]+\]:\s*)({path_alt})((?:#\S*)?)$")

    for md_file in target.rglob("*.md"):
        if ".git" in md_file.parts or "archive" in md_file.parts or "node_modules" in md_file.parts:
            continue
        if md_file.relative_to(target).as_posix() in (old_rel, new_rel):
            continue
        content = md_file.read_text(encoding="utf-8", errors="replace")
        file_replacements: List[Dict[str, str]] = []

        def _replace_inline(m: re.Match) -> str:
            old_full = m.group(0)
            new_full = f"{m.group(1)}{new_rel}{m.group(3)}"
            if old_full != new_full:
                file_replacements.append({"old_text": old_full, "new_text": new_full})
            return new_full

        def _replace_ref(m: re.Match) -> str:
            old_full = m.group(0)
            new_full = f"{m.group(1)}{new_rel}{m.group(3)}"
            if old_full != new_full:
                file_replacements.append({"old_text": old_full, "new_text": new_full})
            return new_full

        updated = inline_pat.sub(_replace_inline, content)
        updated = ref_pat.sub(_replace_ref, updated)
        if updated != content:
            md_file.write_text(updated, encoding="utf-8")
            rewrites.append({
                "file": md_file.relative_to(target).as_posix(),
                "old_rel": old_rel,
                "new_rel": new_rel,
                "replacements": file_replacements,
            })
    return rewrites


def _check_broken_links(target: Path) -> List[Dict[str, str]]:
    """Check for broken relative markdown links across the repository (AC4)."""
    broken: List[Dict[str, str]] = []
    link_pat = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
    for md_file in target.rglob("*.md"):
        if ".git" in md_file.parts or "archive" in md_file.parts or "node_modules" in md_file.parts:
            continue
        content = md_file.read_text(encoding="utf-8", errors="replace")
        for m in link_pat.finditer(content):
            raw_link = m.group(1).strip()
            if not raw_link or raw_link.startswith(("http://", "https://", "mailto:", "#")):
                continue
            link_path = raw_link.split("#", 1)[0]
            if not link_path:
                continue
            resolved = (md_file.parent / link_path).resolve()
            if not resolved.exists():
                broken.append({
                    "file": md_file.relative_to(target).as_posix(),
                    "link": raw_link,
                })
    return broken


def _write_undo_manifest(undo_path: Path, undo_data: Dict[str, Any]) -> None:
    undo_path.parent.mkdir(parents=True, exist_ok=True)
    undo_path.write_text(json.dumps(undo_data, indent=2) + "\n", encoding="utf-8")


def conform_repo(
    target: Path,
    *,
    execute: bool = False,
    approve_all: bool = False,
    approved_files: Optional[List[str]] = None,
    migrate_agents: bool = False,
    input_fn: Callable[[str], str] = input,
) -> Dict[str, Any]:
    """Analyze or execute repository conformance (Issues #81-#83 / R1-R7)."""
    worktree_warnings = detect_active_worktrees(target)
    if worktree_warnings:
        for w in worktree_warnings:
            print(f"[WARN] {w}")
        if execute and not approve_all:
            ans = input_fn("Active worktrees detected. Continue anyway? [y/N]: ").strip().lower()
            if ans not in ("y", "yes"):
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

    ctx_audit = audit_context(target)
    skipped_paths = {item["path"] for item in ctx_audit["skipped"]}
    handoff_path = target / ".agents" / "context" / "handoff.md"
    handoff_text = handoff_path.read_text(encoding="utf-8", errors="replace") if handoff_path.exists() else ""
    now = time.time()

    proposals: List[Dict[str, Any]] = []
    allowed_root = {"README.md", "CHANGELOG.md", "LICENSE.md", "NOTICE.md", "AGENTS.md", "PROJECT.md", "CLAUDE.md", "GEMINI.md", "QWEN.md"}
    for item in sorted(target.iterdir()):
        if item.is_file() and item.suffix == ".md" and item.name not in allowed_root:
            if (now - item.stat().st_mtime) < 24 * 3600:
                continue
            meta = _parse_frontmatter(item.read_text(encoding="utf-8", errors="replace"))
            if meta.get("status", "").lower() == "active":
                continue
            if item.name in handoff_text:
                continue
            dest = f"docs/{item.name.lower()}"
            proposals.append({
                "area": "docs",
                "source": item.name,
                "destination": dest,
                "alternatives": [f".agents/context/archive/{today[:7]}/{item.name}"],
                "tracked": _is_tracked(target, item.name),
            })

    # Context migration proposals: archive non-skipped context files that are outside index
    for outside_str in ctx_audit.get("outside_index", []):
        if outside_str in skipped_paths:
            continue
        outside_path = Path(outside_str)
        src_rel = outside_path.relative_to(target).as_posix()
        dst_rel = f".agents/context/archive/{today[:7]}/{outside_path.name}"
        proposals.append({
            "area": "context",
            "source": src_rel,
            "destination": dst_rel,
            "alternatives": [],
            "tracked": _is_tracked(target, src_rel),
        })

    should_propose_agents = (target / "AGENTS.md").exists() and (migrate_agents or not (target / "PROJECT.md").exists())
    if should_propose_agents:
        proposals.append({
            "area": "agents-to-project",
            "source": "AGENTS.md",
            "destination": "PROJECT.md",
            "alternatives": [],
            "tracked": _is_tracked(target, "AGENTS.md"),
        })

    report_lines = [f"# Conform Report ({today})", "", "## Worktree Warnings", ""]
    report_lines.extend([f"- {w}" for w in worktree_warnings] or ["- None"])
    report_lines.extend(["", "## Proposed Moves", ""])
    for p in proposals:
        alts = f" (alternatives: {', '.join(p['alternatives'])})" if p["alternatives"] else ""
        report_lines.append(f"- [{p['area']}] `{p['source']}` -> `{p['destination']}`{alts}")
    if not proposals:
        report_lines.append("- No misplaced files or pending migrations found.")
    report_markdown = "\n".join(report_lines) + "\n"

    # AC1 wins: report mode (execute=False) changes nothing on disk.
    if not execute:
        return {
            "executed": False,
            "report_markdown": report_markdown,
            "proposals": proposals,
            "worktree_warnings": worktree_warnings,
            "context_audit": ctx_audit,
        }

    if _is_git_repo(target):
        status_res = subprocess.run(
            ["git", "status", "--porcelain", "--untracked-files=no"],
            cwd=target,
            env=_clean_git_env(),
            capture_output=True,
            text=True,
        )
        dirty_lines = [line for line in status_res.stdout.splitlines() if line.strip()]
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

    pre_existing_broken = {
        (bl["file"], bl["link"]) for bl in _check_broken_links(target)
    }

    conform_dir.mkdir(parents=True, exist_ok=True)
    report_path.write_text(report_markdown, encoding="utf-8")

    branch_name = f"chore/conform-{today}"
    if _is_git_repo(target):
        exists_res = subprocess.run(
            ["git", "rev-parse", "--verify", branch_name],
            cwd=target,
            env=_clean_git_env(),
            capture_output=True,
        )
        checkout_cmd = ["git", "checkout", branch_name] if exists_res.returncode == 0 else ["git", "checkout", "-b", branch_name]
        subprocess.run(
            checkout_cmd,
            cwd=target,
            env=_clean_git_env(),
            check=True,
            capture_output=True,
        )

    moves: List[Dict[str, str]] = []
    link_rewrites: List[Dict[str, Any]] = []
    notices: List[str] = []
    conflicts: List[str] = []
    migrations: List[Dict[str, Any]] = []

    undo_path = conform_dir / f"undo-{today}.json"
    undo_data: Dict[str, Any] = {
        "date": today,
        "branch": branch_name,
        "moves": moves,
        "notices": notices,
        "link_rewrites": link_rewrites,
    }
    _write_undo_manifest(undo_path, undo_data)

    for p in proposals:
        src_rel = p["source"]
        dst_rel = p["destination"]
        if not approve_all and (not approved_files or src_rel not in approved_files):
            ans = input_fn(f"Apply {p['area']}: {src_rel} -> {dst_rel}? [y/N]: ").strip().lower()
            if ans not in ("y", "yes"):
                continue

        if p["area"] == "agents-to-project":
            mig_res = migrate_agents_to_project(target, approve=True, input_fn=input_fn)
            migrations.append({
                "area": "agents-to-project",
                "written": mig_res["written"],
                "conflicts": mig_res["conflicts"],
            })
            continue

        src_path = target / src_rel
        dst_path = target / dst_rel

        # Blocker 1: never overwrite an existing destination file (R4 / AC3)
        if dst_path.exists() and src_path.resolve() != dst_path.resolve():
            conflicts.append(f"Refused to overwrite existing destination: {dst_rel}")
            continue

        dst_path.parent.mkdir(parents=True, exist_ok=True)

        # Blocker 2: secret / hub-IP check before versioning (R7) — never bypassed by -y/--yes
        text = src_path.read_text(encoding="utf-8", errors="replace")
        sec = _scan_secrets_and_hub_ip(text)
        if sec:
            ans = input_fn(f"Security/hub-IP findings in {src_rel}: {sec}. Continue? [y/N]: ").strip().lower()
            if ans not in ("y", "yes"):
                continue

        if p["tracked"]:
            subprocess.run(
                ["git", "mv", src_rel, dst_rel],
                cwd=target,
                env=_clean_git_env(),
                check=True,
                capture_output=True,
            )
        else:
            archive_copy = target / ".agents" / "context" / "archive" / today[:7] / src_path.name
            if src_path.resolve() != archive_copy.resolve():
                archive_copy.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(src_path, archive_copy)
            shutil.move(str(src_path), str(dst_path))

        # Leave notice at old path (R3) for docs moves
        if p["area"] == "docs":
            src_path.write_text(f"Moved to [{dst_rel}](./{dst_rel}).\n", encoding="utf-8")
            notices.append(src_rel)

        moves.append({"source": src_rel, "destination": dst_rel, "tracked": str(p["tracked"])})
        link_rewrites.extend(_rewrite_markdown_links(target, src_rel, dst_rel))
        _write_undo_manifest(undo_path, undo_data)

    all_broken_links = _check_broken_links(target)
    broken_links = [
        bl for bl in all_broken_links
        if (bl["file"], bl["link"]) not in pre_existing_broken
    ]
    if broken_links:
        for bl in broken_links:
            print(f"[ERROR] Broken link in {bl['file']}: {bl['link']}")

    committed = False
    if _is_git_repo(target) and (moves or migrations) and not broken_links:
        touched_paths: List[str] = []
        for m in moves:
            if m["destination"] not in touched_paths:
                touched_paths.append(m["destination"])
            if m["source"] not in touched_paths:
                if m.get("tracked") == "True" or (target / m["source"]).exists():
                    touched_paths.append(m["source"])
        for lr in link_rewrites:
            if lr["file"] not in touched_paths:
                touched_paths.append(lr["file"])
        for mig in migrations:
            if mig.get("written") and "PROJECT.md" not in touched_paths:
                touched_paths.append("PROJECT.md")
        for extra in (report_path.relative_to(target).as_posix(), undo_path.relative_to(target).as_posix()):
            if extra not in touched_paths:
                touched_paths.append(extra)

        if touched_paths:
            subprocess.run(
                ["git", "add", "--", *touched_paths],
                cwd=target,
                env=_clean_git_env(),
                check=True,
                capture_output=True,
            )
            diff_res = subprocess.run(
                ["git", "diff", "--cached", "--quiet"],
                cwd=target,
                env=_clean_git_env(),
                capture_output=True,
            )
            if diff_res.returncode != 0:
                subprocess.run(
                    ["git", "commit", "-m", f"chore(conform): apply governance conformance ({today})"],
                    cwd=target,
                    env=_clean_git_env(),
                    check=True,
                    capture_output=True,
                )
                committed = True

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
        "worktree_warnings": worktree_warnings,
    }


def undo_conform(target: Path, manifest_path: Path) -> None:
    """Undo an executed conform run from its manifest (AC2)."""
    data = json.loads(manifest_path.read_text(encoding="utf-8"))
    for rw in data.get("link_rewrites", []):
        f = target / rw["file"]
        if f.exists():
            txt = f.read_text(encoding="utf-8")
            replacements = rw.get("replacements")
            if replacements:
                for rep in replacements:
                    txt = txt.replace(rep["new_text"], rep["old_text"])
            else:
                txt = txt.replace(rw["new_rel"], rw["old_rel"])
            f.write_text(txt, encoding="utf-8")
    for notice_rel in data.get("notices", []):
        p = target / notice_rel
        if p.exists():
            p.unlink()
    for mv in reversed(data.get("moves", [])):
        dst = target / mv["destination"]
        src = target / mv["source"]
        if dst.exists():
            src.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(dst), str(src))


def cmd_conform(args: argparse.Namespace) -> None:
    target = Path(args.target or os.getcwd()).resolve()
    if getattr(args, "undo", None):
        undo_conform(target, Path(args.undo).resolve())
        print(f"Undid conform from {args.undo}")
        return
    res = conform_repo(
        target,
        execute=bool(getattr(args, "execute", False)),
        approve_all=bool(getattr(args, "yes", False)),
        migrate_agents=bool(getattr(args, "migrate_agents", False)),
    )
    print(json.dumps(res, indent=2, default=str))


def cmd_context(args: argparse.Namespace) -> None:
    target = Path(args.target or os.getcwd()).resolve()
    res = audit_context(target)
    print(json.dumps(res, indent=2, default=str))
