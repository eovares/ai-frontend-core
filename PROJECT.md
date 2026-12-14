# PROJECT.md — `ai-frontend-core`

## 1. Project

- **Name**: `ai-frontend-core`
- **Purpose**: Private AI Orchestration Hub & Multi-Project Injection Core. Single Source of Truth (SSOT) for AI skills, agents, instructions, prompts, hooks, scripts, schemas, and MCP definitions—injectable into any public or private repository via the `ai-core` CLI without leaking intellectual property into target Git histories.
- **Domain Focus**: Frontend engineering, design systems, W3C design tokens, Lit / Web Components, Playwright E2E QA, accessibility (WCAG), and Figma integration.

---

## 2. Stack and Template

- **Language**: Python 3.11+ (CLI & engine in `.agents/scripts/ai_core/`, entrypoint `.agents/scripts/agents-manager.py`)
- **Schemas & Config**: JSON Schemas in `.agents/schemas/` (`registry`, `mcp`, `profiles`, `core`, `governance`)
- **Documentation**: Markdown (`docs/`, `spec/`, `openspec/`, `.agents/`)

---

## 3. Structure

- `.agents/`: Canonical workspace customization directory (`skills/`, `agents/`, `instructions/`, `prompts/`, `hooks/`, `scripts/`, `schemas/`, `plugins/`, `context/`, plus `core.json`, `profiles.json`, `registry.json`, `mcp.json`, `governance.json`, `aiignore`).
- `docs/`: Documentation (`adr/`, `guides/`, `product/`, `reference/`).
- `spec/`: SDD lite specifications.
- `openspec/`: OpenSpec specifications and changes.
- `tests/`: Python `unittest` suite (`test_*.py`) and attachment/sync snapshots (`tests/snapshots/`).

---

## 4. Commands

- **Core CLI / Manager**: `python3 .agents/scripts/agents-manager.py` (globally installed via `ai-core`)
- **Generate `AGENTS.md`**: `python3 .agents/scripts/agents-manager.py generate-agents-md` (and `--check` to verify)
- **Health & Invariant Verification**:
  - `python3 .agents/scripts/agents-manager.py verify --run-core-hooks`
  - `python3 .agents/scripts/agents-manager.py doctor`
  - `python3 .agents/skills/audit-skill/scripts/audit_skills.py`
  - `python3 .agents/scripts/check-document-locations.py`
  - `python3 .agents/scripts/check-docs-links.py`
- **Design Token Spec Validation**:
  - `python3 .agents/skills/design-tokens/scripts/sync_spec.py --verify`
  - `python3 .agents/skills/design-tokens/scripts/validate_tokens.py`
- **Changelog & Releases**: `ai-core changelog add --type <added|changed|deprecated|removed|fixed|security> [--scope <scope>] "<entry>"`, `ai-core changelog release <version> --bump-core`, `ai-core changelog show`
- **Multi-Project Core Operations**: `ai-core install-cli`, `ai-core profiles [--tokens]`, `ai-core attach [target] --profile <name[,name2]|auto> --mode symlink|copy`, `ai-core status [--all]`, `ai-core pull [--all]`, `ai-core promote <resource>`, `ai-core update --check`, `ai-core detach`

---

## 5. Tests

- **Core Manager Unit Tests**: `python3 -m unittest discover -s tests -p 'test_*.py' -v`
- **Design Token Tests**: `python3 -m unittest discover -s .agents/skills/design-tokens/scripts -p 'test_*.py'`

---

## 6. Own Rules

- **Generated `AGENTS.md`**: The hub's `AGENTS.md` is generated from `.agents/instructions/shared-rules.md` and `PROJECT.md` via `python3 .agents/scripts/agents-manager.py generate-agents-md`. Never edit `AGENTS.md` by hand; CI fails if it differs from its sources.
- **Documentation & Taxonomy Synchronization**: Whenever any agent resource is created, imported, modified, recategorized, or deleted, update [docs/reference/agent-resources-catalog.md](./docs/reference/agent-resources-catalog.md) and `.agents/registry.json` in lockstep.
- **Provenance Tracking**: Record user-created resources (`origin: "user"`) and remote imported resources (`origin: "remote"`) in `.agents/registry.json`. Never edit skills with `origin: "remote"` in `.agents/registry.json`.
- **Private Core Distribution & IP Leak Protection**: Never commit private AI resources to target repositories. Mount via `ai-core attach` (`symlink` locally, `copy` on remote/agent runners), isolate exclusions in `<git-dir>/info/exclude`, and enforce `.agents/hooks/prevent-ai-ip-leak`.
- **Hub Auto-Commit**: Inside `ai-frontend-core`, after the Quality Gate passes (`verify --run-core-hooks`, `audit_skills.py`, `unittest`, and lockstep `registry.json` / `docs/reference/agent-resources-catalog.md`), create a local Conventional Commit using surgical staging (`git add <exact-task-files>`). Record meaningful changes under `## [Unreleased]` in `CHANGELOG.md`.

---

## 7. Boundaries

- **Always**: Run all local checks before opening a PR; keep `.agents/registry.json` and `docs/reference/agent-resources-catalog.md` in sync; keep `AGENTS.md` generated from its sources.
- **Ask first**: Merging, force-pushing, pushing to `main`, deleting a remote branch, or pushing to a different remote or repository.
- **Never**: Create vendor-specific folders (`.claude/skills/`, `.gemini/agents/`); edit immutable assistant adapter forwarders (`GEMINI.md`, `CLAUDE.md`, `QWEN.md`, `.cursorrules`, `.windsurfrules`, `.github/copilot-instructions.md`); add assistant attribution to commits or PRs; edit `origin: "remote"` skills.

---

## 8. Decisions and Links

- **ADRs**: [docs/adr/README.md](./docs/adr/README.md)
- **Full Guide**: [docs/guides/ai-frontend-core-guide.md](./docs/guides/ai-frontend-core-guide.md)
- **Agent Resources Catalog**: [docs/reference/agent-resources-catalog.md](./docs/reference/agent-resources-catalog.md)
