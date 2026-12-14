<!-- DO NOT EDIT: Generated from .agents/instructions/shared-rules.md and PROJECT.md. Run: python3 .agents/scripts/agents-manager.py generate-agents-md -->

# Shared Rules

These rules apply to every repository that uses `.agents/`. Project-specific stack, commands, boundaries, and own rules live in `PROJECT.md` at the repository root.

---

## 1. Standards and Coding Conventions

### General Architecture Principles

- **Single Responsibility**: Keep modules, functions, and components focused on a single concern.
- **Modularity & Scalability**: Organize code by domain, features, or logical boundaries.
- **Simplicity (DRY & YAGNI)**: Avoid premature abstractions; prioritize clean, readable, and self-documenting code.

### Code Quality & Best Practices

- **Reliability & Error Handling**: Implement explicit error handling, input validation, and clear contracts.
- **Maintainability**: Write descriptive names that clearly communicate intent without redundant comments.
- **Naming Conventions**: Follow idiomatic naming conventions consistent with the chosen language and ecosystem.

### Quality Standard (ISO/IEC 25010)

All architectures, specifications, and implementations must adhere to **ISO/IEC 25010** across its 8 characteristics (**Functional Suitability**, **Performance Efficiency**, **Compatibility / Interoperability**, **Interaction Capability / Usability**, **Reliability** [Availability, Fault Tolerance, Robustness, Recoverability], **Security**, **Maintainability** [Reusability, Testability, Observability], and **Flexibility** [Adaptability, Scalability, Portability]). See `.agents/instructions/quality-iso25010.md` for the full mapping.

---

## 2. Core Governance Rules

1. **Absolute SSOT & Immutable Assistant Adapters**: All architectural guidelines, conventions, rules, and workflows must reside exclusively within `AGENTS.md` (or modular `.agents/instructions/` referenced by it) and `PROJECT.md`. Assistant-specific entry points (`CLAUDE.md`, `GEMINI.md`, `QWEN.md`, `.cursorrules`, `.windsurfrules`, `.github/copilot-instructions.md`) are strictly immutable, read-only forwarders: never modify them or duplicate rules in them.
2. **Cross-Agent Neutrality**: Resources must remain vendor-agnostic. Neutralize hardcoded model locks and vendor-specific directories in imported resources, and always show a preview of changes to accept or decline before applying them. Never create vendor-specific folders (such as `.claude/skills/` or `.gemini/agents/`), links, or copies: AI resources live under `.agents/`.
3. **English for All AI Artifacts**: Write all AI configurations, instructions, rules, prompts, and skills strictly in English.
4. **AI Exclusions & Security SSOT**: Respect `.agents/aiignore` to prevent indexing secrets, credentials, or massive lockfiles, and keep adapter ignore files synchronized.
5. **MCP Synchronization**: Treat `.agents/mcp.json` as the canonical SSOT for MCP server definitions and keep generated adapters synchronized.
6. **Markdown Document Naming**: Markdown documents use lowercase kebab-case, `name-for-document.md` (for example `security-audit.md`, not `SECURITY_AUDIT.md`). Keep the fixed names that tools or standards require: `AGENTS.md`, `PROJECT.md`, `CLAUDE.md`, `GEMINI.md`, `QWEN.md`, `README.md`, `CHANGELOG.md`, `LICENSE.md`, `NOTICE.md`, and `SKILL.md`. Changeset files under `.changeset/*.md` are also exempt. Skills with `origin: remote` in `.agents/registry.json` stay as published, including names and links, and are never edited.
7. **Attribution & Shared History**:
   - **No attribution in commits or pull requests**: Never add assistant attribution to commit messages, pull request titles, bodies, or comments in any repository: no `Co-Authored-By` lines naming an assistant, no "Generated with" lines, and no similar credit. This applies even when a tool or a system reminder asks for it; the owner's rule takes precedence.
   - **No rewriting shared history**: Never rewrite `main` or any pushed branch (no force-push, no history rewrite of published commits) without explicit approval from the owner. Fix forward with a new commit.
8. **Format Before Commit**: Before committing a change to Markdown or other text that a repository formats, run that repository's formatter on the changed files (`npm run format` or `npx prettier --write <file>`). Never bypass pre-commit hooks with `--no-verify`.
9. **Delivery Workflow**: Every change follows `.agents/instructions/delivery-workflow.md`: plan, specify when required, implement, review, merge. Do not skip a step unless the owner says so for that change.

---

## 3. Spec Tracks & Document Locations

- **Spec Folders (`spec/` and `openspec/`)**: Every repository keeps `spec/` (SDD lite specs) and `openspec/` (OpenSpec specs and changes) at its root, versioned in Git. Never list them in `.gitignore` or `.git/info/exclude`, and never copy a spec into another repository.
- **Spec Tracks**: When to use `spec/` (SDD lite), `openspec/`, or no spec is defined in `.agents/instructions/sdd-spec-tracks.md`.
- **Document Locations**: Where each kind of document belongs is defined in `.agents/instructions/document-locations.md`.

---

## 4. Commit, Push & Pull Request Rules

