#!/usr/bin/env python3
"""Export DTCG design tokens from a tokens/ folder to Markdown docs or one HTML file.

Modes:
  docs  One Markdown file per category, grouped in one folder per part, with index files.
        Always exports every part. Foundations and Components tables have a Use column;
        Semantics and Themes tables do not.
  html  One self-contained HTML file. Exports Foundations unless --parts asks for more.
        Each category is one page: header band, Definition, and a Token | Value | Meaning
        table with a sample of each value and its raw value below it.

Re-running updates only the files whose content changed. Each run records the files it
generated in <out>/.design-tokens-export.json. Files that are no longer generated are
reported as stale and deleted only with --prune.

Standard library only. Python 3.9+.
"""

import argparse
import hashlib
import html
import json
import os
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
PART_OVERLINE = {
    "foundations": "Foundation",
    "semantics": "Semantic",
    "components": "Component",
    "themes": "Theme",
}
PART_FOLDERS = {
    "foundations": ("base", "foundations"),
    "semantics": ("semantic", "semantics"),
    "components": ("components",),
    "themes": ("themes",),
}
USE_PARTS = ("foundations", "components")
DEFAULT_OUT = {"docs": Path("docs/design-system/design-tokens"), "html": Path("dist")}
HTML_FILE = "design-tokens.html"
MANIFEST_NAME = ".design-tokens-export.json"
ALIAS_RE = re.compile(r"^\{([^{}]+)\}$")
HEX_RE = re.compile(r"^#[0-9a-fA-F]{3,8}$")
MAX_ALIAS_DEPTH = 10
LIFECYCLE_NS = os.environ.get("DTOKENS_LIFECYCLE_NS", "com.design-system.lifecycle")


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
    lifecycle: Optional[Dict[str, str]] = None


@dataclass
class Index:
    tokens: List[Token] = field(default_factory=list)
    lookup: Dict[str, Token] = field(default_factory=dict)
    groups: Dict[Tuple[str, str], str] = field(default_factory=dict)
    lifecycle: Dict[Tuple[str, str], Dict[str, str]] = field(default_factory=dict)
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
        ext = node.get("$extensions")
        docs = ext.get("docs", {}) if isinstance(ext, dict) else {}
        use = str(docs.get("use", "")) if isinstance(docs, dict) else ""
        lc_raw = ext.get(LIFECYCLE_NS, {}) if isinstance(ext, dict) else {}
        tok_lc = (
            {k: str(v) for k, v in lc_raw.items() if k in ("status", "since", "replacement") and v}
            if isinstance(lc_raw, dict) and lc_raw.get("status")
            else None
        )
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
            lifecycle=tok_lc,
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
        file_ext = data.get("$extensions")
        file_lc = None
        if isinstance(file_ext, dict) and isinstance(file_ext.get(LIFECYCLE_NS), dict):
            raw_lc = file_ext[LIFECYCLE_NS]
            if raw_lc.get("version") or raw_lc.get("status"):
                file_lc = {
                    "version": str(raw_lc.get("version", "0.1.0")),
                    "status": str(raw_lc.get("status", "draft")),
                    "updated": str(raw_lc.get("updated", "")),
                }
        for key, node in data.items():
            if key.startswith("$") or not isinstance(node, dict):
                continue
            if "$value" not in node:
                index.groups.setdefault((part, key), str(node.get("$description", "")))
                ext = node.get("$extensions")
                grp_lc = None
                if isinstance(ext, dict) and isinstance(ext.get(LIFECYCLE_NS), dict):
                    lc = ext[LIFECYCLE_NS]
                    if lc.get("version") or lc.get("status"):
                        grp_lc = {
                            "version": str(lc.get("version", "0.1.0")),
                            "status": str(lc.get("status", "draft")),
                            "updated": str(lc.get("updated", "")),
                        }
                effective_lc = grp_lc or file_lc
                if effective_lc:
                    index.lifecycle.setdefault((part, key), effective_lc)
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


