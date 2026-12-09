---
name: context-sync
description: >-
  Bidirectionally synchronize project architectural decisions (docs/adr/), local
  AI operational context (.agents/context/), local AGENTS.md links, and
  assistant-specific context or memory stores across Claude, Codex, Copilot,
  Cursor, Windsurf, Gemini, Qwen, and OpenCode. Use when project context,
  decisions, or assistant memory files change in any AI tool and need to stay
  in sync. Do not use for syncing the ai-frontend-core hub itself (use ai-core
  pull) or for formatting git commits (use git-commit).
---

# Context Sync (`context-sync`)

Keep project knowledge synchronized **bidirectionally** across all AI coding assistants without duplicating content or leaking private AI IP.

## 1. Canonical Targets & Ownership

| Layer | Path | Git & npm Status | What Belongs Here |
| :--- | :--- | :--- | :--- |
| **Project Decisions** | `docs/adr/` | Versioned in Git | Architectural decisions, trade-offs, API/data contracts, deprecations |
| **Local AI Context** | `.agents/context/<topic>.md` | Local/private (excluded in `.git/info/exclude` & `.npmignore`) | Codebase maps, build/release quirks, LLM-oriented operational summaries |
| **Domain Lessons** | `.agents/instructions/<domain>-memory.md` | Local/private | Short 1–3 line rules learned during sessions |
| **Local Entrypoint** | `AGENTS.md` (target repo root) | Local or repo-tracked | Links & when-to-read triggers pointing to `docs/adr/` and `.agents/context/` |

## 2. Deterministic Link Sync

```bash
python3 .agents/skills/context-sync/scripts/sync_context.py --check
python3 .agents/skills/context-sync/scripts/sync_context.py --sync
```

> **Immutable Hub Shims**: Never overwrite hub-managed root adapter shims listed in `.agents/.core-state.json` (or `ROOT_ADAPTER_FILES`). They already forward to `AGENTS.md`.

---

## 2. Supported Assistant Context Sources

Discover any active assistant-specific context or memory files in the workspace or user home for the current repository:

- **External Project Memory Stores**: Home-directory per-project memory folders (e.g., Claude project memory `MEMORY.md` and topic files under the user's assistant config directory)
- **Repo-Local Assistant Rules & Notes**: Non-hub-managed assistant instruction/rule directories or project note files (for Codex, Copilot, Cursor, Windsurf, Gemini/Antigravity, Qwen, or OpenCode), excluding hub-managed adapter shims

---

## 3. Classification & Routing Rules

Route every detected change to the single right home before syncing:

1. **Architectural decision, contract, or team-facing trade-off** → `docs/adr/NNNN-<slug>.md` + index in `docs/adr/README.md` (follow `architecture-decision-records`).
2. **Operational AI context (repo map, local scripts, release/publish notes)** → `.agents/context/<topic>.md`.
3. **Short behavioral lesson (1–3 lines)** → `.agents/instructions/<domain>-memory.md`.
4. **Never duplicate**: Vendor stores and `AGENTS.md` should hold concise pointers/summaries linking to `docs/adr/` and `.agents/context/`, not full copies.

---

## 4. Bidirectional Sync Procedure

1. **Discover**: Scan `docs/adr/`, `.agents/context/`, local `AGENTS.md`, `.agents/instructions/*-memory.md`, and active vendor context sources for the current project.
2. **Diff & Classify**: Compare timestamps, headings, and decision IDs to find:
   - New or updated items in a vendor store missing from `docs/adr/` or `.agents/context/`.
   - New or updated `docs/adr/` or `.agents/context/` entries missing from active vendor stores or unlinked in local `AGENTS.md`.
   - Contradictions where both sides edited the same topic independently.
3. **Safety & Conflict Gate**:
   - **Secrets / IP check**: Never write tokens, credentials, local paths with secrets, or private hub internals into `docs/adr/` or Git-tracked vendor files.
   - **Conflict check**: If both sides diverged on the same topic, present both versions and ask the user before overwriting.
   - **Tracked files**: If syncing writes to Git-tracked files (`docs/adr/`, tracked assistant instruction files), show the proposed diff/files first unless the user explicitly requested auto-sync.
4. **Apply Bidirectional Updates**:
   - **Vendor → Canonical**: Create/update the matching `docs/adr/` record or `.agents/context/<topic>.md` file, and add a conditional when-to-read link in local `AGENTS.md`.
   - **Canonical → Vendor**: Update active vendor context/memory files (e.g., Claude project `MEMORY.md` / topic file, Cursor/Windsurf rules if used) with concise synced pointers/summaries so the next session in any tool sees the latest state.
5. **Verify**: Run `git status --short` to confirm `.agents/context/` and `.agents/` remain invisible to Git and zero unintended files were dirtied.
