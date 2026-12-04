#!/usr/bin/env python3
"""Export DTCG design tokens from a tokens/ folder to Markdown docs or one HTML file.

Modes:
  docs  One Markdown file per category, grouped in one folder per part, with index files.
        Always exports every part.
  html  One self-contained HTML file. Exports Foundations unless --parts asks for more.

Re-running updates only the files whose content changed. Each run records the files it
generated in <out>/.design-tokens-export.json. Files that are no longer generated are
reported as stale and deleted only with --prune.

Standard library only. Python 3.9+.
"""

import argparse
import hashlib
import html
import json
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

PARTS = ("foundations", "semantics", "components", "themes")
PART_TITLES = {
    "foundations": "Foundations",
    "semantics": "Semantics",
    "components": "Components",
    "themes": "Themes",
}
PART_FOLDERS = {
    "foundations": ("base", "foundations"),
    "semantics": ("semantic", "semantics"),
    "components": ("components",),
    "themes": ("themes",),
}
DEFAULT_OUT = {"docs": Path("docs/design-system/design-tokens"), "html": Path("dist")}
HTML_FILE = "design-tokens.html"
MANIFEST_NAME = ".design-tokens-export.json"
ALIAS_RE = re.compile(r"^\{([^{}]+)\}$")
HEX_RE = re.compile(r"^#[0-9a-fA-F]{3,8}$")
MAX_ALIAS_DEPTH = 10


@dataclass
class Token:
    path: str
    part: str
    value: Any
    type: Optional[str]
    description: str
    deprecated: Optional[str]
    use: str
    source: str


@dataclass
class Index:
    tokens: List[Token] = field(default_factory=list)
    lookup: Dict[str, Token] = field(default_factory=dict)
    groups: Dict[Tuple[str, str], str] = field(default_factory=dict)
    warnings: List[str] = field(default_factory=list)


def part_for(rel_parts: Tuple[str, ...]) -> Optional[str]:
    if not rel_parts:
        return None
    for part, folders in PART_FOLDERS.items():
        if rel_parts[0] in folders:
            return part
    return None


def walk(node: dict, path: List[str], inherited_type: Optional[str], part: str, source: str, index: Index) -> None:
    if "$value" in node:
        docs = node.get("$extensions", {}).get("docs", {}) if isinstance(node.get("$extensions"), dict) else {}
        use = str(docs.get("use", "")) if isinstance(docs, dict) else ""
        dotted = ".".join(path)
        token = Token(
            path=dotted,
            part=part,
            value=node["$value"],
            type=node.get("$type", inherited_type),
            description=str(node.get("$description", "")),
            deprecated=node.get("$deprecated"),
            use=use,
            source=source,
        )
        if any(t.part == part and t.path == dotted for t in index.tokens):
            index.warnings.append(f"duplicate token {dotted} in {source}; first definition kept")
            return
        index.tokens.append(token)
        index.lookup.setdefault(dotted, token)
        return
    group_type = node.get("$type", inherited_type)
    for key, child in node.items():
        if key.startswith("$") or not isinstance(child, dict):
            continue
        walk(child, path + [key], group_type, part, source, index)