def dimension_px(value: Any) -> Optional[float]:
    """Return a DTCG dimension in px (rem = 16 px), or None when it is not a plain dimension."""
    if isinstance(value, dict) and isinstance(value.get("value"), (int, float)) and not isinstance(value.get("value"), bool):
        unit = str(value.get("unit", "px"))
        if unit == "px":
            return float(value["value"])
        if unit == "rem":
            return float(value["value"]) * 16
    return None


def duration_ms(value: Any) -> Optional[float]:
    if isinstance(value, dict) and isinstance(value.get("value"), (int, float)):
        unit = str(value.get("unit", "ms"))
        if unit == "ms":
            return float(value["value"])
        if unit == "s":
            return float(value["value"]) * 1000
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
    if token.lifecycle:
        st = token.lifecycle.get("status", "")
        since = token.lifecycle.get("since", "")
        rep = token.lifecycle.get("replacement", "")
        tag = f"{st}, since {since}" if since else st
        if tag:
            text = f"{text} [{tag}]"
        if rep and not token.deprecated:
            text = f"{text} Replacement: {rep}"
    if token.deprecated:
        text = f"{text} Deprecated: {token.deprecated}"
    return text


def split_paragraphs(text: str) -> List[str]:
    return [p.strip() for p in re.split(r"\n\s*\n", text.strip()) if p.strip()]


def build_docs(index: Index, parts: List[str]) -> Dict[str, str]:
    files: Dict[str, str] = {}
    root = ["# Design tokens", "", "Generated from `tokens/`. Do not edit these files by hand.", ""]
    for part in parts:
        root.append(f"- [{PART_TITLES[part]}]({part}/README.md)")
    files["README.md"] = "\n".join(root) + "\n"

    for part in parts:
        categories = group_by_category(index, part)
        has_lc = any((part, cat) in index.lifecycle for cat in categories)
        if has_lc:
            lines = [f"# {PART_TITLES[part]}", "", "| Category | Tokens | Version | Status | File |", "|---|---|---|---|---|"]
        else:
            lines = [f"# {PART_TITLES[part]}", "", "| Category | Tokens | File |", "|---|---|---|"]
        for category, tokens in categories.items():
            if has_lc:
                lc = index.lifecycle.get((part, category), {})
                ver = f"`{lc['version']}`" if lc.get("version") else "-"
                st = lc.get("status") or "-"
                lines.append(f"| {category} | {len(tokens)} | {ver} | {st} | [{category}.md]({category}.md) |")
            else:
                lines.append(f"| {category} | {len(tokens)} | [{category}.md]({category}.md) |")
        files[f"{part}/README.md"] = "\n".join(lines) + "\n"

        use_col = part in USE_PARTS
        for category, tokens in categories.items():
            desc = index.groups.get((part, category), "") or "-"
            lc = index.lifecycle.get((part, category))
            lc_line = ""
            if lc:
                upd = f" (updated {lc['updated']})" if lc.get("updated") else ""
                lc_line = f"Status: `v{lc['version']} · {lc['status']}`{upd}"
            lines = [
                f"# {category.replace('-', ' ').title()}",
                "",
                f"Part: {PART_TITLES[part]}",
            ]
            if lc_line:
                lines.append(lc_line)
            lines.extend([
                "",
                "## Definition",
                "",
                desc,
                "",
                "## Tokens",
                "",
                "| Token | Value | Meaning | Use |" if use_col else "| Token | Value | Meaning |",
                "|---|---|---|---|" if use_col else "|---|---|---|",
            ])
            for token in tokens:
                row = f"| `{md_cell(token.path)}` | `{md_cell(display_value(token, index))}` | {md_cell(meaning_of(token))} |"
                if use_col:
                    row += f" {md_cell(token.use or '-')} |"
                lines.append(row)
            files[f"{part}/{category}.md"] = "\n".join(lines) + "\n"
    return files


def esc(text: str) -> str:
    return html.escape(text, quote=True)


