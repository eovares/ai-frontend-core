"""Generate and verify AGENTS.md from shared-rules.md and PROJECT.md."""

from pathlib import Path

AGENTS_MD_HEADER = (
    "<!-- DO NOT EDIT: Generated from .agents/instructions/shared-rules.md and PROJECT.md. "
    "Run: python3 .agents/scripts/agents-manager.py generate-agents-md -->\n\n"
)


def generate_agents_md(root: Path) -> str:
    """Return the generated AGENTS.md content from shared-rules.md and PROJECT.md."""
    shared_path = root / ".agents" / "instructions" / "shared-rules.md"
    project_path = root / "PROJECT.md"
    shared_text = shared_path.read_text(encoding="utf-8").rstrip()
    project_text = project_path.read_text(encoding="utf-8").rstrip()
    return f"{AGENTS_MD_HEADER}{shared_text}\n\n---\n\n{project_text}\n"


def build_agents_md(shared_text: str, project_text: str) -> str:
    """Return AGENTS.md text from already-read shared rules and PROJECT.md text."""
    return f"{AGENTS_MD_HEADER}{shared_text.rstrip()}\n\n---\n\n{project_text.rstrip()}\n"


def check_agents_md(root: Path) -> bool:
    """Return True if AGENTS.md on disk matches generate_agents_md(root)."""
    agents_path = root / "AGENTS.md"
    if not agents_path.is_file():
        return False
    return agents_path.read_text(encoding="utf-8") == generate_agents_md(root)


def write_agents_md(root: Path) -> Path:
    """Write the generated AGENTS.md to root and return its path."""
    agents_path = root / "AGENTS.md"
    agents_path.write_text(generate_agents_md(root), encoding="utf-8")
    return agents_path


def cmd_generate_agents_md(args) -> int:
    """CLI handler for generate-agents-md [--check]."""
    root = Path.cwd()
    if getattr(args, "check", False):
        if check_agents_md(root):
            print("[OK] AGENTS.md matches .agents/instructions/shared-rules.md and PROJECT.md.")
            return 0
        print("[FAIL] AGENTS.md differs from .agents/instructions/shared-rules.md and PROJECT.md.")
        return 1
    out = write_agents_md(root)
    print(f"[OK] Generated {out}")
    return 0
