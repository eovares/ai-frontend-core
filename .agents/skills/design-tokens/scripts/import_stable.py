#!/usr/bin/env python3
"""Convert the W3C Design Tokens 2025.10 Final Community Group Reports to Markdown.

Usage:
  import_stable.py            Rebuild references/2025.10/ from the W3C pages.
  import_stable.py --check    Convert in memory and report differences. Exits 1 on drift.

The page header and table of contents are dropped (title, editors and copyright
are kept in NOTICE.md). Everything else is converted: one file per top-level
section, with links, anchors, code blocks, examples, notes, tables and images.
Output files are read-only mirrors; never edit them by hand.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import urllib.error
import urllib.request
from html import escape
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit

VERSION = "2025.10"
MODULES = ("format", "color", "resolver")
OFFICIAL = "https://www.w3.org/community/reports/design-tokens/CG-FINAL-{}-20251028/"
SUPPORT = "https://www.designtokens.org/tr/2025.10/{}/"
TARGET = Path(__file__).resolve().parent.parent / "references" / VERSION
MANIFEST = TARGET / "SOURCE.json"

FRONT = ("abstract", "sotd", "conformance", "introduction")
BACK = ("issue-summary", "acknowledgements", "references")
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta",
        "source", "track", "wbr"}
BLOCK = {"address", "aside", "blockquote", "dd", "details", "div", "dl", "dt", "figure",
         "figcaption", "h1", "h2", "h3", "h4", "h5", "h6", "hr", "li", "ol", "p", "pre",
         "section", "table", "ul"}


class Node:
    def __init__(self, tag: str, attrs: dict[str, str], parent: "Node | None"):
        self.tag, self.attrs, self.parent = tag, attrs, parent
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
        return "".join(c if isinstance(c, str) else ("" if skipped(c) else c.text())
                       for c in self.children)


class Tree(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Node("root", {}, None)
        self.current = self.root

    def handle_starttag(self, tag, attrs):
        if tag in BLOCK and self.current.tag == "p":
            self.current = self.current.parent
        node = Node(tag, {k: v or "" for k, v in attrs}, self.current)
        self.current.children.append(node)
        if tag not in VOID:
            self.current = node

    def handle_startendtag(self, tag, attrs):
        self.current.children.append(Node(tag, {k: v or "" for k, v in attrs}, self.current))

    def handle_endtag(self, tag):
        node = self.current
        while node is not self.root and node.tag != tag:
            node = node.parent
        if node is not self.root:
            self.current = node.parent

    def handle_data(self, data):
        self.current.children.append(data)


def skipped(node: Node) -> bool:
    """Page chrome and generated UI that carries no specification content."""
    return (
        node.tag in {"script", "style", "dialog", "nav", "button"}
        or "dfn-panel" in node.classes
        # Heading self-links are empty; example and note labels ("Example 1") carry text.
        or ("self-link" in node.classes and not any(
            isinstance(c, Node) or c.strip() for c in node.children))
        or "head" in node.classes
        or node.attrs.get("id") in {"toc", "respec-ui"}
        or (node.tag == "div" and node.attrs.get("role") == "dialog")
    )


def slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def heading_of(section: Node) -> str:
    for node in section.walk():
        if re.fullmatch(r"h[1-6]", node.tag):
            title = "".join(
                c if isinstance(c, str) else ("" if "secno" in c.classes or skipped(c) else c.text())
                for c in node.children)
            return " ".join(title.split())
    return section.attrs.get("id", "section")


def split_sections(root: Node) -> list[tuple[str, list[Node]]]:
    """Group the top-level sections into (file name, sections) in document order."""
    body = next(n for n in root.walk() if n.tag == "body")
    top: list[Node] = []

    def collect(node: Node):
        for child in node.children:
            if not isinstance(child, Node) or skipped(child):
                continue
            if child.tag == "section":
                top.append(child)
            else:
                collect(child)

    collect(body)
    files: list[tuple[str, list[Node]]] = []
    for section in top:
        ident = section.attrs.get("id", "")
        title = heading_of(section)
        if ident in FRONT:
            name = "overview"
        elif ident in BACK or "appendix" in section.classes:
            name = "appendix"
        else:
            name = slug(title)
        for existing, members in files:
            if existing == name:
                members.append(section)
                break
        else:
            files.append((name, [section]))
    return files


class Renderer:
    def __init__(self, module: str, anchors: dict[str, dict[str, str]]):
        self.module = module
        self.anchors = anchors
        self.page = OFFICIAL.format(module)
        self.file = ""
        self.images: list[str] = []

    # -- links -------------------------------------------------------------
    def link(self, href: str) -> str:
        absolute = urljoin(self.page, href)
        parts = urlsplit(absolute)
        base = absolute.split("#")[0].rstrip("/")
        for module in MODULES:
            local = {OFFICIAL.format(module).rstrip("/"), SUPPORT.format(module).rstrip("/"),
                     f"https://www.designtokens.org/TR/2025.10/{module}"}
            if base in local:
                if not parts.fragment:
                    break
                name = self.anchors[module].get(parts.fragment)
                if name is None:
                    break
                if module != self.module:
                    return f"../{module}/{name}.md#{parts.fragment}"
                return f"#{parts.fragment}" if name == self.file else f"{name}.md#{parts.fragment}"
        # The reports also link to "<report>/<page>#anchor" paths that do not exist
        # on w3.org. Point those at the local file that holds the anchor.
        for module in MODULES:
            if parts.fragment and base.startswith(OFFICIAL.format(module)):
                name = self.anchors[module].get(parts.fragment)
                if name and module != self.module:
                    return f"../{module}/{name}.md#{parts.fragment}"
                if name:
                    return f"#{parts.fragment}" if name == self.file else f"{name}.md#{parts.fragment}"
        return absolute.replace(" ", "%20").replace("(", "%28").replace(")", "%29")

    # -- inline ------------------------------------------------------------
    def inline(self, node: Node | str) -> str:
        if isinstance(node, str):
            text = re.sub(r"\s+", " ", node)
            return re.sub(r"([\\`*\[\]<>])|(?<![A-Za-z0-9])(_)|(_)(?![A-Za-z0-9])",
                          lambda m: "\\" + m.group(0), text)
        if skipped(node):
            return ""
        anchor = f'<a id="{node.attrs["id"]}"></a>' if node.attrs.get("id") else ""
        tag = node.tag
        if tag == "br":
            return "<br>"
        if tag == "img":
            src = node.attrs.get("src", "")
            url = urljoin(self.page, src)
            if url.startswith(self.page):
                self.images.append(url)
                src = url.rsplit("/", 1)[1]
            return f'![{node.attrs.get("alt", "")}]({src})'
        if tag == "code":
            code = " ".join(node.text().split()) if node.text().strip() else node.text()
            fence = "``" if "`" in code else "`"
            pad = " " if "`" in code else ""
            return f"{anchor}{fence}{pad}{code}{pad}{fence}"
        inner = "".join(self.inline(c) for c in node.children)
        if tag in BLOCK:
            return f" {anchor}{inner} "
        if tag == "a" and node.attrs.get("href"):
            return f"{anchor}[{inner.strip()}]({self.link(node.attrs['href'])})" if inner.strip() else anchor
        if tag in {"strong", "b", "em", "i"} and inner.strip():
            mark = "**" if tag in {"strong", "b"} else "*"
            lead = inner[: len(inner) - len(inner.lstrip())]
            tail = inner[len(inner.rstrip()):]
            return f"{anchor}{lead}{mark}{inner.strip()}{mark}{tail}"
        if tag in {"sup", "sub"}:
            return f"{anchor}<{tag}>{inner}</{tag}>"
        return anchor + inner

    # -- raw HTML for tables Markdown cannot express -----------------------
    def raw(self, node: Node | str) -> str:
        if isinstance(node, str):
            return escape(node, quote=False)
        if skipped(node):
            return ""
        if node.tag == "pre":
            return f"<pre><code>{escape(node.text(), quote=False)}</code></pre>"
        keep = {k: v for k, v in node.attrs.items()
                if k in {"id", "href", "src", "alt", "rowspan", "colspan", "scope"}}
        if "href" in keep:
            keep["href"] = self.link(keep["href"])
        attrs = "".join(f' {k}="{escape(v)}"' for k, v in keep.items())
        if node.tag in VOID:
            return f"<{node.tag}{attrs}>"
        inner = "".join(self.raw(c) for c in node.children)
        return f"<{node.tag}{attrs}>{inner}</{node.tag}>"

    # -- blocks ------------------------------------------------------------
    def blocks(self, nodes: list[Node | str]) -> str:
        out: list[str] = []
        run: list[Node | str] = []

        def flush():
            text = "".join(self.inline(n) for n in run).strip()
            if text:
                text = re.sub(r"^(#{1,6}\s|[-+]\s|\d+(?=\.\s))", r"\\\1", text)
                out.append(re.sub(r" {2,}", " ", text))
            run.clear()

        for node in nodes:
            if isinstance(node, Node) and not skipped(node) and (
                    node.tag in BLOCK or any(d.tag in {"pre", "table"} for d in node.walk())):
                flush()
                rendered = self.block(node)
                if rendered:
                    out.append(rendered)
            elif not (isinstance(node, Node) and skipped(node)):
                run.append(node)
        flush()
        return "\n\n".join(out)

    def block(self, node: Node) -> str:
        tag = node.tag
        anchor = f'<a id="{node.attrs["id"]}"></a>\n\n' if node.attrs.get("id") else ""
        if re.fullmatch(r"h[1-6]", tag):
            text = "".join(self.inline(c) for c in node.children)
            return f"{anchor}{'#' * int(tag[1])} {' '.join(text.split())}"
        if tag == "pre":
            code = node.text().strip("\n")
            classes = set(node.classes)
            for child in node.walk():
                classes |= child.classes
            lang = next((c for c in ("jsonc", "json", "scss", "js", "css", "html") if c in classes), "")
            fence = "```" if "```" not in code else "````"
            return f"{anchor}{fence}{lang}\n{code}\n{fence}"
        if tag == "hr":
            return "---"
        if tag in {"ul", "ol"}:
            items, number = [], int(node.attrs.get("start", "1") or 1)
            for child in node.children:
                if not isinstance(child, Node) or child.tag != "li":
                    continue
                marker = f"{number}. " if tag == "ol" else "- "
                number += 1
                lid = f'<a id="{child.attrs["id"]}"></a>' if child.attrs.get("id") else ""
                body = self.blocks(child.children)
                if body.startswith(("```", "|", "<table", "#", ">")):
                    body = "\n\n" + body
                lines = (lid + body).split("\n")
                pad = " " * len(marker)
                items.append("\n".join([marker + lines[0]] + [pad + l if l else "" for l in lines[1:]]))
            return anchor + "\n".join(items)
        if tag == "table":
            return anchor + self.table(node)
        if tag == "dl":
            parts = []
            for child in node.children:
                if isinstance(child, Node) and child.tag in {"dt", "dd"}:
                    body = self.blocks(child.children)
                    cid = f'<a id="{child.attrs["id"]}"></a>' if child.attrs.get("id") else ""
                    if child.tag == "dt":
                        parts.append(f"{cid}**{body.replace('**', '')}**")
                    else:
                        parts.append("\n".join("> " + l if l else ">" for l in (cid + body).split("\n")))
            return anchor + "\n\n".join(parts)
        body = self.blocks(node.children)
        if not body:
            return anchor.strip()
        if tag in {"aside", "blockquote"} or node.classes & {"note", "issue", "ednote", "advisement"}:
            return anchor + "\n".join("> " + l if l else ">" for l in body.split("\n"))
        if tag == "figcaption":
            return f"{anchor}*{body}*"
        if tag == "dt":
            return f"{anchor}**{body}**"
        return anchor + body

    def table(self, table: Node) -> str:
        rows = [n for n in table.walk() if n.tag == "tr"]
        cells = [[c for c in r.children if isinstance(c, Node) and c.tag in {"th", "td"}] for r in rows]
        complex_table = any(
            c.attrs.get("rowspan") or c.attrs.get("colspan")
            or any(d.tag in {"pre", "ul", "ol", "table"} for d in c.walk())
            for row in cells for c in row
        ) or any(n.tag == "caption" for n in table.walk()) or not rows or any(
            c.tag != "th" for c in cells[0])
        if complex_table:
            # Blank lines would end the HTML block, so encode newlines inside <pre>.
            html = self.raw(table)
            html = re.sub(r"<pre>.*?</pre>", lambda m: m.group(0).replace("\n", "&#10;"), html, flags=re.S)
            return "\n".join(line for line in html.split("\n") if line.strip())
        width = max(len(r) for r in cells)
        lines = []
        for index, row in enumerate(cells):
            values = []
            for cell in row:
                text = "".join(self.inline(c) for c in cell.children)
                cid = f'<a id="{cell.attrs["id"]}"></a>' if cell.attrs.get("id") else ""
                values.append(cid + " ".join(text.split()).replace("|", "\\|"))
            values += [""] * (width - len(values))
            lines.append("| " + " | ".join(values) + " |")
            if index == 0:
                lines.append("|" + " --- |" * width)
        return "\n".join(lines)


def fetch(url: str) -> bytes:
    request = urllib.request.Request(url, headers={"User-Agent": "design-tokens-skill-importer"})
    with urllib.request.urlopen(request, timeout=60) as response:
        return response.read()


def parse(html: str) -> Node:
    tree = Tree()
    tree.feed(html)
    tree.close()
    return tree.root


def header_notice(root: Node) -> str:
    head = next((n for n in root.walk() if n.tag == "div" and "head" in n.classes), None)
    if head is None:
        return ""

    def full(node: Node) -> str:
        parts = []
        for child in node.children:
            if isinstance(child, str):
                parts.append(child)
            elif child.tag not in {"script", "style"}:
                parts.append(full(child) + ("\n" if child.tag in BLOCK else ""))
        return "".join(parts)

    lines = (" ".join(l.split()) for l in full(head).split("\n"))
    return "\n".join(f"{l}  " for l in lines if l)


def build(pages: dict[str, bytes]) -> tuple[dict[str, bytes], list[str]]:
    """Return ({path relative to TARGET: content}, image URLs)."""
    roots = {m: parse(p.decode("utf-8")) for m, p in pages.items()}
    layout = {m: split_sections(r) for m, r in roots.items()}
    anchors = {
        m: {n.attrs["id"]: name for name, sections in files for s in sections
            for n in s.walk() if n.attrs.get("id")}
        for m, files in layout.items()
    }
    output: dict[str, bytes] = {}
    images: list[str] = []
    notice = [f"# Notices for the {VERSION} reports", "",
              "Converted to Markdown from the W3C Final Community Group Reports. "
              "The text below is each report's own header, including copyright and license."]
    for module, files in layout.items():
        renderer = Renderer(module, anchors)
        for name, sections in files:
            renderer.file = name
            source = OFFICIAL.format(module)
            fragment = sections[0].attrs.get("id", "")
            body = renderer.blocks(sections)
            banner = (f"<!-- Design Tokens {module.title()} Module {VERSION}, Final Community Group "
                      f"Report 28 October 2025. Source: {source}#{fragment} . Read-only. -->")
            output[f"{module}/{name}.md"] = f"{banner}\n\n{body}\n".encode("utf-8")
        images += renderer.images
        notice += ["", f"## {module.title()}", "", f"Source: {OFFICIAL.format(module)}", "",
                   header_notice(roots[module])]
    output["NOTICE.md"] = ("\n".join(notice) + "\n").encode("utf-8")
    return output, images


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true", help="report differences without writing")
    args = parser.parse_args()

    try:
        pages = {m: fetch(OFFICIAL.format(m)) for m in MODULES}
        output, images = build(pages)
        for url in images:
            module = next(m for m in MODULES if url.startswith(OFFICIAL.format(m)))
            name = url.rsplit("/", 1)[1]
            try:
                output[f"{module}/{name}"] = fetch(url)
            except urllib.error.HTTPError as error:
                if error.code != 404:
                    raise
                # The W3C copy does not host this figure; the support mirror does.
                output[f"{module}/{name}"] = fetch(SUPPORT.format(module) + name)
                print(f"  note: {name} is missing on w3.org, taken from {SUPPORT.format(module)}")
    except (OSError, ValueError) as error:
        print(f"[ERROR] {error}", file=sys.stderr)
        return 2

    local = {p.relative_to(TARGET).as_posix() for p in TARGET.rglob("*")
             if p.is_file() and p != MANIFEST and not p.name.startswith(".")}
    changed = sorted(n for n in output if n not in local or (TARGET / n).read_bytes() != output[n])
    removed = sorted(local - set(output))
    for name in changed:
        print(f"  differs: {name}")
    for name in removed:
        print(f"  removed: {name}")
    if args.check:
        print("Drift detected." if changed or removed else "References match the W3C reports.")
        return 1 if changed or removed else 0

    for name in changed:
        path = TARGET / name
        path.parent.mkdir(parents=True, exist_ok=True)
        if path.exists():
            path.chmod(0o644)
        path.write_bytes(output[name])
    for name in removed:
        (TARGET / name).unlink()
    manifest = {
        "version": VERSION,
        "status": "Final Community Group Report, 28 October 2025",
        "official": {m: OFFICIAL.format(m) for m in MODULES},
        "support": {m: SUPPORT.format(m) for m in MODULES},
        "source_sha256": {m: hashlib.sha256(p).hexdigest() for m, p in pages.items()},
        "files": {n: hashlib.sha256(c).hexdigest() for n, c in sorted(output.items())},
    }
    if MANIFEST.exists():
        MANIFEST.chmod(0o644)
    MANIFEST.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    for path in TARGET.rglob("*"):
        if path.is_file():
            path.chmod(0o444)
    print(f"Wrote {len(output)} files to {TARGET}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
