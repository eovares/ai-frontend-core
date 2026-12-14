#!/usr/bin/env python3
"""Mirror and verify WAI-ARIA 1.2 (principal), WAI-ARIA 1.3 (draft/support), and APG references.

Usage:
  sync_aria.py --verify
      Offline: confirm references/{wai-aria-1.2,wai-aria-1.3,general,patterns,practices}/
      match their SOURCE.json manifests and are indexed in SKILL.md. Exits 1 on drift.

  sync_aria.py --build [--apg-dir DIR] [--aria12 HTML] [--aria13 HTML] [--overview HTML]
      Rebuild references/ from local checkouts/HTML or fetch from W3C/GitHub if omitted.

Output files under references/ are read-only mirrors; never edit them by hand.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.parse
import urllib.request
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REFERENCES = ROOT / "references"
SKILL = ROOT / "SKILL.md"

ARIA12_URL = "https://www.w3.org/TR/wai-aria-1.2/"
ARIA13_URL = "https://www.w3.org/TR/wai-aria-1.3/"
OVERVIEW_URL = "https://www.w3.org/WAI/standards-guidelines/aria/"
APG_REPO = "https://github.com/w3c/aria-practices.git"

VOID = {
    "area", "base", "br", "col", "embed", "hr", "img", "input", "link",
    "meta", "source", "track", "wbr",
}
BLOCK = {
    "address", "article", "aside", "blockquote", "dd", "details", "div", "dl",
    "dt", "figure", "figcaption", "h1", "h2", "h3", "h4", "h5", "h6", "hr",
    "li", "main", "ol", "p", "pre", "section", "summary", "table", "ul",
}
SKIP_TAGS = {"script", "style", "noscript", "svg", "template"}


class Node:
    def __init__(self, tag: str, attrs: dict[str, str], parent: "Node | None"):
        self.tag = tag
        self.attrs = attrs
        self.parent = parent
        self.children: list[Node | str] = []

    @property
    def classes(self) -> set[str]:
        return set(self.attrs.get("class", "").split())

    def walk(self):
        yield self
        for child in self.children:
            if isinstance(child, Node):
                yield from child.walk()

    def text(self) -> str:
        if self.tag in SKIP_TAGS:
            return ""
        return "".join(
            c if isinstance(c, str) else c.text()
            for c in self.children
        )


class Tree(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Node("root", {}, None)
        self.current = self.root

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]):
        if tag in BLOCK and self.current.tag == "p":
            self.current = self.current.parent or self.root
        node = Node(tag, {k: v or "" for k, v in attrs}, self.current)
        self.current.children.append(node)
        if tag not in VOID:
            self.current = node

    def handle_startendtag(self, tag: str, attrs: list[tuple[str, str | None]]):
        self.current.children.append(
            Node(tag, {k: v or "" for k, v in attrs}, self.current)
        )

    def handle_endtag(self, tag: str):
        cur = self.current
        while cur and cur.tag != "root":
            if cur.tag == tag:
                self.current = cur.parent or self.root
                return
            cur = cur.parent

    def handle_data(self, data: str):
        self.current.children.append(data)


def parse_html(html_text: str) -> Node:
    parser = Tree()
    parser.feed(html_text)
    parser.close()
    return parser.root


def collapse_ws(text: str) -> str:
    return re.sub(r"[ \t\r\n]+", " ", text)


def is_skipped_chrome(node: Node) -> bool:
    if node.tag in SKIP_TAGS:
        return True
    if node.attrs.get("id") in ("toc", "respec-ui"):
        return True
    if node.tag == "div" and ("head" in node.classes or "header-wrapper" in node.classes and False):
        return False
    if node.tag == "nav" and node.attrs.get("id") == "toc":
        return True
    if "self-link" in node.classes or "permalink" in node.classes:
        return True
    return False


def render_inline(nodes: list[Node | str], base_url: str = "") -> str:
    parts: list[str] = []
    for child in nodes:
        if isinstance(child, str):
            parts.append(collapse_ws(child))
            continue
        if is_skipped_chrome(child):
            continue
        t = child.tag
        if t == "br":
            parts.append("  \n")
        elif t in ("code", "kbd", "var", "samp"):
            txt = collapse_ws(child.text()).strip()
            if txt:
                parts.append(f"`{txt}`")
        elif t in ("strong", "b"):
            inner = render_inline(child.children, base_url).strip()
            if inner:
                parts.append(f"**{inner}**")
        elif t in ("em", "i", "dfn"):
            inner = render_inline(child.children, base_url).strip()
            if inner:
                parts.append(f"*{inner}*")
        elif t == "a":
            inner = render_inline(child.children, base_url).strip()
            href = child.attrs.get("href", "").strip()
            if inner and href:
                if base_url and not urllib.parse.urlparse(href).scheme:
                    href = urllib.parse.urljoin(base_url, href)
                parts.append(f"[{inner}]({href})")
            elif inner:
                parts.append(inner)
        elif t == "img":
            alt = child.attrs.get("alt", "").strip()
            if alt:
                parts.append(f"[Image: {alt}]")
        else:
            parts.append(render_inline(child.children, base_url))
    return "".join(parts)


def render_table(table: Node, base_url: str = "") -> str:
    rows: list[list[str]] = []
    for n in table.walk():
        if n.tag == "tr":
            # Only direct rows of this table (avoid nested tables flattening badly)
            parent_tbl = n.parent
            while parent_tbl and parent_tbl.tag != "table":
                parent_tbl = parent_tbl.parent
            if parent_tbl is not table:
                continue
            cells: list[str] = []
            for c in n.children:
                if isinstance(c, Node) and c.tag in ("th", "td"):
                    cell_txt = render_inline(c.children, base_url).strip()
                    cell_txt = re.sub(r"\s+", " ", cell_txt).replace("|", "\\|")
                    cells.append(cell_txt)
            if cells:
                rows.append(cells)
    if not rows:
        return ""
    ncols = max(len(r) for r in rows)
    norm_rows = [r + [""] * (ncols - len(r)) for r in rows]
    lines = [
        "| " + " | ".join(norm_rows[0]) + " |",
        "| " + " | ".join(["---"] * ncols) + " |",
    ]
    for r in norm_rows[1:]:
        lines.append("| " + " | ".join(r) + " |")
    return "\n".join(lines) + "\n\n"


def render_list(lst: Node, indent: int = 0, base_url: str = "") -> str:
    ordered = lst.tag == "ol"
    out: list[str] = []
    idx = 1
    for c in lst.children:
        if not isinstance(c, Node) or c.tag != "li":
            continue
        prefix = "  " * indent + (f"{idx}. " if ordered else "- ")
        idx += 1
        inline_buf: list[Node | str] = []
        nested_blocks: list[str] = []
        for sub in c.children:
            if isinstance(sub, Node) and sub.tag in ("ul", "ol"):
                nested_blocks.append(render_list(sub, indent + 1, base_url).rstrip())
            elif isinstance(sub, Node) and sub.tag == "pre":
                code = sub.text().strip("\n")
                nested_blocks.append(f"\n{'  ' * (indent + 1)}```\n{code}\n{'  ' * (indent + 1)}```")
            elif isinstance(sub, Node) and sub.tag == "p":
                txt = render_inline(sub.children, base_url).strip()
                if txt:
                    if inline_buf:
                        inline_buf.append(" ")
                    inline_buf.append(txt)
            else:
                inline_buf.append(sub)
        head = re.sub(r" +", " ", render_inline(inline_buf, base_url)).strip()
        out.append(f"{prefix}{head}")
        for nb in nested_blocks:
            out.append(nb)
    return "\n".join(out) + "\n\n"


def render_dl(dl: Node, base_url: str = "") -> str:
    out: list[str] = []
    for c in dl.children:
        if not isinstance(c, Node):
            continue
        if c.tag == "dt":
            txt = re.sub(r" +", " ", render_inline(c.children, base_url)).strip()
            if txt:
                out.append(f"- **{txt}**")
        elif c.tag == "dd":
            txt = re.sub(r" +", " ", render_inline(c.children, base_url)).strip()
            if txt:
                out.append(f"  {txt}")
    return "\n".join(out) + "\n\n" if out else ""


def render_blocks(nodes: list[Node | str], base_url: str = "", heading_offset: int = 0) -> str:
    out: list[str] = []
    inline_acc: list[Node | str] = []

    def flush_inline():
        if not inline_acc:
            return
        txt = re.sub(r" +", " ", render_inline(inline_acc, base_url)).strip()
        inline_acc.clear()
        if txt:
            out.append(txt + "\n\n")

    for child in nodes:
        if isinstance(child, str):
            if child.strip():
                inline_acc.append(child)
            continue
        if is_skipped_chrome(child):
            continue
        t = child.tag
        if t in ("h1", "h2", "h3", "h4", "h5", "h6"):
            flush_inline()
            lvl = min(6, max(1, int(t[1]) + heading_offset))
            txt = re.sub(r"\s+", " ", render_inline(child.children, base_url)).strip()
            if txt:
                out.append(f"{'#' * lvl} {txt}\n\n")
        elif t == "p":
            flush_inline()
            txt = re.sub(r" +", " ", render_inline(child.children, base_url)).strip()
            if txt:
                out.append(txt + "\n\n")
        elif t in ("ul", "ol"):
            flush_inline()
            out.append(render_list(child, 0, base_url))
        elif t == "dl":
            flush_inline()
            out.append(render_dl(child, base_url))
        elif t == "table":
            flush_inline()
            out.append(render_table(child, base_url))
        elif t == "pre":
            flush_inline()
            code = child.text().strip("\n")
            out.append(f"```\n{code}\n```\n\n")
        elif t == "blockquote":
            flush_inline()
            inner = render_blocks(child.children, base_url, heading_offset).strip()
            if inner:
                quoted = "\n".join(f"> {ln}" if ln else ">" for ln in inner.splitlines())
                out.append(quoted + "\n\n")
        elif t == "hr":
            flush_inline()
            out.append("---\n\n")
        elif t in ("section", "div", "article", "main", "aside", "details", "figure", "figcaption", "header"):
            flush_inline()
            out.append(render_blocks(child.children, base_url, heading_offset))
        elif t == "summary":
            flush_inline()
            txt = re.sub(r" +", " ", render_inline(child.children, base_url)).strip()
            if txt:
                out.append(f"**{txt}**\n\n")
        else:
            inline_acc.append(child)

    flush_inline()
    return "".join(out)


def clean_markdown(md: str) -> str:
    md = re.sub(r"\n{3,}", "\n\n", md)
    return md.strip() + "\n"


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def write_readonly_tree(target_dir: Path, files: dict[str, str], manifest: dict) -> None:
    if target_dir.exists():
        for p in target_dir.rglob("*"):
            if p.is_file():
                os.chmod(p, 0o644)
        shutil.rmtree(target_dir)
    target_dir.mkdir(parents=True, exist_ok=True)

    file_hashes: dict[str, str] = {}
    for rel, content in sorted(files.items()):
        dest = target_dir / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        raw = content.encode("utf-8")
        dest.write_bytes(raw)
        os.chmod(dest, 0o444)
        file_hashes[rel] = sha256_bytes(raw)

    manifest["files"] = file_hashes
    mpath = target_dir / "SOURCE.json"
    mbytes = (json.dumps(manifest, indent=2) + "\n").encode("utf-8")
    mpath.write_bytes(mbytes)
    os.chmod(mpath, 0o444)


def find_node(root: Node, predicate) -> Node | None:
    for n in root.walk():
        if predicate(n):
            return n
    return None


def find_all(root: Node, predicate) -> list[Node]:
    return [n for n in root.walk() if predicate(n)]


def extract_respec_sections(html_path: Path, version_label: str, base_url: str) -> tuple[dict[str, str], str]:
    raw_bytes = html_path.read_bytes()
    html_hash = sha256_bytes(raw_bytes)
    root = parse_html(raw_bytes.decode("utf-8", errors="replace"))

    title_node = find_node(root, lambda n: n.tag == "title")
    title = collapse_ws(title_node.text()).strip() if title_node else version_label
    head_div = find_node(root, lambda n: n.tag == "div" and "head" in n.classes)
    notice_body = f"# {title}\n\nSource: {base_url}\n\n"
    if head_div:
        notice_body += clean_markdown(render_blocks(head_div.children, base_url))

    # Top-level sections: <section id="..."> whose direct or header-wrapper child is <h2>
    sections: list[tuple[str, Node]] = []
    for sec in find_all(root, lambda n: n.tag == "section" and bool(n.attrs.get("id"))):
        # Check if it has an h2 directly or inside <div class="header-wrapper">
        has_h2 = False
        for c in sec.children:
            if isinstance(c, Node) and c.tag == "h2":
                has_h2 = True
                break
            if isinstance(c, Node) and c.tag == "div" and "header-wrapper" in c.classes:
                if any(isinstance(gc, Node) and gc.tag == "h2" for gc in c.children):
                    has_h2 = True
                    break
        if has_h2:
            sections.append((sec.attrs["id"], sec))

    files: dict[str, str] = {"NOTICE.md": clean_markdown(notice_body)}
    for sid, sec in sections:
        slug = re.sub(r"[^a-zA-Z0-9._-]+", "-", sid).strip("-")
        md = clean_markdown(render_blocks(sec.children, base_url, heading_offset=0))
        files[f"{slug}.md"] = md

    return files, html_hash


def convert_apg_html(html_path: Path, source_url: str, heading_offset: int = 0) -> str:
    root = parse_html(html_path.read_text(encoding="utf-8", errors="replace"))
    main = find_node(root, lambda n: n.tag == "main") or find_node(root, lambda n: n.tag == "body") or root
    body = clean_markdown(render_blocks(main.children, source_url, heading_offset=heading_offset))
    return f"<!-- Source: {source_url} -->\n\n{body}"


def build_all(apg_dir: Path, aria12_html: Path, aria13_html: Path, overview_html: Path) -> None:
    apg_commit = subprocess.check_output(
        ["git", "-C", str(apg_dir), "rev-parse", "HEAD"], text=True
    ).strip()

    # 1. WAI-ARIA 1.2 (Principal / Default)
    files12, hash12 = extract_respec_sections(aria12_html, "WAI-ARIA 1.2", ARIA12_URL)
    write_readonly_tree(
        REFERENCES / "wai-aria-1.2",
        files12,
        {
            "version": "1.2",
            "role": "principal",
            "status": "W3C Recommendation 06 June 2023",
            "url": ARIA12_URL,
            "source_sha256": hash12,
        },
    )
    print(f"[OK] wai-aria-1.2: {len(files12)} files")

    # 2. WAI-ARIA 1.3 (Support / Draft)
    files13, hash13 = extract_respec_sections(aria13_html, "WAI-ARIA 1.3", ARIA13_URL)
    write_readonly_tree(
        REFERENCES / "wai-aria-1.3",
        files13,
        {
            "version": "1.3",
            "role": "support-draft",
            "status": "W3C Working Draft 04 June 2026",
            "url": ARIA13_URL,
            "source_sha256": hash13,
        },
    )
    print(f"[OK] wai-aria-1.3: {len(files13)} files")

    # 3. APG General + WAI-ARIA Overview
    ov_root = parse_html(overview_html.read_text(encoding="utf-8", errors="replace"))
    ov_main = find_node(ov_root, lambda n: n.tag == "main") or ov_root
    ov_md = f"<!-- Source: {OVERVIEW_URL} -->\n\n" + clean_markdown(
        render_blocks(ov_main.children, OVERVIEW_URL)
    )
    general_map = {
        "aria-overview.md": ov_md,
        "apg-home.md": convert_apg_html(apg_dir / "content" / "apg-home.html", "https://www.w3.org/WAI/ARIA/apg/"),
        "introduction.md": convert_apg_html(apg_dir / "content" / "about" / "introduction" / "introduction.html", "https://www.w3.org/WAI/ARIA/apg/about/introduction/"),
        "patterns-index.md": convert_apg_html(apg_dir / "content" / "patterns" / "patterns.html", "https://www.w3.org/WAI/ARIA/apg/patterns/"),
        "practices-index.md": convert_apg_html(apg_dir / "content" / "practices" / "practices.html", "https://www.w3.org/WAI/ARIA/apg/practices/"),
        "example-index.md": convert_apg_html(apg_dir / "content" / "index" / "index.html", "https://www.w3.org/WAI/ARIA/apg/example-index/"),
        "about.md": convert_apg_html(apg_dir / "content" / "about" / "about.html", "https://www.w3.org/WAI/ARIA/apg/about/"),
        "aria-basics.md": convert_apg_html(apg_dir / "content" / "about" / "aria-basics" / "aria-basics.html", "https://www.w3.org/WAI/ARIA/apg/about/aria-basics/"),
    }
    write_readonly_tree(
        REFERENCES / "general",
        general_map,
        {
            "source": "W3C WAI-ARIA Overview & APG General",
            "apg_repository": APG_REPO,
            "apg_commit": apg_commit,
            "overview_url": OVERVIEW_URL,
        },
    )
    print(f"[OK] general: {len(general_map)} files")

    # 4. APG Patterns (30 patterns + embedded example documentation)
    patterns_dir = apg_dir / "content" / "patterns"
    pattern_files: dict[str, str] = {}
    for pdir in sorted(patterns_dir.iterdir()):
        if not pdir.is_dir():
            continue
        pname = pdir.name
        main_html = pdir / f"{pname}-pattern.html"
        if not main_html.exists():
            htmls = sorted(pdir.glob("*.html"))
            if not htmls:
                continue
            main_html = htmls[0]
        pat_url = f"https://www.w3.org/WAI/ARIA/apg/patterns/{pname}/"
        parts = [convert_apg_html(main_html, pat_url)]

        ex_dir = pdir / "examples"
        if ex_dir.is_dir():
            ex_htmls = sorted(ex_dir.glob("*.html"))
            if ex_htmls:
                parts.append("\n---\n\n## Pattern Examples\n")
                for ex in ex_htmls:
                    ex_slug = ex.stem
                    if pname == "landmarks":
                        ex_url = f"https://www.w3.org/WAI/ARIA/apg/patterns/landmarks/examples/{ex.name}"
                    else:
                        ex_url = f"https://www.w3.org/WAI/ARIA/apg/patterns/{pname}/examples/{ex_slug}/"
                    parts.append(convert_apg_html(ex, ex_url, heading_offset=2))
        pattern_files[f"{pname}.md"] = clean_markdown("\n".join(parts))

    write_readonly_tree(
        REFERENCES / "patterns",
        pattern_files,
        {
            "source": "W3C ARIA Authoring Practices Guide (APG) Patterns & Examples",
            "repository": APG_REPO,
            "commit": apg_commit,
        },
    )
    print(f"[OK] patterns: {len(pattern_files)} files")

    # 5. APG Practices (8 practices)
    practices_dir = apg_dir / "content" / "practices"
    practice_files: dict[str, str] = {}
    for prdir in sorted(practices_dir.iterdir()):
        if not prdir.is_dir():
            continue
        prname = prdir.name
        htmls = sorted(prdir.glob("*.html"))
        if not htmls:
            continue
        pr_url = f"https://www.w3.org/WAI/ARIA/apg/practices/{prname}/"
        practice_files[f"{prname}.md"] = clean_markdown(convert_apg_html(htmls[0], pr_url))

    write_readonly_tree(
        REFERENCES / "practices",
        practice_files,
        {
            "source": "W3C ARIA Authoring Practices Guide (APG) Practices",
            "repository": APG_REPO,
            "commit": apg_commit,
        },
    )
    print(f"[OK] practices: {len(practice_files)} files")


def verify_all() -> int:
    if not SKILL.exists():
        print(f"[ERROR] Missing {SKILL}", file=sys.stderr)
        return 1
    skill_text = SKILL.read_text(encoding="utf-8")

    groups = ("wai-aria-1.2", "wai-aria-1.3", "general", "patterns", "practices")
    total_files = 0
    errors: list[str] = []

    for grp in groups:
        gdir = REFERENCES / grp
        mpath = gdir / "SOURCE.json"
        if not mpath.exists():
            errors.append(f"Missing manifest: {mpath}")
            continue
        manifest = json.loads(mpath.read_text(encoding="utf-8"))
        expected = manifest.get("files", {})
        actual_files = {
            p.relative_to(gdir).as_posix()
            for p in gdir.rglob("*")
            if p.is_file() and p.name != "SOURCE.json"
        }
        if set(expected.keys()) != actual_files:
            missing = sorted(set(expected.keys()) - actual_files)
            extra = sorted(actual_files - set(expected.keys()))
            errors.append(f"{grp}: file set mismatch (missing={missing}, extra={extra})")
            continue
        for rel, exp_hash in sorted(expected.items()):
            fpath = gdir / rel
            got_hash = sha256_bytes(fpath.read_bytes())
            if got_hash != exp_hash:
                errors.append(f"{grp}/{rel}: SHA-256 mismatch")
            ref_link = f"references/{grp}/{rel}"
            if rel != "NOTICE.md" and ref_link not in skill_text:
                errors.append(f"{ref_link}: not indexed in SKILL.md")
            total_files += 1

    if errors:
        for e in errors:
            print(f"[ERROR] {e}", file=sys.stderr)
        return 1

    print(f"[OK] Verified {total_files} reference files across {len(groups)} groups (manifests + SKILL.md index).")
    return 0


def download_to(url: str, dest: Path) -> Path:
    req = urllib.request.Request(url, headers={"User-Agent": "ai-frontend-core-sync-aria/1.0"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        dest.write_bytes(resp.read())
    return dest


def main() -> int:
    parser = argparse.ArgumentParser(description="Sync and verify WAI-ARIA & APG references.")
    parser.add_argument("--verify", action="store_true", help="Offline verification of manifests and SKILL.md index.")
    parser.add_argument("--build", action="store_true", help="Build/rebuild references/ from local or remote sources.")
    parser.add_argument("--apg-dir", type=Path, help="Local checkout of w3c/aria-practices.")
    parser.add_argument("--aria12", type=Path, help="Local HTML of WAI-ARIA 1.2.")
    parser.add_argument("--aria13", type=Path, help="Local HTML of WAI-ARIA 1.3.")
    parser.add_argument("--overview", type=Path, help="Local HTML of WAI-ARIA Overview.")
    args = parser.parse_args()

    if args.verify:
        return verify_all()

    if args.build:
        with tempfile.TemporaryDirectory() as td:
            tpath = Path(td)
            apg_dir = args.apg_dir
            if not apg_dir:
                apg_dir = tpath / "aria-practices"
                subprocess.run(["git", "clone", "--depth", "1", APG_REPO, str(apg_dir)], check=True)
            aria12 = args.aria12 or download_to(ARIA12_URL, tpath / "aria12.html")
            aria13 = args.aria13 or download_to(ARIA13_URL, tpath / "aria13.html")
            overview = args.overview or download_to(OVERVIEW_URL, tpath / "overview.html")
            build_all(apg_dir, aria12, aria13, overview)
        return 0

    parser.print_help()
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
