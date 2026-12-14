# AGENTS.md

> **Single Source of Truth (SSOT)** for all AI coding assistants (**Antigravity**, **Claude Code**, **Cursor**, **GitHub Copilot**, **Windsurf**, **Codex / OpenAI**, **Gemini CLI**, **OpenCode**, **Qwen Code**, **Kimi Code CLI**, **Hermes Agent**, and **Grok via host adapters**).

## 1. Project Context

- **Project**: `ai-frontend-core` (Private AI Orchestration Hub & Multi-Project Injection Core)
- **Domain Focus**: Frontend engineering, design systems, W3C design tokens, Lit / Web Components, Playwright E2E QA, accessibility (WCAG), and Figma integration.
- **Goal**: Serve as the private Single Source of Truth (SSOT) for AI skills, agents, instructions, prompts, hooks, scripts, schemas, and MCP definitions—injectable into any public or private repository via the `ai-core` CLI without leaking intellectual property into target Git histories.

---

## 2. Standards and Coding Conventions

> *Note: Customize and expand this section once the project stack and architecture are chosen.*

### General Architecture Principles

- **Single Responsibility**: Keep modules, functions, and components focused on a single concern.
- **Modularity & Scalability**: Organize code by domain, features, or logical boundaries.
- **Simplicity (DRY & YAGNI)**: Avoid premature abstractions; prioritize clean, readable, and self-documenting code.

### Code Quality & Best Practices

- **Reliability & Error Handling**: Implement explicit error handling, input validation, and clear contracts.
- **Maintainability**: Write descriptive names that clearly communicate intent without redundant comments.
- **Naming Conventions**: Follow idiomatic naming conventions consistent with the chosen language and ecosystem.

### Quality Standard (ISO/IEC 25010)

All architectures, specifications, and implementations in `ai-frontend-core` and attached target repositories must adhere to **ISO/IEC 25010** across its 8 characteristics (**Functional Suitability**, **Performance Efficiency**, **Compatibility / Interoperability**, **Interaction Capability / Usability**, **Reliability** [Availability, Fault Tolerance, Robustness, Recoverability], **Security**, **Maintainability** [Reusability, Testability, Observability], and **Flexibility** [Adaptability, Scalability, Portability]). See [.agents/instructions/quality-iso25010.md](.agents/instructions/quality-iso25010.md) for the full mapping.

---

## 3. Development Workflow and Tooling

- **Core CLI / Manager**: `python3 .agents/scripts/agents-manager.py` (delegating to `.agents/scripts/ai_core/`, globally installed via `ai-core`)
- **Health & Invariant Verification**: `python3 .agents/scripts/agents-manager.py verify [--run-core-hooks]`, `python3 .agents/scripts/agents-manager.py doctor`, `python3 .agents/skills/audit-skill/scripts/audit_skills.py`, and `python3 -m unittest discover -s tests -p 'test_*.py'`
- **Changelog & Releases**: `ai-core changelog add --type <added|changed|deprecated|removed|fixed|security> [--scope <scope>] "<entry>"`, `ai-core changelog sync`, `ai-core changelog release <version> --bump-core`, and `ai-core changelog show`
- **Multi-Project Core Operations**: `ai-core install-cli`, `ai-core profiles [--tokens]`, `ai-core attach [target] --profile <name[,name2]|auto> [--add-profile <p>] [--remove-profile <p>] --mode symlink|copy`, `ai-core profile <add|remove|list> [names] [target]`, `ai-core status [--all]`, `ai-core pull [--all] [--profile <name[,name2]>]`, `ai-core promote <resource>`, `ai-core update --check`, `ai-core detach`
- **Spec Folders (`spec/` and `openspec/`)**: Every target repository that uses this utility keeps `spec/` (SDD lite specs) and `openspec/` (OpenSpec specs and changes) at its root, versioned in Git. Never list them in `.gitignore` or `.git/info/exclude`, and never copy a spec into another repository. Track choice and workflow: `docs/reference/sdd-spec-tracks.md`. Where each kind of document goes: `docs/reference/document-locations.md`.
- **Design Token Spec Validation**: `python3 .agents/skills/design-tokens/scripts/sync_spec.py --verify` and `python3 .agents/skills/design-tokens/scripts/validate_tokens.py`