def load_index(tokens_dir: Path) -> Index:
    index = Index()
    pairs = []
    for file in tokens_dir.rglob("*.json"):
        if file.name.startswith("."):
            continue
        part = part_for(file.relative_to(tokens_dir).parts)
        if part is not None:
            pairs.append((PARTS.index(part), str(file), part, file))
    for _, _, part, file in sorted(pairs):
        try:
            data = json.loads(file.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            index.warnings.append(f"skipped {file}: {exc}")
            continue
        if not isinstance(data, dict):
            index.warnings.append(f"skipped {file}: top level is not an object")
            continue
        for key, node in data.items():
            if key.startswith("$") or not isinstance(node, dict):
                continue
            if "$value" not in node:
                index.groups.setdefault((part, key), str(node.get("$description", "")))
            walk(node, [key], None, part, file.name, index)
    return index


def resolve(value: Any, index: Index, depth: int = 0) -> Tuple[Any, bool]:
    if isinstance(value, str):
        match = ALIAS_RE.match(value.strip())
        if match:
            target = index.lookup.get(match.group(1))
            if target is None or depth >= MAX_ALIAS_DEPTH:
                return value, False
            return resolve(target.value, index, depth + 1)
    return value, True


def format_value(value: Any, tok_type: Optional[str]) -> str:
    if isinstance(value, dict):
        if tok_type == "color" and "hex" in value:
            return str(value["hex"])
        if "value" in value and "unit" in value:
            return f"{value['value']}{value['unit']}"
        return json.dumps(value, ensure_ascii=False, sort_keys=True)
    if isinstance(value, list):
        return ", ".join(format_value(item, None) for item in value)
    if isinstance(value, bool):
        return "true" if value else "false"
    return str(value)


def display_value(token: Token, index: Index) -> str:
    if isinstance(token.value, str) and ALIAS_RE.match(token.value.strip()):
        resolved, ok = resolve(token.value, index)
        if not ok:
            return f"{token.value} (unresolved)"
        return f"{token.value} -> {format_value(resolved, token.type)}"
    return format_value(token.value, token.type)


def color_hex(index: Index, token: Token) -> Optional[str]:
    resolved, ok = resolve(token.value, index)
    if not ok:
        return None
    if isinstance(resolved, dict) and resolved.get("hex"):
        return str(resolved["hex"])
    if isinstance(resolved, str) and HEX_RE.match(resolved):
        return resolved
    return None


def group_by_category(index: Index, part: str) -> Dict[str, List[Token]]:
    categories: Dict[str, List[Token]] = {}
    for token in sorted((t for t in index.tokens if t.part == part), key=lambda t: t.path):
        categories.setdefault(token.path.split(".")[0], []).append(token)
    return categories


def md_cell(text: str) -> str:
    return text.replace("|", "\\|").replace("\n", " ")


def meaning_of(token: Token) -> str:
    text = token.description or "-"
    if token.deprecated:
        text = f"{text} Deprecated: {token.deprecated}"
    return text


def build_docs(index: Index, parts: List[str]) -> Dict[str, str]:
    files: Dict[str, str] = {}
    root = ["# Design tokens", "", "Generated from `tokens/`. Do not edit these files by hand.", ""]
    for part in parts:
        root.append(f"- [{PART_TITLES[part]}]({part}/README.md)")
    files["README.md"] = "\n".join(root) + "\n"

    for part in parts:
        categories = group_by_category(index, part)
        lines = [f"# {PART_TITLES[part]}", "", "| Category | Tokens | File |", "|---|---|---|"]
        for category, tokens in categories.items():
            lines.append(f"| {category} | {len(tokens)} | [{category}.md]({category}.md) |")
        files[f"{part}/README.md"] = "\n".join(lines) + "\n"

        for category, tokens in categories.items():
            desc = index.groups.get((part, category), "") or "-"
            lines = [
                f"# {category.replace('-', ' ').title()}",
                "",
                f"Part: {PART_TITLES[part]}",
                "",
                "## Definition",
                "",
                desc,
                "",
                "## Tokens",
                "",
                "| Token | Value | Meaning | Use |",
                "|---|---|---|---|",
            ]
            for token in tokens:
                lines.append(
                    f"| `{md_cell(token.path)}` | `{md_cell(display_value(token, index))}` "
                    f"| {md_cell(meaning_of(token))} | {md_cell(token.use or '-')} |"
                )
            files[f"{part}/{category}.md"] = "\n".join(lines) + "\n"
    return files


def esc(text: str) -> str:
    return html.escape(text, quote=True)


HTML_STYLE = (
    ":root{color-scheme:light dark;--bg:#fff;--fg:#15181d;--muted:#555c66;--line:#dde1e7}"
    "@media (prefers-color-scheme:dark){:root{--bg:#101217;--fg:#f6f7f9;--muted:#aab0bb;--line:#343942}}"
    "body{margin:0;background:var(--bg);color:var(--fg);font-family:Inter,system-ui,sans-serif;line-height:1.5}"
    "main{max-width:1040px;margin:0 auto;padding:48px 24px}"
    "h1{font-size:40px;margin:0 0 8px}h2{font-size:32px;margin:64px 0 16px}h3{font-size:20px;margin:40px 0 8px}"
    "p.lead{color:var(--muted);margin:0 0 16px}"
    "table{width:100%;border-collapse:collapse;font-size:14px}"
    "th,td{text-align:left;padding:10px 8px;border-bottom:1px solid var(--line);vertical-align:top}"
    "code{font-family:'Geist Mono',ui-monospace,Menlo,monospace;font-size:13px}"
    ".swatch{display:inline-block;width:40px;height:24px;border-radius:4px;"
    "border:1px solid rgba(0,0,0,.08);vertical-align:middle;margin-right:8px}"
    "nav a{margin-right:16px}"
)


def build_html(index: Index, parts: List[str]) -> Dict[str, str]:
    out = [
        "<!DOCTYPE html>",
        '<html lang="en"><head><meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1">',
        "<title>Design tokens</title>",
        f"<style>{HTML_STYLE}</style></head><body><main>",
        "<h1>Design tokens</h1>",
        '<p class="lead">Generated from tokens/. Do not edit this file by hand.</p>',
        "<nav>" + "".join(f'<a href="#{p}">{PART_TITLES[p]}</a>' for p in parts) + "</nav>",
    ]
    for part in parts:
        out.append(f'<section id="{part}"><h2>{PART_TITLES[part]}</h2>')
        for category, tokens in group_by_category(index, part).items():
            desc = index.groups.get((part, category), "")
            out.append(f"<h3>{esc(category.replace('-', ' ').title())}</h3>")
            if desc:
                out.append(f'<p class="lead">{esc(desc)}</p>')
            out.append(
                "<table><thead><tr><th>Token</th><th>Value</th><th>Meaning</th><th>Use</th></tr></thead><tbody>"
            )
            for token in tokens:
                swatch = ""
                if token.type == "color":
                    hex_value = color_hex(index, token)
                    if hex_value:
                        swatch = f'<span class="swatch" style="background:{esc(hex_value)}"></span>'
                out.append(
                    f"<tr><td><code>{esc(token.path)}</code></td>"
                    f"<td>{swatch}<code>{esc(display_value(token, index))}</code></td>"
                    f"<td>{esc(meaning_of(token))}</td><td>{esc(token.use or '-')}</td></tr>"
                )
            out.append("</tbody></table>")
        out.append("</section>")
    out.append("</main></body></html>")
    return {HTML_FILE: "\n".join(out) + "\n"}


def write_outputs(files: Dict[str, str], out_dir: Path, prune: bool, dry_run: bool) -> Dict[str, List[str]]:
    manifest_path = out_dir / MANIFEST_NAME
    previous: set = set()
    if manifest_path.exists():
        try:
            previous = set(json.loads(manifest_path.read_text(encoding="utf-8")).get("files", []))
        except (OSError, json.JSONDecodeError):
            previous = set()

    report: Dict[str, List[str]] = {"new": [], "updated": [], "unchanged": [], "stale": [], "removed": []}
    for rel in sorted(files):
        target = out_dir / rel
        content = files[rel]
        if target.exists():
            if target.read_text(encoding="utf-8") == content:
                report["unchanged"].append(rel)
                continue
            report["updated"].append(rel)
        else:
            report["new"].append(rel)
        if not dry_run:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(content, encoding="utf-8")

    kept = set(files)
    for rel in sorted(previous - set(files)):
        report["stale"].append(rel)
        target = out_dir / rel
        if prune:
            report["removed"].append(rel)
            if not dry_run and target.exists():
                target.unlink()
        else:
            kept.add(rel)

    if not dry_run:
        manifest = {"generator": "export_design_tokens.py", "files": sorted(kept)}
        out_dir.mkdir(parents=True, exist_ok=True)
        manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    return report


def parse_parts(raw: Optional[str], mode: str) -> List[str]:
    if mode == "docs":
        return list(PARTS)
    if not raw:
        return ["foundations"]
    chosen = [p.strip().lower() for p in raw.split(",") if p.strip()]
    unknown = [p for p in chosen if p not in PARTS]
    if unknown:
        raise ValueError(f"unknown part(s): {', '.join(unknown)}; valid: {', '.join(PARTS)}")
    return [p for p in PARTS if p in chosen]


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--tokens", default="tokens", help="Folder with the DTCG JSON files.")
    parser.add_argument("--mode", required=True, choices=["docs", "html"])
    parser.add_argument("--out", help="Output folder. Defaults to docs/design-system/design-tokens or dist.")
    parser.add_argument("--parts", help="html only: comma-separated parts. Default: foundations.")
    parser.add_argument("--prune", action="store_true", help="Delete files that are no longer generated.")
    parser.add_argument("--dry-run", action="store_true", help="Report what would change without writing.")
    args = parser.parse_args(argv)

    if args.mode == "docs" and args.parts:
        print("error: docs mode always exports every part; omit --parts", file=sys.stderr)
        return 2
    try:
        requested = parse_parts(args.parts, args.mode)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    tokens_dir = Path(args.tokens)
    if not tokens_dir.is_dir():
        print(f"error: tokens folder not found: {tokens_dir}", file=sys.stderr)
        return 1

    index = load_index(tokens_dir)
    if not index.tokens:
        print(f"error: no DTCG tokens found under {tokens_dir}", file=sys.stderr)
        return 1

    parts = []
    for part in requested:
        if any(t.part == part for t in index.tokens):
            parts.append(part)
        else:
            index.warnings.append(f"no tokens for part '{part}'; skipped")

    files = build_docs(index, parts) if args.mode == "docs" else build_html(index, parts)
    out_dir = Path(args.out) if args.out else DEFAULT_OUT[args.mode]
    report = write_outputs(files, out_dir, args.prune, args.dry_run)

    counts = {p: sum(1 for t in index.tokens if t.part == p) for p in parts}
    missing = sum(1 for t in index.tokens if not t.description)
    print(f"mode: {args.mode}{' (dry run)' if args.dry_run else ''}")
    print(f"out: {out_dir}")
    print("tokens per part: " + ", ".join(f"{PART_TITLES[p]} {n}" for p, n in counts.items()))
    for status in ("new", "updated", "unchanged", "stale", "removed"):
        for rel in report[status]:
            print(f"{status}: {rel}")
    print(f"tokens without $description: {missing}")
    for warning in index.warnings:
        print(f"warning: {warning}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