HTML_STYLE = (
    ":root{color-scheme:light dark;"
    "--surface-default:#F8F9FA;--surface-sunken:#F1F3F5;--surface-raised:#FFFFFF;"
    "--border-default:#E3E6EA;--text-default:#1A1E26;--text-subtle:#4B5260;"
    "--bg:var(--surface-default);--fg:var(--text-default);--muted:var(--text-subtle);--line:var(--border-default)}"
    "@media (prefers-color-scheme:dark){:root{"
    "--surface-default:#101217;--surface-sunken:#161A22;--surface-raised:#1B1F29;"
    "--border-default:#343942;--text-default:#F6F7F9;--text-subtle:#AAB0BB;"
    "--bg:var(--surface-default);--fg:var(--text-default);--muted:var(--text-subtle);--line:var(--border-default)}}"
    "body{margin:0;background:var(--bg);color:var(--fg);font-family:Inter,system-ui,sans-serif;font-size:16px;line-height:1.5}"
    "main{max-width:1280px;margin:0 auto}"
    ".content{max-width:1040px;margin:0 auto;padding:0 24px}"
    "nav{padding:24px;border-bottom:1px solid var(--line)}nav a{margin-right:16px;color:var(--fg)}"
    ".band{background:var(--surface-sunken);padding:64px 24px;margin:0 -24px}"
    ".overline{font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--text-subtle);margin:0 0 8px}"
    "h1{font-size:40px;line-height:1.2;margin:48px 24px 8px}"
    "h2.part{font-size:32px;line-height:1.2;margin:64px 0 0;padding:0 0 0;color:var(--fg)}"
    ".title-row{display:flex;align-items:center;flex-wrap:wrap;gap:12px 16px}"
    "h3{font-size:40px;line-height:1.2;margin:0}"
    ".status{display:inline-flex;align-items:center;padding:4px 12px;border-radius:999px;"
    "border:1px solid var(--border-default);background:var(--surface-raised);"
    "font:600 12px/16px Inter,system-ui,sans-serif;letter-spacing:.02em;color:var(--text-subtle)}"
    '.status[data-status="beta"]{background:#EAF2FB;border-color:#9DC0E6;color:#1A446E}'
    '.status[data-status="stable"]{background:#E8F6EE;border-color:#86CFA3;color:#026A2F}'
    '.status[data-status="deprecated"]{background:#FEF0EE;border-color:#F3A69E;color:#A01F1E}'
    "article.page{padding:0 0 64px}"
    ".def{padding:48px 0}"
    "p.lead{font-size:18px;color:var(--fg);margin:0 0 16px}p{margin:0 0 16px}"
    ".tokens{padding:0 0 32px}"
    "table{width:100%;border-collapse:collapse;font-size:14px}"
    "th,td{text-align:left;padding:12px 8px;border-bottom:1px solid var(--line);vertical-align:top}"
    "th{font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--text-subtle);font-weight:600}"
    "code{font-family:'Geist Mono',ui-monospace,Menlo,monospace;font-size:13px}"
    ".raw{margin-top:8px;color:var(--text-subtle)}"
    ".swatch{display:inline-block;width:40px;height:24px;border-radius:4px;"
    "border:1px solid rgba(0,0,0,.08);vertical-align:middle;margin-right:8px}"
    ".bar{display:inline-block;height:12px;border-radius:2px;background:var(--text-subtle);vertical-align:middle;margin-right:8px;max-width:100%}"
    ".tile{display:inline-block;width:48px;height:48px;border-radius:4px;background:var(--surface-raised);"
    "vertical-align:middle;margin-right:8px}"
    ".fill{display:inline-block;width:48px;height:24px;border-radius:4px;background:var(--text-default);"
    "vertical-align:middle;margin-right:8px}"
    ".sample{display:inline-block;vertical-align:middle;margin-right:8px}"
    "@media (max-width:900px){"
    ".band{padding:40px 16px}h3{font-size:28px}h1{font-size:32px;margin-left:16px}h2.part{font-size:26px}"
    "thead{display:none}tr{display:block;border-bottom:1px solid var(--line);padding:8px 0}"
    "td,th{display:block;border:0;padding:4px 0}}"
)