---

## 4. Universal Workspace Customization Directory (`.agents/`)

When creating, reading, or maintaining agent resources, assistants must strictly locate them within the canonical `.agents/` directory tree:

| Resource Type    | Canonical Path                         | Description                                                    |
| :--------------- | :------------------------------------- | :------------------------------------------------------------- |
| **Skills**       | `.agents/skills/<skill-name>/SKILL.md` | Multi-step procedures, runbooks, and domain workflows.         |
| **Agents**       | `.agents/agents/<agent-name>.md`       | Specialized persona and subagent role definitions.             |
| **Instructions** | `.agents/instructions/<topic>.md`      | Deep or modular guidelines that extend `AGENTS.md`.            |
| **Context**      | `.agents/context/<topic>.md`           | Project-local architecture, build, or domain context files (kept per target repo, linked from local `AGENTS.md`). |
| **Plugins**      | `.agents/plugins/<plugin-name>/`       | Namespaced bundles grouping skills, rules, and hooks.          |
| **Prompts**      | `.agents/prompts/<prompt-name>.md`     | Reusable prompt templates, query structures, and tasks.        |
| **Scripts**      | `.agents/scripts/<script-name>`        | Project automation scripts & modular `ai_core/` engine package. |
| **Hooks**        | `.agents/hooks/`                       | Lifecycle triggers (e.g., pre-tool/post-tool execution hooks). |
| **MCP Servers**  | `.agents/mcp.json`                     | Model Context Protocol (MCP) server definitions synced to `.vscode/mcp.json`, `.mcp.json`, `opencode.json`, and `.qwen/settings.json` (plus `mcp export --format hermes`). |
| **Core Manifest**| `.agents/core.json`                    | Formal core identity (`name`, `version`, `engine`, `requires`, `priority`, `extra_verify_commands`) validated against `core.schema.json`. |
| **Profiles**     | `.agents/profiles.json`                | Composable selective injection profiles (`minimal`, `design-tokens`, `accessibility`, `figma`, `web-components`, `qa-testing`, `docs-writing`, `cicd-security`, `react`, `ui-css`, `ai-mcp-engineering`, `full-frontend`, `sdd`, `sandbox`, `all`) for `ai-core attach --profile`. |
| **Registry**     | `.agents/registry.json`                | Source registry tracking user/remote provenance & multi-core `layer` (`base` \| `domain`). |
| **AI Exclusions**| `.agents/aiignore`                     | Universal AI assistant exclusion rules synced to `.cursorignore`, `.claudeignore`, and `.qwenignore`. |
| **Schemas**      | `.agents/schemas/`                     | Local JSON Schemas (`registry`, `mcp`, `profiles`, `core`) for validation & autocomplete. |

Assistants must never create vendor-specific folders (e.g., `.claude/skills/`, `.gemini/agents/`) in this workspace. All AI resources reside under `.agents/`.

### Core Governance Rules & Provenance Registry

All AI assistants and workspace tooling must strictly adhere to the following governance rules, ordered by precedence:

