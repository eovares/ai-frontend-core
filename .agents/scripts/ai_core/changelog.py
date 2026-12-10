"""
Automated Keep a Changelog 1.1.0 management (`show`, `add`, `sync`, `release`)
with Conventional Commit parsing and SemVer `.agents/core.json` bumping.
"""

import argparse
import datetime
import json
import re
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from .config import CORE_MANIFEST_FILE, WORKSPACE_ROOT, _run_git

CHANGELOG_FILE = WORKSPACE_ROOT / "CHANGELOG.md"
CHANGELOG_SECTIONS = ("Added", "Changed", "Deprecated", "Removed", "Fixed", "Security")
SECTION_ALIASES: Dict[str, str] = {
    "added": "Added",
    "add": "Added",
    "feat": "Added",
    "changed": "Changed",
    "change": "Changed",
    "deprecated": "Deprecated",
    "deprecate": "Deprecated",
    "removed": "Removed",
    "remove": "Removed",
    "fixed": "Fixed",
    "fix": "Fixed",
    "security": "Security",
    "sec": "Security",
}
COMMIT_TYPE_TO_SECTION: Dict[str, str] = {
    "feat": "Added",
    "fix": "Fixed",
    "security": "Security",
    "sec": "Security",
    "remove": "Removed",
    "drop": "Removed",
    "deprecate": "Deprecated",
    "refactor": "Changed",
    "perf": "Changed",
    "docs": "Changed",
    "chore": "Changed",
    "ci": "Changed",
    "build": "Changed",
    "test": "Changed",
    "style": "Changed",
}
CONVENTIONAL_COMMIT_RE = re.compile(
    r"^(?P<type>[a-zA-Z]+)(?:\((?P<scope>[^)]+)\))?(?P<breaking>!)?:\s*(?P<desc>.+)$"
)
SEMVER_SIMPLE_RE = re.compile(r"^\d+\.\d+\.\d+([-.][a-zA-Z0-9.]+)?$")

DEFAULT_CHANGELOG_HEADER = (
    "# Changelog\n\n"
    "All notable changes to this project will be documented in this file.\n\n"
    "The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),\n"
    "and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).\n\n"
    "## [Unreleased]\n"
)


def parse_conventional_commit(subject: str) -> Optional[Dict[str, Any]]:
    """Parses a Conventional Commit subject into Keep a Changelog metadata."""
    match = CONVENTIONAL_COMMIT_RE.match(subject.strip())
    if not match:
        return None
    ctype = match.group("type").lower()
    section = COMMIT_TYPE_TO_SECTION.get(ctype)
    if not section:
        return None
    return {
        "type": ctype,
        "scope": match.group("scope").strip() if match.group("scope") else None,
        "breaking": bool(match.group("breaking")),
        "description": match.group("desc").strip(),
        "section": section,
    }


def _split_unreleased_block(content: str) -> Tuple[str, str, str]:
    """Splits CHANGELOG.md into (before_incl_unreleased_header, unreleased_body, rest_from_next_h2)."""
    unrel_re = re.compile(r"^##\s+\[Unreleased\][^\n]*\n?", re.MULTILINE | re.IGNORECASE)
    match = unrel_re.search(content)
    next_h2_re = re.compile(r"^##\s+", re.MULTILINE)

    if not match:
        first_h2 = next_h2_re.search(content)
        if first_h2:
            idx = first_h2.start()
            prefix = content[:idx].rstrip("\n")
            sep = "\n\n" if prefix else ""
            content = f"{prefix}{sep}## [Unreleased]\n\n{content[idx:]}"
        else:
            base = content.rstrip("\n")
            sep = "\n\n" if base else ""
            content = f"{base}{sep}## [Unreleased]\n"
        match = unrel_re.search(content)
        assert match is not None

    before = content[: match.end()]
    if not before.endswith("\n"):
        before += "\n"

    tail = content[match.end() :]
    next_h2 = next_h2_re.search(tail)
    if next_h2:
        unreleased_body = tail[: next_h2.start()]
        rest = tail[next_h2.start() :]
    else:
        unreleased_body = tail
        rest = ""
    return before, unreleased_body, rest


def _parse_sections(body: str) -> Dict[str, List[str]]:
    """Parses `### <Section>` headings and list bullets inside `[Unreleased]`."""
    sections: Dict[str, List[str]] = {}
    current_section: Optional[str] = None

    for raw_line in body.splitlines():
        line = raw_line.strip()
        if not line:
            continue
        if line.startswith("### "):
            sec_raw = line[4:].strip()
            sec_name = SECTION_ALIASES.get(sec_raw.lower(), sec_raw)
            sections.setdefault(sec_name, [])
            current_section = sec_name
        elif line.startswith("- ") or line.startswith("* "):
            target_sec = current_section or "Changed"
            sections.setdefault(target_sec, [])
            sections[target_sec].append(f"- {line[2:].strip()}")
        elif sections.get(current_section or "Changed"):
            sections[current_section or "Changed"][-1] += f"\n  {line}"
    return sections


