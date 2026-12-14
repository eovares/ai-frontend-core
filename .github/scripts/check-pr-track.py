#!/usr/bin/env python3
"""Non-blocking PR body check for Track classification and Spec link (R17, R18)."""

from __future__ import annotations

import argparse
import os
import re
import sys

VALID_TRACKS = ("OpenSpec", "SDD lite", "Issue and PR only")
SPEC_REQUIRED_TRACKS = {"openspec", "sdd lite"}
PLACEHOLDER_RE = re.compile(r"^\s*(?:<!--.*-->|n/?a|none|tbd|-)\s*$", re.IGNORECASE)
HTML_COMMENT_RE = re.compile(r"<!--.*?-->", re.DOTALL)
UNCLOSED_HTML_COMMENT_RE = re.compile(r"<!--.*$", re.DOTALL)


def _extract_fields(body: str, field_name: str) -> list[str]:
    """Extract all values of a markdown field like 'Track: ...' or '- **Track**: ...'."""
    pattern = re.compile(
        rf"^\s*(?:[-*]\s*)?(?:\*\*)?{re.escape(field_name)}(?:\*\*)?\s*:[ \t]*(.*)$",
        re.IGNORECASE | re.MULTILINE,
    )
    values: list[str] = []
    for match in pattern.finditer(body):
        value = HTML_COMMENT_RE.sub("", match.group(1))
        value = UNCLOSED_HTML_COMMENT_RE.sub("", value).strip()
        values.append(value)
    return values


def _extract_field(body: str, field_name: str) -> str | None:
    """Extract the first value of a markdown field."""
    values = _extract_fields(body, field_name)
    return values[0] if values else None


def validate_pr_body(body: str) -> list[str]:
    """Return warning messages if Track or required Spec link is missing or invalid."""
    warnings: list[str] = []
    if not body or not body.strip():
        return [
            "Missing Track field in PR description. Set Track to one of: OpenSpec, SDD lite, Issue and PR only (see docs/reference/sdd-spec-tracks.md)."
        ]

    tracks = _extract_fields(body, "Track")
    if len(tracks) > 1:
        warnings.append(
            "Multiple Track fields found in PR description. Keep only one Track field."
        )
    track = tracks[0] if tracks else None
    if not track:
        warnings.append(
            "Missing Track field in PR description. Set Track to one of: OpenSpec, SDD lite, Issue and PR only (see docs/reference/sdd-spec-tracks.md)."
        )
        return warnings

    normalized_track = track.lower()
    valid_lower = {t.lower(): t for t in VALID_TRACKS}
    if normalized_track not in valid_lower:
        warnings.append(
            f"Invalid Track '{track}'. Expected one of: {', '.join(VALID_TRACKS)} (see docs/reference/sdd-spec-tracks.md)."
        )
        return warnings

    if normalized_track in SPEC_REQUIRED_TRACKS:
        spec = _extract_field(body, "Spec")
        if not spec or PLACEHOLDER_RE.match(spec):
            warnings.append(
                f"Missing Spec link for Track '{valid_lower[normalized_track]}'. Add a link or path to the spec."
            )

    return warnings


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Warn if PR Track or Spec link is missing.")
    parser.add_argument("--body", help="PR body text (defaults to PR_BODY env var).")
    args = parser.parse_args(argv)

    body = args.body if args.body is not None else os.environ.get("PR_BODY", "")
    warnings = validate_pr_body(body)
    for warning in warnings:
        print(f"::warning title=PR Track Check::{warning}")

    if not warnings:
        print("PR Track and Spec check passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
