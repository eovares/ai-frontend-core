#!/usr/bin/env python3
"""Check a semantic category block against the block format.

Usage:
    verify_semantic_block.py BLOCK.md [--group GROUP] [--profile PROFILE.json]

Checks the Markdown block (not token JSON). Token JSON is checked by the semantic layer validator.
The structure checks always run. Rules that belong to a project (forbidden name segments, the
roots each block may use, t-shirt segment groups) come from the optional profile, section
"semantic". See references/profile.md.

Exit status: 0 when no errors, 1 when errors exist, 2 when the file cannot be read.
Output: file:line: level: message
"""

import argparse
import json
import re
import sys
from pathlib import Path

DEFAULT_SECTIONS = ["definition", "what goes in", "short notes", "what stays out",
                    "format", "open decisions"]
DEFAULT_HEADER = ["Token", "Value", "Meaning", "Use"]
DEFAULT_PROFILE_PATH = Path(".agents/token-skills.profile.json")
DEFAULT_TSHIRT_SEGMENTS = ["xx-small", "x-small", "small", "medium", "large", "x-large", "xx-large"]
TOKEN_CELL_RE = re.compile(r"^`([^`]+)`$")
SEPARATOR_CELL_RE = re.compile(r"^:?-{3,}:?$")
HEX_RE = re.compile(r"#[0-9a-fA-F]{3,8}\b")
RAW_PX_RE = re.compile(r"(?<![\w.{-])\d+(\.\d+)?\s*px\b")
PLACEHOLDER_RE = re.compile(r"\b(TBD|TODO)\b|\?\?")
NAME_SEGMENT_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")


def load_profile(path):
    """Return the "semantic" section of the profile, or {} when there is no profile."""
    if path is None:
        path = DEFAULT_PROFILE_PATH if DEFAULT_PROFILE_PATH.exists() else None
    if path is None:
        return {}
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    return data.get("semantic", {})


def split_row(line):
    body = line.strip()
    if body.startswith("|"):
        body = body[1:]
    if body.endswith("|"):
        body = body[:-1]
    return [cell.strip() for cell in body.split("|")]


def section_key(line):
    stripped = line.strip().lstrip("#").strip().replace("*", "")
    return stripped.split(":")[0].strip().lower()


def check_text(text, group=None, profile=None):
    """Return a list of (line_number, level, message). Errors fail the run; warnings do not.

    `profile` is the "semantic" section of the profile. Keys, all optional: required_sections,
    table_header, forbidden_segments, group_roots (group -> allowed first segments),
    tshirt_groups, tshirt_segments.
    """
    profile = profile or {}
    required_sections = [x.lower() for x in profile.get("required_sections", DEFAULT_SECTIONS)]
    table_header = profile.get("table_header", DEFAULT_HEADER)
    forbidden = set(profile.get("forbidden_segments", []))
    group_roots = {k: set(v) for k, v in profile.get("group_roots", {}).items()}
    tshirt_groups = set(profile.get("tshirt_groups", []))
    tshirt_segments = set(profile.get("tshirt_segments", DEFAULT_TSHIRT_SEGMENTS))
    issues = []
    lines = text.splitlines()

    heading_re = re.compile(r"^\s*(#+\s+|\*\*|[A-Za-z][A-Za-z ]*:(\s|$))")
    found = {section_key(line) for line in lines if heading_re.match(line)}
    for section in required_sections:
        if section not in found:
            issues.append((1, "error", f"missing section '{section}'"))

    seen = {}
    in_table = False
    is_token_table = False
    expect_separator = False
    for number, line in enumerate(lines, start=1):
        stripped = line.strip()
        if PLACEHOLDER_RE.search(stripped):
            issues.append((number, "error", "placeholder text (TBD, TODO or ??) left in the block"))

        if not stripped.startswith("|"):
            in_table = False
            is_token_table = False
            continue

        cells = split_row(stripped)
        if not in_table:
            in_table = True
            is_token_table = cells == table_header
            if not is_token_table and "Token" in cells:
                issues.append((number, "error", f"table header must be exactly {' | '.join(table_header)}"))
                is_token_table = True
            expect_separator = True
            continue

        if expect_separator:
            expect_separator = False
            if is_token_table and not all(SEPARATOR_CELL_RE.match(c) for c in cells):
                issues.append((number, "error", "missing or malformed separator row under token table"))
            continue

        if not is_token_table:
            continue

        if len(cells) != len(table_header) or len(cells) != 4:
            issues.append((number, "error", f"token row has {len(cells)} cells, expected {len(table_header)}"))
            continue

        token_cell, value, meaning, use = cells
        match = TOKEN_CELL_RE.match(token_cell)
        if not match:
            issues.append((number, "error", "token name must be in backticks"))
            continue
        name = match.group(1)

        if name in seen:
            issues.append((number, "error", f"duplicate token '{name}' (first at line {seen[name]})"))
        seen[name] = number

        segments = name.split(".")
        allowed = group_roots.get(group) if group else None
        if allowed and segments[0] not in allowed:
            issues.append((number, "error",
                           f"token '{name}' is outside the '{group}' block (roots: {', '.join(sorted(allowed))})"))

        for segment in segments:
            if not NAME_SEGMENT_RE.match(segment) and segment not in tshirt_segments:
                issues.append((number, "error", f"segment '{segment}' in '{name}' is not kebab-case"))
            if segment in forbidden:
                issues.append((number, "error", f"segment '{segment}' is not allowed in semantic names (project profile)"))
        if group and tshirt_groups and group not in tshirt_groups and any(x in tshirt_segments for x in segments[1:]):
            issues.append((number, "warning", f"'{name}' uses a T-shirt segment; check the naming rule"))

        if not value:
            issues.append((number, "error", f"empty Value for '{name}'"))
        if HEX_RE.search(value):
            issues.append((number, "error", f"hex literal in Value for '{name}' (semantic values are aliases)"))
        elif RAW_PX_RE.search(value) and "(theme)" not in value:
            issues.append((number, "warning", f"raw pixel value in Value for '{name}'; use an alias"))

        if not use:
            issues.append((number, "error", f"empty Use for '{name}'"))
        if not meaning:
            issues.append((number, "error", f"empty Meaning for '{name}'"))

    if not seen:
        issues.append((1, "error", "no token table with the header Token | Value | Meaning | Use"))

    return issues


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    parser.add_argument("block", type=Path, help="Markdown file holding one category block")
    parser.add_argument("--group",
                        help="block being checked; with a profile that lists its roots, tokens must use them")
    parser.add_argument("--profile",
                        help="project profile JSON (default: .agents/token-skills.profile.json if present)")
    args = parser.parse_args()

    try:
        text = args.block.read_text(encoding="utf-8")
    except OSError as exc:
        print(f"error: cannot read {args.block}: {exc}", file=sys.stderr)
        return 2

    try:
        profile = load_profile(args.profile)
    except (OSError, ValueError) as exc:
        print(f"error: cannot read the profile: {exc}", file=sys.stderr)
        return 2

    issues = check_text(text, args.group, profile)
    errors = [i for i in issues if i[1] == "error"]
    for number, level, message in issues:
        print(f"{args.block}:{number}: {level}: {message}")
    print(f"{len(errors)} error(s), {len(issues) - len(errors)} warning(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
