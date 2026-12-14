#!/usr/bin/env python3
"""Check and fix relative Markdown links and plain docs/ paths across the repository.

Skips skills with origin: remote in .agents/registry.json.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path

MOVE_MAP: dict[str, str] = {
    "docs/agent-delivery-workflow-options.md": "docs/architecture/agent-delivery-workflow-options.md",
    "docs/agent-resources-catalog.md": "docs/reference/agent-resources-catalog.md",
    "docs/agent-resources-lifecycle.md": "docs/architecture/agent-resources-lifecycle.md",
    "docs/agent-skills-specification-guide.md": "docs/guides/agent-skills-specification-guide.md",
    "docs/ai-agents-strategy.md": "docs/architecture/ai-agents-strategy.md",
    "docs/ai-frontend-core-guide.md": "docs/guides/ai-frontend-core-guide.md",
    "docs/ai-tooling-project.md": "docs/product/ai-tooling-project.md",
    "docs/branch-protection-guide.md": "docs/guides/branch-protection-guide.md",
    "docs/chrome-devtools-mcp-guide.md": "docs/guides/chrome-devtools-mcp-guide.md",
    "docs/cross-repo-github-app-dispatch.md": "docs/architecture/cross-repo-github-app-dispatch.md",
    "docs/cross-repo-sdd-plan.md": "spec/cross-repo-sdd/plan.md",
    "docs/design-system-project.md": "docs/product/design-system-project.md",
    "docs/document-locations.md": ".agents/instructions/document-locations.md",
    "docs/figma-mcp-guide.md": "docs/guides/figma-mcp-guide.md",
    "docs/github-projects.md": "docs/reference/github-projects.md",
    "docs/hybrid-hierarchical-ai-platform-blueprint.md": "docs/architecture/hybrid-hierarchical-ai-platform-blueprint.md",
    "docs/openspec-usage-guide.md": "docs/guides/openspec-usage-guide.md",
    "docs/orca-daily-workflow.md": "docs/guides/orca-daily-workflow.md",
    "docs/orca-guide.md": "docs/guides/orca-guide.md",
    "docs/playwright-mcp-guide.md": "docs/guides/playwright-mcp-guide.md",
    "docs/sdd-spec-tracks.md": ".agents/instructions/sdd-spec-tracks.md",
    "docs/typescript-mcp-guide.md": "docs/archive/typescript-mcp-guide.md",
    "docs/universal-ai-blueprint.md": "docs/architecture/universal-ai-blueprint.md",
    "docs/vscode-profiles.md": "docs/reference/vscode-profiles.md",
}

SCOPE_PREFIXES = ("docs/", "spec/", ".agents/instructions/", ".github/")
SCOPE_FILES = {"AGENTS.md", "README.md", "CHANGELOG.md"}

IGNORED_DIRS = {
    ".git", "node_modules", "vendor", "dist", "build", "coverage",
    "storybook-static", ".next", ".turbo", "__pycache__", ".pytest_cache",
}

MD_LINK_RE = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
PLAIN_DOCS_RE = re.compile(r"(?<![A-Za-z0-9_./-])(docs/[A-Za-z0-9_./-]+\.md)")


def _remote_skill_prefixes(root: Path) -> list[Path]:
    reg_path = root / ".agents" / "registry.json"
    if not reg_path.exists():
        return []
    try:
        data = json.loads(reg_path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return []
    prefixes: list[Path] = []
    resources = data.get("resources", {})
    items = resources.values() if isinstance(resources, dict) else resources
    for item in items:
        if isinstance(item, dict) and item.get("origin") == "remote" and item.get("target_path"):
            prefixes.append((root / item["target_path"]).resolve())
    return prefixes


def _is_remote_skill(file_path: Path, remote_prefixes: list[Path]) -> bool:
    resolved = file_path.resolve()
    return any(resolved == p or p in resolved.parents for p in remote_prefixes)


def _in_scope(root: Path, file_path: Path) -> bool:
    rel = file_path.relative_to(root).as_posix()
    return rel in SCOPE_FILES or rel.startswith(SCOPE_PREFIXES)


def _iter_repo_files(root: Path, remote_prefixes: list[Path]) -> list[Path]:
    files: list[Path] = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in IGNORED_DIRS]
        for name in filenames:
            if not name.endswith((".md", ".py", ".sh", ".yml", ".yaml", ".json")):
                continue
            p = Path(dirpath) / name
            if _is_remote_skill(p, remote_prefixes) or not _in_scope(root, p):
                continue
            files.append(p)
    return sorted(files)


def _is_plain_path_file(root: Path, file_path: Path) -> bool:
    rel = file_path.relative_to(root).as_posix()
    return rel == "AGENTS.md" or rel.startswith(".agents/instructions/")


def _strip_anchor(target: str) -> str:
    return target.split("#", 1)[0].split("?", 1)[0]


def _is_external(target: str) -> bool:
    return target.startswith(("http://", "https://", "mailto:", "tel:", "javascript:", "#", "<"))


FENCE_RE = re.compile(r"^(```|~~~).*?^\1[ \t]*$", re.S | re.M)
CODE_SPAN_RE = re.compile(r"`[^`\n]*`")


def _without_code(text: str) -> str:
    """Blank fenced blocks and inline code spans: examples there are not navigation links."""
    return CODE_SPAN_RE.sub("", FENCE_RE.sub("", text))


def find_broken_links(root: Path) -> list[dict[str, str]]:
    remote_prefixes = _remote_skill_prefixes(root)
    broken: list[dict[str, str]] = []
    for file_path in _iter_repo_files(root, remote_prefixes):
        rel_file = file_path.relative_to(root).as_posix()
        text = file_path.read_text(encoding="utf-8", errors="ignore")
        if file_path.suffix == ".md":
            for match in MD_LINK_RE.finditer(_without_code(text)):
                raw_target = match.group(1)
                if _is_external(raw_target):
                    continue
                target_no_anchor = _strip_anchor(raw_target)
                if not target_no_anchor:
                    continue
                resolved = (file_path.parent / target_no_anchor).resolve()
                if not resolved.exists():
                    broken.append({"file": rel_file, "target": raw_target})
        if _is_plain_path_file(root, file_path):
            for match in PLAIN_DOCS_RE.finditer(text):
                plain = match.group(1)
                if not (root / plain).exists():
                    broken.append({"file": rel_file, "target": plain})
    return broken


def rewrite_links(root: Path, move_map: dict[str, str] = MOVE_MAP) -> list[Path]:
    remote_prefixes = _remote_skill_prefixes(root)
    reverse_map = {v: k for k, v in move_map.items()}
    changed: list[Path] = []
    for file_path in _iter_repo_files(root, remote_prefixes):
        rel_file = file_path.relative_to(root).as_posix()
        old_file_dir = (root / reverse_map[rel_file]).parent if rel_file in reverse_map else file_path.parent
        text = file_path.read_text(encoding="utf-8", errors="ignore")
        new_text = text

        if file_path.suffix == ".md":
            def _replace_md(match: re.Match[str]) -> str:
                full = match.group(0)
                raw_target = match.group(1)
                if _is_external(raw_target):
                    return full
                anchor = ""
                if "#" in raw_target:
                    base, frag = raw_target.split("#", 1)
                    anchor = f"#{frag}"
                else:
                    base = raw_target
                if not base:
                    return full
                resolved = os.path.normpath((old_file_dir / base).as_posix())
                try:
                    rel_to_root = Path(resolved).relative_to(root).as_posix()
                except ValueError:
                    return full
                target_rel = move_map.get(rel_to_root, rel_to_root)
                new_abs = root / target_rel
                if not new_abs.exists():
                    return full
                new_rel = os.path.relpath(new_abs, file_path.parent).replace(os.sep, "/")
                if raw_target.startswith("./") and not new_rel.startswith("."):
                    new_rel = f"./{new_rel}"
                if new_rel == base:
                    return full
                return full.replace(f"({raw_target})", f"({new_rel}{anchor})", 1)

            new_text = MD_LINK_RE.sub(_replace_md, new_text)

        for old_path, new_path in move_map.items():
            if old_path in new_text:
                new_text = new_text.replace(old_path, new_path)

        if new_text != text:
            file_path.write_text(new_text, encoding="utf-8")
            changed.append(file_path)
    return changed


def main() -> int:
    parser = argparse.ArgumentParser(description="Check or fix docs/ links.")
    parser.add_argument("--fix", action="store_true", help="Rewrite links using MOVE_MAP.")
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[2]
    if args.fix:
        changed = rewrite_links(root, MOVE_MAP)
        print(f"Updated links in {len(changed)} file(s).")
    broken = find_broken_links(root)
    if broken:
        for item in broken:
            print(f"[FAIL] {item['file']}: broken link {item['target']}")
        return 1
    print("Docs links OK.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
