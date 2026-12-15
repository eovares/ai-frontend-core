"""
Single-template adapter generation and verification for AI tool forwarders.
"""

import json
from pathlib import Path
from typing import Any, Dict, List, Tuple

from .config import AGENTS_DIR

SPECIFIC_NOTES_BULLETS = [
    "- Always follow project architecture, guidelines, and standards in accordance with `AGENTS.md`.",
    "- Store any agent resources (skills, agents, instructions, prompts, hooks, scripts, plugins, context) inside `.agents/`.",
]


def _specific_notes_lines(rel_path: str) -> List[str]:
    """Build the Specific Notes block; the AGENTS.md link is relative to the adapter's folder."""
    depth = len(Path(rel_path).parent.parts)
    target = "../" * depth + "AGENTS.md" if depth else "./AGENTS.md"
    return [f"[AGENTS.md]({target})", "", "## Specific Notes", "", *SPECIFIC_NOTES_BULLETS]


def load_governance_adapters() -> List[Dict[str, Any]]:
    """Load adapter definitions from .agents/governance.json."""
    gov_path = AGENTS_DIR / "governance.json"
    data = json.loads(gov_path.read_text(encoding="utf-8"))
    return data.get("adapters", [])


def render_adapter(adapter: Dict[str, Any]) -> str:
    """Render a single adapter file from the canonical template."""
    tool = adapter["tool"]
    import_line = adapter.get("importLine")
    verified = adapter.get("verified", True)

    lines = [
        "<!-- DO NOT EDIT: Canonical adapter forwarder; verified against the template in .agents/scripts/ai_core/adapters.py. -->",
        f"# {tool}",
        "",
        f"All project rules, architecture, and workflows for {tool} live in `AGENTS.md`.",
    ]
    if not verified:
        lines.append(f"Note: {tool} adapter behavior is not verified until tested.")
    if import_line:
        lines.extend(["", import_line])
    lines.extend(["", *_specific_notes_lines(adapter["path"])])
    lines.append("")
    return "\n".join(lines)


def check_adapters(workspace_root: Path, adapters: List[Dict[str, Any]]) -> List[Tuple[str, str, str]]:
    """Check that each adapter matches the template and does not load AGENTS.md twice."""
    results: List[Tuple[str, str, str]] = []
    for adapter in adapters:
        tool = adapter["tool"]
        rel_path = adapter["path"]
        apath = workspace_root / rel_path
        if not apath.exists():
            results.append(("WARN", "Adapters", f"Adapter for {tool} is missing: {rel_path}"))
            continue

        actual = apath.read_text(encoding="utf-8", errors="ignore")
        expected = render_adapter(adapter)
        if actual != expected:
            results.append(("WARN", "Adapters", f"{tool} adapter ({rel_path}) does not match template"))
            continue

        import_line = adapter.get("importLine")
        if import_line and actual.count(import_line) > 1:
            results.append(("FAIL", "Adapters", f"{tool} adapter ({rel_path}) loads AGENTS.md more than once"))
            continue

        status_note = "" if adapter.get("verified", True) else " [not verified until tested]"
        results.append(("PASS", "Adapters", f"{tool} adapter ({rel_path}) matches template{status_note}"))
    return results
