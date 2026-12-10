#!/usr/bin/env python3
"""Check that component Tokens tables match the token build and each other.

Three sources are compared, read-only:
  source    built token files (dist/json/<light>.json and <dark>.json), flattened to dotted names
  template  .agents/templates/components/component-*.html, rows of the table aria-label="Tokens"
  figma     optional JSON exported from Figma with use_figma (read-only): a list of
            {"component": "Button", "token": "background.brand", "light": "#285A8D", "dark": "#84AFDD"}

Checks:
  template vs source: hex values of every row that has a leaf in the build
  figma vs template:  hex values of every row (matched by component and token name)
  figma vs source:    hex values of every row that has a leaf in the build

Rows that name a group (no leaf in the build) are counted, not compared.
Exit status 0 when nothing differs, 1 when at least one difference is found, 2 on bad input.

Standard library only. Python 3.9+.
"""

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Dict, List, Optional, Tuple

HEX = re.compile(r"#[0-9A-Fa-f]{6}")
TABLE = re.compile(r'aria-label="Tokens"(.*?)</table>', re.S)
ROW = re.compile(r"<tr>(.*?)</tr>", re.S)
CELL = re.compile(r"<td(?: [^>]*)?>(.*?)</td>", re.S)
CODE = re.compile(r"<code>(.*?)</code>", re.S)
TAG = re.compile(r"<[^>]+>")


def flatten(tree: dict) -> Dict[str, str]:
    """Return {dotted.name: hex or raw JSON} for every leaf that has a $value."""
    out: Dict[str, str] = {}

    def walk(node, path: str) -> None:
        if isinstance(node, dict):
            if "$value" in node:
                value = node["$value"]
                out[path] = value.get("hex", "") if isinstance(value, dict) else json.dumps(value)
                return
            for key, child in node.items():
                if key == "$root":
                    walk(child, path)
                elif not key.startswith("$"):
                    walk(child, f"{path}.{key}" if path else key)

    walk(tree, "")
    return out


def load_source(path: Path) -> Dict[str, str]:
    return flatten(json.loads(path.read_text(encoding="utf-8")))


DIM = re.compile(r"(\d+(?:\.\d+)?)\s*(px|ms)\b")


def hexes(text: str) -> List[str]:
    return [h.upper() for h in HEX.findall(text)]


def norm_text(text: str) -> str:
    """Normalise a template or Figma value: hex list or dimension list, '' when neither."""
    found = hexes(text)
    if found:
        return ",".join(found)
    dims = [f"{float(n):g}{unit}" for n, unit in DIM.findall(text)]
    return ",".join(dims)


def norm_source(value: str) -> str:
    """Normalise a built token value: hex, or {value, unit} written as JSON by flatten()."""
    if value.startswith("#"):
        return value.upper()
    try:
        parsed = json.loads(value)
    except (TypeError, ValueError):
        return ""
    if isinstance(parsed, dict) and "unit" in parsed and "value" in parsed:
        return f"{float(parsed['value']):g}{parsed['unit']}"
    return ""


def cell_value(cell_html: str) -> str:
    """Value of a cell: the sw-v label when present, otherwise the cell text."""
    labels = re.findall(r'sw-v[^>]*>([^<]+)<', cell_html)
    source = " ".join(labels) if labels else TAG.sub(" ", cell_html)
    return norm_text(source)


def parse_templates(folder: Path) -> List[dict]:
    rows = []
    for file in sorted(folder.glob("component-*.html")):
        component = file.stem.replace("component-", "")
        html = file.read_text(encoding="utf-8")
        table = TABLE.search(html)
        if not table:
            continue
        for row in ROW.finditer(table.group(1)):
            cells = CELL.findall(row.group(1))
            code = CODE.search(row.group(1))
            if not code or len(cells) < 4:
                continue
            token = TAG.sub("", code.group(1)).strip()
            if token in ("—", "-", ""):
                continue
            rows.append({
                "component": component,
                "token": token,
                "light": cell_value(cells[1]),
                "dark": cell_value(cells[2]),
                "meaning": TAG.sub("", cells[3]).strip(),
            })
    return rows