def sample_html(token: Token, index: Index) -> str:
    """The sample shown in the Value cell: the token applied to a neutral sample, or empty."""
    resolved, _ = resolve(token.value, index)
    raw = display_value(token, index)

    if token.type == "color":
        hex_value = color_hex(index, token)
        return f'<span class="swatch" style="background:{esc(hex_value)}"></span>' if hex_value else ""

    if token.type == "shadow" and isinstance(resolved, dict):
        zero = {"value": 0, "unit": "px"}
        dims = []
        for key in ("offsetX", "offsetY", "blur", "spread"):
            member, _ = resolve(resolved.get(key, zero), index)
            dims.append(dimension_px(member))
        if None not in dims:
            ox, oy, bl, sp = (f"{d:g}px" for d in dims)
            return f'<span class="tile" style="box-shadow:{ox} {oy} {bl} {sp} rgba(0,0,0,.15)"></span>'
        return ""

    if token.path.startswith("opacity.") and isinstance(resolved, (int, float)) and not isinstance(resolved, bool):
        return f'<span class="fill" style="opacity:{float(resolved):g}"></span>'

    if token.type == "fontFamily":
        family = raw.split(",")[0].strip().strip("\"'")
        return f'<span class="sample" style="font-family:{esc(family)}">Aa Bb 123</span>'

    px = dimension_px(resolved)
    if px is not None and token.path.startswith("font.size"):
        return f'<span class="sample" style="font-size:{px:g}px">Aa Bb 123</span>'
    if px is not None and token.type == "dimension":
        return f'<span class="bar" style="width:{min(px, 320):g}px"></span>'

    ms = duration_ms(resolved)
    if ms is not None and token.type == "duration":
        return f'<span class="bar" style="width:{min(ms, 600) / 600 * 240:.0f}px"></span>'
    return ""


def definition_html(desc: str) -> str:
    paragraphs = split_paragraphs(desc)
    if not paragraphs:
        return "<p>-</p>"
    out = [f'<p class="lead">{esc(paragraphs[0])}</p>']
    out.extend(f"<p>{esc(p)}</p>" for p in paragraphs[1:])
    return "".join(out)


def build_html(index: Index, parts: List[str]) -> Dict[str, str]:
    out = [
        "<!DOCTYPE html>",
        '<html lang="en"><head><meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1">',
        "<title>Design tokens</title>",
        f"<style>{HTML_STYLE}</style></head><body><main>",
        "<h1>Design tokens</h1>",
        "<nav>" + "".join(f'<a href="#{p}">{PART_TITLES[p]}</a>' for p in parts) + "</nav>",
        '<div class="content">',
    ]
    for part in parts:
        out.append(f'<section id="{part}"><h2 class="part">{PART_TITLES[part]}</h2>')
        for category, tokens in group_by_category(index, part).items():
            title = esc(category.replace("-", " ").title())
            desc = index.groups.get((part, category), "")
            lc = index.lifecycle.get((part, category))
            if lc:
                ver, st = esc(lc["version"]), esc(lc["status"])
                heading = (
                    f'<div class="title-row"><h3>{title}</h3>'
                    f'<span class="status" data-version="{ver}" data-status="{st}">v{ver} · {st}</span></div>'
                )
            else:
                heading = f"<h3>{title}</h3>"
            out.append('<article class="page">')
            out.append(f'<header class="band"><p class="overline">{PART_OVERLINE[part]}</p>{heading}</header>')
            out.append(f'<div class="def"><p class="overline">Definition</p>{definition_html(desc)}</div>')
            out.append('<div class="tokens"><p class="overline">Tokens</p>')
            out.append("<table><thead><tr><th>Token</th><th>Value</th><th>Meaning</th></tr></thead><tbody>")
            for token in tokens:
                out.append(
                    f"<tr><td><code>{esc(token.path)}</code></td>"
                    f'<td>{sample_html(token, index)}<div class="raw"><code>{esc(display_value(token, index))}</code></div></td>'
                    f"<td>{esc(meaning_of(token))}</td></tr>"
                )
            out.append("</tbody></table></div></article>")
        out.append("</section>")
    out.append("</div></main></body></html>")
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