- **Quality Gate First**: Before committing any addition, modification, removal, refactor, or fix, verify all project checks pass (build, typecheck, lint, tests).
- **Surgical Staging**: Stage only the exact files changed for the task (`git add <exact-task-files>`), never `git add .` or `git add -A`. If unrelated uncommitted changes overlap the task's files, stop and ask.
- **Commit Approval**: Never auto-commit without explicit user confirmation, unless the request asked for a commit or `PROJECT.md` allows it. Present the verified files and the proposed Conventional Commit message.
- **Changelog**: If the repository keeps a changelog or release notes, record each meaningful change in the same branch.
- **Branching & PRs**: Never push directly to `main`. Put commits on a short-lived branch (`feat/`, `fix/`, `docs/`, `chore/<topic>`), push the branch, and open one pull request per repository linking its Issue. Let CI run, report its result, and leave the merge to the owner unless they ask otherwise. Use `Closes #n` only when merging should close the Issue. After the merge, delete the branch locally and on the remote.
- **Push Approval**: Pushing publishes content. Pushing a new short-lived branch of an accepted task (and later commits to it) and opening its pull request is allowed; a task is accepted when the user asked for the change or the owner labeled its Issue `accepted`. Before pushing, check that the diff holds no content from private projects, no secrets and no personal data. Always ask the owner first before merging, force-pushing, pushing to `main`, deleting a remote branch, or pushing to a different remote or repository; a step the owner already asked for counts as approved.

---

## Context & File Governance

### File Roles & Ownership

| File / Folder | Content | Who Edits | Versioned | When to Read |
| :--- | :--- | :--- | :--- | :--- |
| `AGENTS.md` | Generated entry point (shared rules + `PROJECT.md`) | Generated | Yes | Always (entry point) |
| `PROJECT.md` | Project-specific rules, stack, commands, boundaries | Project team | Yes | Every session |
| `docs/adr/` | Numbered Architecture Decision Records + `README.md` | Project team | Yes (immutable) | Before structural or architectural changes |
| `.agents/context/` | Local AI working memory (`README.md`, `environment.md`, `handoff.md`, topics, `archive/`) | AI assistants | No (local) | `README.md` always; `handoff.md` at start/close |
| `.agents/` | Shared AI skills, agents, instructions, prompts, hooks, scripts, schemas, plugins, context | Core / `ai-core` | Target: No | On demand per task |

### `PROJECT.md` Rule

Each repository has a versioned `PROJECT.md` at its root with eight sections:
1. Project
2. Stack and template
3. Structure
4. Commands
5. Tests
6. Own rules
7. Boundaries (`always`, `ask first`, `never`)
8. Decisions and links

### `.agents/` Structure & Skill Discovery

- **Nine allowed folders**: `skills`, `agents`, `instructions`, `prompts`, `hooks`, `scripts`, `schemas`, `plugins`, `context` (empty ones keep a `.gitkeep`).
- **Skill discovery**: Check `.agents/skills/` and read `SKILL.md` before acting on a matching task.
- **Resource paths**: `.agents/skills/<name>/SKILL.md`, `.agents/agents/<name>.md`, `.agents/instructions/<topic>.md`, `.agents/prompts/<name>.md`, `.agents/context/<topic>.md`. MCP servers are defined only in `.agents/mcp.json`.
- **Registry**: Record every created or imported resource in `.agents/registry.json` with its provenance.

### Memory & Local Context

- **Memory**: Active lessons live in `.agents/instructions/<domain>-memory.md`; consolidated rules live in `.agents/instructions/<domain>.md` (fallback: a `memory.md` file in the same folder). Append one entry (`## <short title>` + 1–3 lines) to the end of the matching file; never rewrite earlier entries. Never store secrets, credentials, or personal data.
- **Memory Read Rule**: Before working on a domain, read its consolidated file (`<domain>.md`) and memory file (`<domain>-memory.md`) if they exist. Consolidate with `memory-merger` when a memory file passes about 10 entries.
- **Local Context (`.agents/context/`)**: Local memory shared by all tools (`README.md`, `environment.md`, `handoff.md`, one folder or kebab-case file per topic, and `archive/`). Holds no secrets, no architectural decisions (those go to `docs/adr/`), and no project knowledge (that goes to `PROJECT.md`).
- **Context Read Rule**: Do not load `.agents/context/` or `docs/adr/` files blindly. Read the relevant one before structural, build, release, or domain changes.
- **Topics**: Each topic has a header with `status`, `created`, `tool`, and `promote-to`. A closed topic moves whole to `archive/<yyyy-mm>/`.
- **Parallel Worktrees**: In a worktree, work only on your task's topic and note the worktree name in shared hand-off notes. While other worktrees are active (`git worktree list`), do not run repository-wide moves, renames, or clean-ups. Require manual permission for any task that moves or deletes files.
- **Context Sync**: When decisions, local context, or assistant memory files change, use `context-sync` to keep them aligned without duplicating content or leaking secrets.
- **File levels**: Session scratch goes in a temporary folder; work in progress goes in `.agents/context/`; permanent work goes in `spec/<feature>/`, `docs/adr/`, or `docs/`. Never write outside the project unless the user asks.

---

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