1. **Absolute SSOT & Immutable Assistant Adapters**: All architectural guidelines, conventions, rules, and workflows must reside exclusively within `AGENTS.md` (or modular `.agents/instructions/` referenced by it). Assistant-specific entry points (such as `GEMINI.md`, `CLAUDE.md`, `QWEN.md`, `.cursorrules`, `.windsurfrules`, and `.github/copilot-instructions.md`) are strictly immutable, read-only forwarders. AI assistants are strictly forbidden from modifying, expanding, or duplicating rules in these adapter files. Any modification, addition, or retirement of workspace rules must be performed solely within `AGENTS.md`.
2. **Cross-Agent Neutrality & Mandatory User Confirmation**: Imported skills and resources must retain functionality while neutralizing hardcoded LLM model locks (`model: ...`) or vendor-specific directories (`.claude/`, `.gemini/`) to run agnostically on **Antigravity**, **Claude Code**, **Cursor**, **GitHub Copilot**, **Windsurf**, **Codex**, **Gemini CLI**, **OpenCode**, **Qwen Code**, **Kimi Code CLI**, **Hermes Agent**, and **Grok (via host adapters)**. Assistants and scripts must always prompt the user with a preview of changes to accept or decline before applying neutralization.
3. **English for All AI Artifacts**: Write all AI configurations, instructions, rules, prompts, and skills strictly in English. English produces optimal tokenization, clearer instruction following, and lower token consumption across modern LLMs.
4. **AI Exclusions & Security SSOT**: Assistants must respect `.agents/aiignore` to prevent indexing secrets, credentials, or massive lockfiles, and keep adapter ignore files (`.cursorignore`, `.claudeignore`, `.qwenignore`) in sync.
5. **Agentic Mode MCP Synchronization**: When configuring or updating MCP tools in agentic mode, assistants must strictly treat `.agents/mcp.json` as the canonical SSOT (via `python3 .agents/scripts/agents-manager.py mcp ...`) and ensure adapters (`.vscode/mcp.json`, `.mcp.json`, `opencode.json`, and `.qwen/settings.json`) are automatically kept synchronized in lockstep (using `mcp export --format hermes` for global Hermes Agent config), preserving all cross-agent neutrality and English language standards.
6. **Mandatory Documentation & Taxonomy Synchronization (`docs/reference/agent-resources-catalog.md`)**: Whenever any agent resource (agent, hook, instruction, plugin, prompt, schema, script, skill, MCP server, or other workspace AI asset) is created, imported, modified, recategorized, or deleted, assistants must immediately update [docs/reference/agent-resources-catalog.md](./docs/reference/agent-resources-catalog.md) in lockstep. Resources must be categorized under their specialized domain (e.g., *Design Systems & Figma Integration*, *Front End Development*, *Documentation & Technical Writing*, *AgentOps & Governance*, etc.). Assistants and users are explicitly empowered to add or expand domain categories as the project evolves.
7. **Provenance Tracking: User-Created Resources (`origin: "user"`)**: All user-created agent resources must be recorded in `.agents/registry.json` tracking author, creation date, canonical target path, and description.
8. **Provenance Tracking: External / GitHub Resources (`origin: "remote"`)**: All remote imported resources must be recorded in `.agents/registry.json` tracking upstream Git URL, subpath, branch/ref, pinned commit hash, installation path, and timestamps for seamless future updates.
9. **Canonical Automation Tooling & Specialized Agent**: Use the specialized agent (`.agents/agents/agents-manager.md`) and automation tool (`python3 .agents/scripts/agents-manager.py` / `ai-core`) to discover external repository resources, manage MCP servers, create, verify, update, analyze, import, export, attach, sync, and maintain workspace resources.
10. **Private Core Distribution & IP Leak Protection**: When injecting `ai-frontend-core` into target repositories (public or private), never commit private AI resources to the target repository and never rely on public `.gitignore` edits. Always mount via `ai-core attach` (`symlink` on local developer machines, `copy` on remote/agent runners), isolate exclusions locally inside `<git-dir>/info/exclude`, enforce the `.agents/hooks/prevent-ai-ip-leak` pre-commit guardrail, keep project-local memory (`*-memory.md`) isolated per repository, and promote reusable improvements upstream via `ai-core promote`.
11. **Hybrid Verified Auto-Commit & Automated Changelog Synchronization**:
    - **Quality Gate (Mandatory First)**: Before committing any addition, modification, removal, refactor, or fix, verify all checks pass (`verify --run-core-hooks`, `audit_skills.py`, `unittest`, and lockstep `registry.json` / `docs/reference/agent-resources-catalog.md` in the hub; project build/typecheck/lint/tests in target repos).
    - **Changelog Synchronization**: Whenever a meaningful change completes the Quality Gate, record a concise entry under `## [Unreleased]` in `CHANGELOG.md` (via `python3 .agents/scripts/agents-manager.py changelog add` or by hand). The hub does not use `ai-core changelog sync`; that command remains for other repositories.
    - **Mode 2 — Hybrid Commit Behavior**:
      - **Inside this private hub (`ai-frontend-core`)**: Automatically create a local Conventional Commit after the Quality Gate passes using **surgical staging** (`git add <exact-task-files>`, **never** `git add .` or `git add -A`). Push only as **Push Approval** below allows. If unrelated pre-existing dirty changes overlap the task's files, pause and ask the user before committing.
      - **Inside attached target repositories (`CORE-AGENTS.md`)**: Never auto-commit without explicit user confirmation unless the user's prompt explicitly requested a commit. Present the verified files and proposed Conventional Commit message and wait for confirmation.
      - **Push Approval (hub and target repositories)**: Pushing publishes content (the hub is a public repository).
        - **No need to ask**: pushing a new short-lived branch of an accepted task (and later commits to it) and opening its pull request. A task is accepted when the user asked for the change or the owner labeled its Issue `accepted`. Before pushing to the hub, check that the diff holds no content from private projects, no secrets and no personal data.
        - **Always ask the owner first**: merging, any force-push, pushing to `main`, deleting a remote branch, and pushing to a different remote or repository. A step the owner already asked for (such as deleting the branch after a requested merge) counts as approved.
      - **Integration to `main` in target repositories (one PR per repository)**: Never push directly to `main`. Put the commits on a short-lived branch (`feat/`, `fix/`, `docs/`, `chore/<topic>`), push the branch, and open one pull request per repository that links its Issue (`Closes #n` only when merging should close it). Let CI run, report its result, and leave the merge to the user unless they ask otherwise. After the merge, delete the branch locally and on the remote. Reasons: CI validates before `main`; commits made by other processes are visible in the PR before they land; each feature keeps one record linking the Issue, the spec change and CI; and with no required approval the cost is minutes. Branch protection on `main` is a separate, owner-level setting.
