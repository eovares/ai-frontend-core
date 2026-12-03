#!/usr/bin/env python3
"""Check a semantic category block against the approved format.

Usage:
    verify_semantic_block.py BLOCK.md [--group GROUP]

Checks the Markdown block (not token JSON). Token JSON is checked by the semantic layer validator.

Exit status: 0 when no errors, 1 when errors exist, 2 when the file cannot be read.
Output: file:line: level: message
"""

import argparse
import re
import sys
from pathlib import Path

REQUIRED_SECTIONS = ["definition", "what goes in", "short notes", "what stays out",
                     "format", "open decisions"]
TABLE_HEADER = ["Token", "Value", "Meaning", "Use"]
TOKEN_CELL_RE = re.compile(r"^`([^`]+)`$")
SEPARATOR_CELL_RE = re.compile(r"^:?-{3,}:?$")
HEX_RE = re.compile(r"#[0-9a-fA-F]{3,8}\b")
RAW_PX_RE = re.compile(r"(?<![\w.{-])\d+(\.\d+)?\s*px\b")
PLACEHOLDER_RE = re.compile(r"\b(TBD|TODO)\b|\?\?")
NAME_SEGMENT_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
TSHIRT_SEGMENTS = {"xx-small", "x-small", "small", "medium", "large", "x-large", "xx-large"}
# Segments that are never valid in any semantic name.
FORBIDDEN_SEGMENTS = {"primary", "brand-primary", "display", "h1", "h2", "h3", "h4", "h5", "h6"}
# First segments allowed for each block. A block may name tokens under these roots only.
GROUP_PREFIXES = {
    "color": {"surface", "background", "text", "icon", "border"},
    "emphasis": {"background", "text"},
    "typography": {"typography"},
    "space": {"space"},
    "size": {"size"},
    "radius": {"radius"},
    "border": {"border"},
    "elevation": {"elevation"},
    "layer": {"layer"},
    "motion": {"motion"},
    "opacity": {"opacity"},
}
# Blocks where a T-shirt size segment is the rule (heading, control and icon sizes).
TSHIRT_GROUPS = {"typography", "size"}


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


def check_text(text, group=None):
    """Return a list of (line_number, level, message). Errors fail the run; warnings do not."""
    issues = []
    lines = text.splitlines()

    heading_re = re.compile(r"^\s*(#+\s+|\*\*|[A-Za-z][A-Za-z ]*:(\s|$))")
    found = {section_key(line) for line in lines if heading_re.match(line)}
    for section in REQUIRED_SECTIONS:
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
            is_token_table = cells == TABLE_HEADER
            if not is_token_table and "Token" in cells:
                issues.append((number, "error", f"table header must be exactly {' | '.join(TABLE_HEADER)}"))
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

        if len(cells) != 4:
            issues.append((number, "error", f"token row has {len(cells)} cells, expected 4"))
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
        allowed = GROUP_PREFIXES.get(group) if group else None
        if allowed and segments[0] not in allowed:
            issues.append((number, "error",
                           f"token '{name}' is outside the '{group}' block (roots: {', '.join(sorted(allowed))})"))

        for segment in segments:
            if not NAME_SEGMENT_RE.match(segment) and segment not in TSHIRT_SEGMENTS:
                issues.append((number, "error", f"segment '{segment}' in '{name}' is not kebab-case"))
            if segment in FORBIDDEN_SEGMENTS:
                issues.append((number, "error", f"segment '{segment}' is not allowed in semantic names"))
        if group and group not in TSHIRT_GROUPS and any(s in TSHIRT_SEGMENTS for s in segments[1:]):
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
    parser.add_argument("--group", choices=sorted(GROUP_PREFIXES),
                        help="block being checked; tokens must use that block's roots")
    args = parser.parse_args()

    try:
        text = args.block.read_text(encoding="utf-8")
    except OSError as exc:
        print(f"error: cannot read {args.block}: {exc}", file=sys.stderr)
        return 2

    issues = check_text(text, args.group)
    errors = [i for i in issues if i[1] == "error"]
    for number, level, message in issues:
        print(f"{args.block}:{number}: {level}: {message}")
    print(f"{len(errors)} error(s), {len(issues) - len(errors)} warning(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