def _render_sections(sections: Dict[str, List[str]]) -> str:
    """Renders non-empty sections in Keep a Changelog canonical order."""
    blocks: List[str] = []
    seen = set()
    for sec in CHANGELOG_SECTIONS:
        items = sections.get(sec, [])
        if items:
            blocks.append(f"### {sec}\n" + "\n".join(items))
        seen.add(sec)

    for sec in sorted(sections.keys()):
        if sec in seen:
            continue
        items = sections[sec]
        if items:
            blocks.append(f"### {sec}\n" + "\n".join(items))
    return "\n\n".join(blocks)


def _write_unreleased(changelog_path: Path, before: str, rendered_body: str, rest: str) -> None:
    parts = [before]
    if rendered_body:
        parts.append("\n" + rendered_body + "\n")
        if rest:
            parts.append("\n" + rest.lstrip("\n"))
    else:
        if rest:
            parts.append("\n" + rest.lstrip("\n"))
    final_text = "".join(parts)
    if not final_text.endswith("\n"):
        final_text += "\n"
    changelog_path.write_text(final_text, encoding="utf-8")


def add_changelog_entry(
    changelog_path: Path,
    section: str,
    message: str,
    scope: Optional[str] = None,
) -> bool:
    """Adds a deduplicated bullet under `## [Unreleased]` in `changelog_path`."""
    canonical_section = SECTION_ALIASES.get(section.strip().lower())
    if not canonical_section:
        valid = ", ".join(CHANGELOG_SECTIONS)
        raise ValueError(f"Invalid changelog section '{section}'. Expected one of: {valid}")

    clean_msg = message.strip()
    if not clean_msg:
        raise ValueError("Changelog entry message cannot be empty.")

    clean_scope = scope.strip() if scope and scope.strip() else None
    bullet = f"- **{clean_scope}**: {clean_msg}" if clean_scope else f"- {clean_msg}"

    if not changelog_path.exists():
        content = DEFAULT_CHANGELOG_HEADER
    else:
        content = changelog_path.read_text(encoding="utf-8")

    before, unrel_body, rest = _split_unreleased_block(content)
    new_body = _insert_bullet(unrel_body, canonical_section, bullet)
    if new_body is None:
        return False
    _write_unreleased_raw(changelog_path, before, new_body, rest)
    return True


def _insert_bullet(body: str, section: str, bullet: str) -> Optional[str]:
    """Inserts `bullet` into `section` of the raw Unreleased body, keeping every other line as written.

    Returns None when the same bullet already exists in that section. Unknown or
    wrapped lines, blank lines and the order of existing sections are left unchanged.
    """
    lines = body.split("\n")
    heading_at: Dict[str, int] = {}
    for index, raw in enumerate(lines):
        stripped = raw.strip()
        if stripped.startswith("### "):
            name = SECTION_ALIASES.get(stripped[4:].strip().lower(), stripped[4:].strip())
            heading_at.setdefault(name, index)

    if section in heading_at:
        start = heading_at[section]
        end = len(lines)
        for index in range(start + 1, len(lines)):
            if lines[index].strip().startswith("### "):
                end = index
                break
        if any(line.strip().lower() == bullet.lower() for line in lines[start + 1:end]):
            return None
        insert_at = start
        for index in range(start, end):
            if lines[index].strip():
                insert_at = index
        lines.insert(insert_at + 1, bullet)
        return "\n".join(lines)

    later = [
        heading_at[name]
        for name in CHANGELOG_SECTIONS[CHANGELOG_SECTIONS.index(section) + 1:]
        if name in heading_at
    ]
    if later:
        position = min(later)
        lines[position:position] = [f"### {section}", bullet, ""]
    else:
        while lines and not lines[-1].strip():
            lines.pop()
        lines += ["", f"### {section}", bullet]
    return "\n".join(lines)


def _write_unreleased_raw(changelog_path: Path, before: str, body: str, rest: str) -> None:
    """Writes the Unreleased block back, trimming only the blank lines around it."""
    parts = [before]
    trimmed = body.strip("\n")
    if trimmed:
        parts.append("\n" + trimmed + "\n")
    if rest:
        parts.append("\n" + rest.lstrip("\n"))
    final_text = "".join(parts)
    if not final_text.endswith("\n"):
        final_text += "\n"
    changelog_path.write_text(final_text, encoding="utf-8")