def norm_component(name: str) -> str:
    return re.sub(r"\s+", "-", name.strip().lower())


def base_token(token: str) -> str:
    """Token name without a trailing description, for example 'icon.inverse (on)'."""
    return token.split(" ")[0].rstrip(",;")


def load_figma(path: Path) -> List[dict]:
    data = json.loads(path.read_text(encoding="utf-8"))
    rows = []
    for item in data:
        rows.append({
            "component": norm_component(item["component"]),
            "token": base_token(item["token"]),
            "light": norm_text(item.get("light", "")),
            "dark": norm_text(item.get("dark", "")),
        })
    return rows


def compare_rows(label: str, rows: List[dict], expected: List[dict], diffs: List[str]) -> Tuple[int, int]:
    """Compare rows with expected rows by component and token. Return (compared, unmatched)."""
    index = {(r["component"], base_token(r["token"])): r for r in expected}
    compared = unmatched = 0
    for row in rows:
        ref = index.get((row["component"], base_token(row["token"])))
        if ref is None:
            unmatched += 1
            continue
        compared += 1
        for side in ("light", "dark"):
            if row[side] and ref[side] and row[side] != ref[side]:
                diffs.append(f"{label} {row['component']} {row['token']} {side}: {row[side]} != {ref[side]}")
    return compared, unmatched


def attach_source(rows: List[dict], light: Dict[str, str], dark: Dict[str, str]) -> Tuple[List[dict], int]:
    """Return rows with their built hex values. Rows that name a group (no leaf) are counted."""
    out, groups = [], 0
    for row in rows:
        name = base_token(row["token"])
        if name not in light and name not in dark:
            groups += 1
            continue
        out.append({
            "component": row["component"],
            "token": name,
            "light": norm_source(light.get(name, "")),
            "dark": norm_source(dark.get(name, "")),
        })
    return out, groups


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--dist-dir", default="dist/json", help="folder with the built token JSON files")
    parser.add_argument("--light", default="light-sea.json", help="light build file name inside --dist-dir")
    parser.add_argument("--dark", default="dark-sea.json", help="dark build file name inside --dist-dir")
    parser.add_argument("--templates", default=".agents/templates/components", help="folder with component templates")
    parser.add_argument("--figma", help="optional JSON exported from Figma (read-only)")
    args = parser.parse_args(argv)

    dist = Path(args.dist_dir)
    light_path, dark_path = dist / args.light, dist / args.dark
    templates_path = Path(args.templates)
    for required in (light_path, dark_path):
        if not required.is_file():
            print(f"error: build file not found: {required}", file=sys.stderr)
            return 2
    if not templates_path.is_dir():
        print(f"error: templates folder not found: {templates_path}", file=sys.stderr)
        return 2

    light = load_source(light_path)
    dark = load_source(dark_path)
    templates = parse_templates(templates_path)
    template_src, template_groups = attach_source(templates, light, dark)

    diffs: List[str] = []
    checked_tpl_src, _ = compare_rows("template vs source", templates, template_src, diffs)
    summary = {
        "template_rows": len(templates),
        "template_rows_checked_against_source": checked_tpl_src,
        "template_group_rows_not_checked": template_groups,
    }

    if args.figma:
        figma_path = Path(args.figma)
        if not figma_path.is_file():
            print(f"error: figma file not found: {figma_path}", file=sys.stderr)
            return 2
        figma = load_figma(figma_path)
        _, f_unmatched = compare_rows("figma vs template", figma, templates, diffs)
        figma_src, figma_groups = attach_source(figma, light, dark)
        checked_fig_src, _ = compare_rows("figma vs source", figma, figma_src, diffs)
        summary.update({
            "figma_rows": len(figma),
            "figma_rows_without_template_match": f_unmatched,
            "figma_rows_checked_against_source": checked_fig_src,
            "figma_group_rows_not_checked": figma_groups,
        })

    summary["differences"] = len(diffs)
    print(json.dumps(summary, indent=2))
    for line in diffs:
        print(line)
    return 1 if diffs else 0


if __name__ == "__main__":
    sys.exit(main())
