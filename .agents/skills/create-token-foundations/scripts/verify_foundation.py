#!/usr/bin/env python3
"""Check a foundation category block against the approved format.

Usage:
    verify_foundation.py BLOCK.md [--group GROUP]

Exit status: 0 when no errors, 1 when errors exist, 2 when the file cannot be read.
Output: file:line: error: message
"""

import argparse
import re
import sys
from pathlib import Path

REQUIRED_SECTIONS = ["definition", "what goes in", "what stays out", "format", "open decisions"]
TABLE_HEADER = ["Token", "Value", "Meaning", "Use"]
FORBIDDEN_SEGMENTS = {
    "xxsmall", "xsmall", "small", "medium", "large", "xlarge", "xl", "xxl",
    "primary", "brand",
}
PLACEHOLDER_RE = re.compile(r"\b(TBD|TODO)\b|\?\?")
TOKEN_CELL_RE = re.compile(r"^`([^`]+)`$")
SEPARATOR_CELL_RE = re.compile(r"^:?-{3,}:?$")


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
    """Return a list of (line_number, message) tuples. Empty list means the block passes."""
    errors = []
    lines = text.splitlines()

    found_sections = set()
    for line in lines:
        if line.strip():
            found_sections.add(section_key(line))
    for section in REQUIRED_SECTIONS:
        if section not in found_sections:
            errors.append((1, f"missing section '{section}'"))

    seen_tokens = {}
    in_table = False
    table_started_at = 0
    row_index = 0

    for number, line in enumerate(lines, start=1):
        is_row = line.strip().startswith("|")
        if not is_row:
            in_table = False
            continue

        cells = split_row(line)
        if not in_table:
            in_table = True
            table_started_at = number
            row_index = 0
            if cells != TABLE_HEADER:
                errors.append((number, f"table header must be | Token | Value | Meaning | Use |, found: {' | '.join(cells)}"))
            row_index += 1
            continue

        row_index += 1
        if row_index == 2:
            if not all(SEPARATOR_CELL_RE.match(cell) for cell in cells):
                errors.append((number, "table separator row is missing or malformed"))
            continue

        if len(cells) != 4:
            errors.append((number, f"table row has {len(cells)} cells, expected 4"))
            continue

        token_cell, value_cell, meaning_cell, use_cell = cells
        token_match = TOKEN_CELL_RE.match(token_cell)
        if not token_match:
            errors.append((number, f"token name must be in backticks: {token_cell}"))
            continue

        name = token_match.group(1)
        if group and not name.startswith(group + "."):
            errors.append((number, f"token '{name}' does not start with group '{group}.'"))

        for segment in name.split("."):
            if segment.lower() in FORBIDDEN_SEGMENTS:
                errors.append((number, f"token '{name}' uses forbidden name '{segment}' in the base layer"))

        if name in seen_tokens:
            errors.append((number, f"duplicate token '{name}' (first at line {seen_tokens[name]})"))
        else:
            seen_tokens[name] = number

        if not value_cell:
            errors.append((number, f"token '{name}' has an empty Value"))
        if not meaning_cell:
            errors.append((number, f"token '{name}' has an empty Meaning"))
        if not use_cell:
            errors.append((number, f"token '{name}' has an empty Use"))

    for number, line in enumerate(lines, start=1):
        if PLACEHOLDER_RE.search(line):
            errors.append((number, "placeholder text found; record it as an open decision instead"))

    return errors


def main(argv=None):
    parser = argparse.ArgumentParser(description="Check a foundation category block.")
    parser.add_argument("block", help="Markdown file with one category block")
    parser.add_argument("--group", help="Token group the names must start with, e.g. color, font, space")
    args = parser.parse_args(argv)

    path = Path(args.block)
    try:
        text = path.read_text(encoding="utf-8")
    except OSError as exc:
        print(f"{path}:1: error: cannot read file: {exc}", file=sys.stderr)
        return 2

    errors = check_text(text, group=args.group)
    for number, message in errors:
        print(f"{path}:{number}: error: {message}")
    if errors:
        print(f"{len(errors)} error(s)")
        return 1
    print("ok: block passes the format checks")
    return 0


if __name__ == "__main__":
    sys.exit(main())