def sync_changelog_from_git(
    changelog_path: Path,
    repo_path: Optional[Path] = None,
    since_ref: Optional[str] = None,
) -> Tuple[int, List[str]]:
    """Imports recent Conventional Commits into `[Unreleased]` without duplicates."""
    repo = repo_path or WORKSPACE_ROOT
    rev_range: Optional[str] = None

    if since_ref:
        rev_range = f"{since_ref}..HEAD"
    else:
        rc_tag, tag_out, _ = _run_git(repo, ["describe", "--tags", "--abbrev=0"])
        if rc_tag == 0 and tag_out:
            rev_range = f"{tag_out}..HEAD"

    log_args = ["log", "--no-merges", "--format=%s"]
    if rev_range:
        log_args.append(rev_range)
    else:
        log_args.extend(["-n", "30"])

    rc, out, _ = _run_git(repo, log_args)
    if rc != 0 or not out:
        return (0, [])

    added_bullets: List[str] = []
    for subject in reversed(out.splitlines()):
        parsed = parse_conventional_commit(subject)
        if not parsed:
            continue
        if (parsed["scope"] or "").lower() == "changelog":
            continue
        desc = f"**BREAKING**: {parsed['description']}" if parsed["breaking"] else parsed["description"]
        if add_changelog_entry(changelog_path, parsed["section"], desc, scope=parsed["scope"]):
            bullet_lbl = f"[{parsed['section']}] " + (
                f"{parsed['scope']}: {desc}" if parsed["scope"] else desc
            )
            added_bullets.append(bullet_lbl)

    return (len(added_bullets), added_bullets)


def release_changelog(
    changelog_path: Path,
    version: str,
    release_date: Optional[str] = None,
    bump_core: bool = False,
    core_manifest_path: Optional[Path] = None,
) -> bool:
    """Moves `## [Unreleased]` entries into a new `## [version] - date` release section."""
    clean_ver = version.strip().lstrip("v")
    if not SEMVER_SIMPLE_RE.match(clean_ver):
        raise ValueError(f"Invalid SemVer release version '{version}' (expected e.g. 1.1.0)")

    if not changelog_path.exists():
        raise ValueError(f"Changelog file does not exist: {changelog_path}")

    content = changelog_path.read_text(encoding="utf-8")
    if re.search(rf"^##\s+\[{re.escape(clean_ver)}\]", content, re.MULTILINE):
        raise ValueError(f"Version '{clean_ver}' already exists in {changelog_path.name}")

    before, unrel_body, rest = _split_unreleased_block(content)
    sections = _parse_sections(unrel_body)
    if not any(sections.values()):
        raise ValueError("No entries under [Unreleased] to release.")

    date_str = release_date or datetime.date.today().isoformat()
    released_block = f"## [{clean_ver}] - {date_str}\n\n{_render_sections(sections)}\n"
    new_rest = f"{released_block}\n{rest.lstrip(chr(10))}" if rest else released_block
    _write_unreleased(changelog_path, before, "", new_rest)

    if bump_core:
        core_path = core_manifest_path or CORE_MANIFEST_FILE
        if core_path.exists():
            core_data = json.loads(core_path.read_text(encoding="utf-8"))
            core_data["version"] = clean_ver
            with open(core_path, "w", encoding="utf-8") as f:
                json.dump(core_data, f, indent=2)
                f.write("\n")

    return True


def cmd_changelog(args: argparse.Namespace) -> None:
    """CLI handler for Keep a Changelog management (`show`, `add`, `sync`, `release`)."""
    action = getattr(args, "changelog_action", "show")

    if action == "show":
        if not CHANGELOG_FILE.exists():
            print("⚠️  CHANGELOG.md does not exist yet. Run `changelog add` or `changelog sync` to create it.")
            return
        content = CHANGELOG_FILE.read_text(encoding="utf-8")
        _, unrel_body, _ = _split_unreleased_block(content)
        sections = _parse_sections(unrel_body)
        print("\n======================= 📝 CHANGELOG.md [Unreleased] =======================")
        rendered = _render_sections(sections)
        print(rendered if rendered else "  (No unreleased entries yet)")
        print("============================================================================\n")

    elif action == "add":
        sec = getattr(args, "section_type", "changed")
        scope = getattr(args, "scope", None)
        msg = args.message
        try:
            added = add_changelog_entry(CHANGELOG_FILE, sec, msg, scope=scope)
        except ValueError as exc:
            print(f"❌ {exc}", file=sys.stderr)
            sys.exit(1)
        if added:
            print(f"✅ Added entry to CHANGELOG.md under [Unreleased] -> {SECTION_ALIASES[sec.lower()]}")
        else:
            print("ℹ️  Entry already present in CHANGELOG.md [Unreleased] (skipped duplicate).")

    elif action == "sync":
        since_ref = getattr(args, "since", None)
        count, bullets = sync_changelog_from_git(CHANGELOG_FILE, WORKSPACE_ROOT, since_ref=since_ref)
        if count == 0:
            print("ℹ️  CHANGELOG.md is already up to date with recent Conventional Commits.")
        else:
            print(f"✅ Synced {count} Conventional Commit(s) into CHANGELOG.md [Unreleased]:")
            for b in bullets:
                print(f"   • {b}")

    elif action == "release":
        version = args.version
        date_str = getattr(args, "date", None)
        bump_core = getattr(args, "bump_core", False)
        try:
            release_changelog(CHANGELOG_FILE, version, release_date=date_str, bump_core=bump_core)
        except ValueError as exc:
            print(f"❌ {exc}", file=sys.stderr)
            sys.exit(1)
        print(f"🎉 Released CHANGELOG.md v{version.lstrip('v')}" + (" (and bumped .agents/core.json version)" if bump_core else ""))