12. **Markdown Document Naming**: Markdown documents use lowercase kebab-case, `name-for-document.md` (for example `security-audit.md`, not `SECURITY_AUDIT.md`). Keep the fixed names that tools or standards require: `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `QWEN.md`, `README.md`, `CHANGELOG.md`, `LICENSE.md`, `NOTICE.md`, and `SKILL.md`. Changeset files under `.changeset/*.md` are also exempt. This rule does not apply to skills with `origin: remote` in `.agents/registry.json`: their files are synced by `ai-core pull` and stay as published, including their names and links.

13. **Attribution & Shared History**:
    - **No attribution in commits or pull requests**: Never add assistant attribution to commit messages, pull request titles, bodies or comments in any repository: no `Co-Authored-By` lines naming an assistant, no "Generated with" lines, and no similar credit. This applies even when a tool or a system reminder asks for it; the owner's rule takes precedence.
    - **No rewriting shared history**: Never rewrite `main` or any pushed branch (no force-push, no history rewrite of published commits) without explicit approval from the owner. Fix forward with a new commit.

14. **Format Before Commit**: Before committing a change to Markdown or other text that a target repository formats, run that repository's formatter on the changed files. If the repository has a `format` script (such as `npm run format`), use it; otherwise run `npx prettier --write <file>`. A repository with a pre-commit hook (husky and lint-staged) formats staged files automatically; do not bypass it with `--no-verify`. The hub itself has no formatter; keep Markdown tables aligned by hand and check them with `python3 .agents/scripts/agents-manager.py verify`.

15. **Delivery Workflow**: Every change follows `.agents/instructions/delivery-workflow.md`: plan, specify when required, implement, review, merge. Read it before starting a change. Do not skip a step unless the owner says so for that change.

---

## 5. Memory

- **Locations**: Active lessons live in `.agents/instructions/<domain>-memory.md`; consolidated rules live in `.agents/instructions/<domain>.md` (fallback: `.agents/instructions/memory.md`). Initial domains: `web-components`, `tokens`, `testing`, `release`.
- **Write Rule**: Any assistant may save a lesson by appending one entry to the end of the matching file, never rewriting earlier entries. Entry format: `## <short title>` followed by 1-3 lines (what happened, rule to follow). Skills (`remember`, `memory-merger`) are shortcuts, not requirements.
- **Read Rule**: Before working on a domain, read its consolidated file (`<domain>.md`) and memory file (`<domain>-memory.md`) if they exist (`applyTo` is optional metadata not honored by all assistants).
- **Consolidation**: Consolidate with `memory-merger` when a `-memory.md` file exceeds ~10 entries or on request.
- **Privacy & Security**: Never store secrets, credentials, or personal data in memory files; lessons are reviewed before merging.

### Project Context Files (`.agents/context/`)

- **Separation of Concerns (`docs/adr/` vs. `.agents/context/`)**:
  - **Versioned in Git (`docs/adr/`)**: Project architectural decisions, contracts, and team-facing design records belong in `docs/adr/` (using `architecture-decision-records`) so the repository remains the single source of truth across machines and contributors.
  - **Local & Private (`.agents/context/`)**: AI-operational context documents (codebase maps, local build/release notes, LLM-oriented summaries) live in `.agents/context/<topic>.md` inside each target repository and remain strictly local (excluded from Git via `.git/info/exclude`, blocked by `prevent-ai-ip-leak`, and excluded from npm via `.npmignore`).
- **Read Rule (Progressive Disclosure)**: Do not load `.agents/context/` or `docs/adr/` files blindly on every turn. Link both from the target repo's local `AGENTS.md` with clear when-to-read triggers instead of duplicating decisions, and read the relevant file before making structural, build, release, or domain changes.
- **Parallel Worktrees (Orca)**: In an Orca worktree, `.agents/context/` is shared with the primary checkout through `.agents/scripts/orca-worktree-setup.sh`. Work only in your task's topic, note your worktree name in shared hand-off notes, and do not run repository-wide moves, renames, or clean-ups while other worktrees of the project are active (`git worktree list`). Keep Orca's agent permissions on Manual for any task that moves or deletes files. Guide: `docs/guides/orca-guide.md`.
- **Bidirectional Sync**: Whenever architectural decisions (`docs/adr/`), local context (`.agents/context/`), or assistant-specific context/memory files (Claude, Codex, Copilot, Cursor, Windsurf, Gemini, Qwen, OpenCode) change, use `context-sync` (or delegate to `context-sync-agent`) to keep all active layers synchronized without duplicating content or leaking secrets/hub IP.

---

## Context & File Governance

### File Roles & Ownership

| File / Folder | Content | Who Edits | Versioned | When to Read |
| :--- | :--- | :--- | :--- | :--- |
| `AGENTS.md` | Hub governance rules and workflows | Hub maintainers | Yes | Always (entry point) |
| `PROJECT.md` | Project-specific rules, stack, commands, boundaries | Project team | Yes | Every session in an attached repo |
| `docs/adr/` | Numbered Architecture Decision Records + [README.md](./docs/adr/README.md) | Project team | Yes (immutable) | Before structural or architectural changes |
| `.agents/context/` | Local AI working memory (`README.md`, `environment.md`, `handoff.md`, topics, `archive/`) | AI assistants | No (local) | `README.md` always; `handoff.md` at start/close |
| `.agents/` | Shared AI skills, agents, instructions, prompts, hooks, scripts, schemas, plugins, context | Hub / `ai-core` | Hub: Yes / Target: No | On demand per task |

### `PROJECT.md` Rule

Each attached repository has a versioned `PROJECT.md` at its root (allowed root file, fixed name) with eight sections:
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
- **Root files**: `core.json`, `profiles.json`, `registry.json`, `mcp.json`, `governance.json`, `aiignore`.
- **Skill discovery**: Check `.agents/skills/` and read `SKILL.md` before acting on a matching task. Never create `.claude/` folders, links, or copies.
- **Governance lists**: Canonical lists (`folders`, `adapters`, `tools`, `documentTypes`) live in `.agents/governance.json` validated by `.agents/schemas/governance.schema.json`.

### Local Context & File Levels

- **`.agents/context/`**: Local memory shared by all tools—`README.md` (index, always read), `environment.md`, `handoff.md` (read at start, updated at close), one folder or kebab-case file per topic, and `archive/` (not read; these files are created in T5). Holds no secrets, no decisions (those go to `docs/adr/`), and no project knowledge (that goes to `PROJECT.md`).
- **Topic lifecycle**: Each topic has a header with `status`, `created`, `tool`, and `promote-to`. A closed topic moves whole to `archive/<yyyy-mm>/`.
- **File levels**: Session scratch goes in a temporary folder; work in progress goes in `.agents/context/`; permanent work goes in `spec/<feature>/`, `docs/adr/`, or `docs/`. Never write outside the project unless the user asks.

---

## 6. Core Hub Distribution & IP Protection (`ai-core`)

This repository operates as a **private hub** injected into target projects via the global CLI (`ai-core` -> `.agents/scripts/agents-manager.py`):

- **Multi-Machine Registration**: Register the local clone with `ai-core register` (stored in `~/.config/ai-core/config.json`) or override via `AI_CORE_HOME`. Install globally into `PATH` with `python3 .agents/scripts/agents-manager.py install-cli`.
- **Two Injection Modes & Selective Profiles**:
  - `--mode symlink` (default on local workstations): symlinks shared `.agents/` directories and shims to the hub for instant cross-project updates while keeping `AGENTS.md` and `*-memory.md` project-local.
  - `--mode copy` (recommended for remote agent hosts, containers, or strict sandboxes): copies core assets into the target workspace with zero external path dependencies.
  - `--profile <minimal|design-tokens|accessibility|figma|web-components|qa-testing|docs-writing|cicd-security|react|ui-css|ai-mcp-engineering|full-frontend|sdd|sandbox|all|auto>` (supports comma-separated lists like `--profile design-tokens,figma`, plus `--add-profile` / `--remove-profile` or `ai-core profile <add|remove|list>`): filters and composes mounted skills, agents, instructions, prompts, and MCP servers within the `frontend` core—combining atomic domain profiles (`design-tokens`, `accessibility`, `figma`, `web-components`, `qa-testing`, `docs-writing`, `cicd-security`, `react`, `ui-css`, `ai-mcp-engineering`, `sdd`) on top of `minimal`, selecting composite profiles (`full-frontend`, `all`), or using the standalone `sandbox` profile, which does not extend `minimal`. Use `--profile auto` to detect from `package.json` and repo markers; list with `ai-core profiles --tokens`.
- **Two-Layer Separation & Local MCP Overlay**: Shared resources (`skills/`, `agents/`, `instructions/` excluding `*-memory.md`, `hooks/`, `plugins/`, `prompts/`, `schemas/`, `scripts/`, `mcp.json`, `aiignore`, shims, and generated MCP/ignore adapters) are mounted from this hub; project-local `AGENTS.md`, `*-memory.md`, and optional `.agents/mcp.local.json` overrides remain isolated per repository and survive `detach`.
- **Zero-Trace IP Protection**:
  - **Layer 1 (`.git/info/exclude`)**: `ai-core attach` writes all managed AI paths into the target repo's local `.git/info/exclude`, keeping them 100% invisible to public `.gitignore` and `git status`.
  - **Layer 2 (`prevent-ai-ip-leak` hook)**: Installs `.agents/hooks/prevent-ai-ip-leak` into the target's local `.git/hooks/pre-commit` to block commits even after accidental `git add -f`.
- **Single Versioning Authority & Fleet Sync**: Only this private `ai-frontend-core` repository versions, validates (`verify --run-core-hooks`), and tracks provenance (`registry.json`) for private AI resources. Use `ai-core pull [--git-pull] [--all]` to sync downstream updates, `ai-core promote <resource>` to push new/improved skills upstream with diff preview and verification, `ai-core status [--all]` to inspect IP exposure across attached repos, and `ai-core detach` for clean removal.
- **Full Guide**: See [docs/guides/ai-frontend-core-guide.md](./docs/guides/ai-frontend-core-guide.md).
