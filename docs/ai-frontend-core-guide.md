# AI Frontend Core — Complete Architecture, Operations & Multi-Core Guide

> **Operational Runbook for `ai-frontend-core` and the Global Multi-Core `ai-core` CLI**
> Covers repository transition/renaming, one-time machine registration, attaching to new or existing repositories (public or private), **Downstream** (`pull`), **Upstream** (`promote`), **Sync**, **Multi-Core Horizontal Scaling** (`frontend`, `mobile`, `backend`, `database`), remote agent-only bootstrapping, and **IP Leak Protection**.

---

## 1. Architecture & Multi-Core Model

`ai-frontend-core` is a **private AI orchestration hub** (never a Git submodule, never a `package.json` dependency). It connects to universal AI coding assistants (**Antigravity**, **Claude Code**, **Cursor**, **GitHub Copilot**, **Windsurf**, **Codex / OpenAI**, **Gemini CLI**, **OpenCode**, **Qwen Code**, **Kimi Code CLI**, **Hermes Agent**, and **Grok via host adapters**) by mounting canonical workspace files via a global CLI (`ai-core`) and hiding them locally inside `<target>/.git/info/exclude`.

```mermaid
flowchart TB
    subgraph CORES["Private Core Hubs — GitHub Private Repos"]
        FE["ai-frontend-core — profile: frontend"]
        MOB["ai-mobile-core — profile: mobile, future"]
        BE["ai-backend-core — profile: backend, future"]
        DB["ai-database-core — profile: database, future"]
    end

    CLI["Global CLI: ai-core — ~/.local/bin/ai-core + ~/.config/ai-core/config.json"]
    PROFILES["Selective Profiles — Base · Atomic Domain · Composite (full-frontend, all)"]
    HERMES["Hermes Agent Export — ai-core mcp export --format hermes -> ~/.hermes/config.yaml"]

    FE --> CLI
    MOB -.-> CLI
    BE -.-> CLI
    DB -.-> CLI
    PROFILES --> CLI
    CLI -->|"Global-only MCP"| HERMES

    CLI -->|"Local Workstation: attach --profile ... --mode symlink"| LOCAL["Target Repo — Local Mac/Linux"]
    CLI -->|"Remote / Agent Runner: attach --profile ... --mode copy"| REMOTE["Target Repo — Remote / Container"]

    LOCAL --> IP1["Excluded in .git/info/exclude + prevent-ai-ip-leak: shims incl. QWEN.md, opencode.json, .qwen/settings.json, .qwenignore, .mcp.json, .vscode/mcp.json"]
    REMOTE --> IP2["Excluded in .git/info/exclude + prevent-ai-ip-leak: 0 private files visible to Git"]
```

### Two-Layer Boundary (Shared Core vs. Project-Local)

| Layer | Paths | Behavior |
| :--- | :--- | :--- |
| **Shared Core (from Hub)** | `.agents/{skills,agents,hooks,plugins,prompts,schemas,scripts}`, `.agents/instructions/*.md` (excluding `*-memory.md`), `.agents/{mcp.json,aiignore,registry.json,CORE-AGENTS.md}`, root shims (`CLAUDE.md`, `GEMINI.md`, `QWEN.md`, `.cursorrules`, `.windsurfrules`, `.github/copilot-instructions.md`), generated `.mcp.json`, `.vscode/mcp.json`, `opencode.json`, `.qwen/settings.json`, `.cursorignore`, `.claudeignore`, `.qwenignore` | Mounted in `symlink` or `copy` mode. Excluded in `<target>/.git/info/exclude`. Only the private hub versions and validates them. |
| **Project-Local (Isolated)** | Project `AGENTS.md` (created locally if absent; **never** overwrites an existing Git-tracked `AGENTS.md`), `.agents/instructions/<domain>-memory.md`, and `.agents/context/<topic>.md` | Stays strictly inside each target repo so project-specific lessons and AI operational context never pollute your hub or leak across projects (while team-facing architectural decisions live versioned in `docs/adr/`). |

---

## 2. Repository Transition: When & How to Rename `ai-frontend-starter` → `ai-frontend-core`

Follow this exact order **before** running `install-cli` so your registered path and symlinks start cleanly with the final name:

1. **Commit and push pending changes** in your current private repository:
   ```bash
   python3 .agents/scripts/agents-manager.py verify
   git status
   git add .
   git commit -m "feat(core): evolve workspace into ai-frontend-core with multi-core CLI and IP protection"
   git push
   ```
2. **Rename the repository on GitHub** (`Settings` → `General` → `Repository name`):
   - Rename `ai-frontend-starter` → **`ai-frontend-core`** (keep visibility **Private**).
3. **Update your local remote URL and (optionally) rename the local folder**:
   ```bash
   git remote set-url origin git@github.com:<your-user>/ai-frontend-core.git

   # Optional: rename the local folder to match
   cd ..
   mv ai-frontend-starter ai-frontend-core
   cd ai-frontend-core
   ```
4. **Install and register the global `ai-core` CLI** (Step 3 below).
   > If you ever move or rename a core folder later, simply run `ai-core register --core-name frontend --path /new/path` followed by `ai-core pull` in attached projects to auto-repair symlinks.

---

## 3. One-Time Machine Setup & Multi-Core Registration

Run once inside your private `ai-frontend-core` clone on each workstation:

```bash
# Registers 'frontend' as the default core in ~/.config/ai-core/config.json
# and installs the global `ai-core` launcher into ~/.local/bin/ai-core
python3 .agents/scripts/agents-manager.py install-cli --core-name frontend
```

Ensure `~/.local/bin` is in your `PATH` (`~/.zshrc` or `~/.bashrc`):

```bash
export PATH="$HOME/.local/bin:$PATH"
```

### How `ai-core` Resolves Which Core Hub to Use

1. `AI_CORE_HOME` environment variable (explicit path override when `--core` is not passed).
2. `--core <profile>` CLI flag or `AI_CORE_PROFILE` env var looked up in `~/.config/ai-core/config.json`.
3. `default_core` in `~/.config/ai-core/config.json`.
4. Fallback: parent repository hosting the `ai-core` script.

### Scaling Horizontally to Future Cores (`mobile`, `backend`, `database`, etc.)

When you create `ai-mobile-core`, `ai-backend-core`, or `ai-database-core` using the same `.agents/` structure, register each one once:

```bash
# Register additional specialized cores without replacing your default
ai-core register --core-name mobile   --path ~/code/ai-mobile-core
ai-core register --core-name backend  --path ~/code/ai-backend-core
ai-core register --core-name database --path ~/code/ai-database-core

# Change default core anytime
ai-core register --core-name backend --path ~/code/ai-backend-core --default

# Inspect all registered cores and their health
ai-core cores
```

Target any registered core from any project directory:

```bash
ai-core attach                       # Uses default core (frontend)
ai-core --core mobile attach         # Injects ai-mobile-core
ai-core --core backend attach        # Injects ai-backend-core
ai-core --core database attach       # Injects ai-database-core
ai-core --core backend pull          # Downstream sync from ai-backend-core
ai-core --core backend promote <res> # Upstream promote into ai-backend-core
```

### Multi-Core Readiness Contract (`.agents/core.json`, `ai_core/`, and `layer` Taxonomy)

To prepare clean horizontal expansion toward `ai-core-base` and domain cores (`ai-mobile-core`, `ai-backend-core`, `ai-database-core`):
- **Core Manifest (`.agents/core.json`)**: Declares formal hub identity (`name: "frontend"`, `version`, `engine`, `requires: ["base"]`, `priority: 20`, and domain `extra_verify_commands` executed with `verify --run-core-hooks`), validated against `.agents/schemas/core.schema.json`.
- **Modular Engine (`.agents/scripts/ai_core/`)**: `agents-manager.py` delegates to a stdlib-only package (`config`, `manifest`, `registry`, `mcp`, `ignore`, `verify`, `discover`, `doctor`, `attach`, `sync`, `cli`) with strict acyclic dependencies.
- **Layer Taxonomy (`.agents/registry.json`)**: Every registered resource carries `"layer": "base"` (domain-agnostic AgentOps, Git, docs, CI, security, SDD) or `"layer": "domain"` (Frontend, Design Tokens, Figma, Web Components, Accessibility, Playwright QA).

---

## 4. Attaching to a New or Existing Repository

### A. Brand-New Repository

```bash
mkdir my-design-tokens-lib && cd my-design-tokens-lib
git init
# Add your public project files (package.json, .editorconfig, etc.)

# Attach private AI core (symlink mode for local Mac/Linux workstations)
ai-core attach

# Or mount only the subset needed for a specific repo type
ai-core profiles
ai-core attach --profile design-tokens

# Verify 0 private AI files are visible to Git
ai-core status
git status
```

### B. Existing Public or Private Repository

```bash
cd /path/to/existing-public-repo

# Local workstation (live symlink updates) or automatic stack detection
ai-core attach --profile web-components
ai-core attach --profile auto

# Strict sandbox, DevContainer, or remote agent-only runner (self-contained copy)
ai-core attach --mode copy --profile full-frontend

# Confirm zero Git exposure and active IP guard (single repo or full fleet)
ai-core status
ai-core status --all
```

**Profile Taxonomy & Composition Model (`.agents/profiles.json` inside the `frontend` Core):**

The `ai-frontend-core` hub registers as the **`frontend` core** (`name: "frontend"` in `.agents/core.json`, `--core frontend`). Within this core, injection profiles are organized into three tiers so repositories can mount either a single focused discipline, a custom combination, or a full-stack bundle:

| Tier | Profiles | Purpose & When to Use |
| :--- | :--- | :--- |
| **1. Base Profile** | `minimal` | Domain-agnostic baseline (governance, Git workflows, code review, docs, security, `filesystem` + `typescript-lsp` MCP). Every atomic and composite profile extends `minimal`. |
| **2. Atomic / Domain Profiles** | `design-tokens`, `accessibility`, `figma`, `web-components`, `qa-testing`, `docs-writing`, `cicd-security`, `sdd` | Single-discipline profiles that can be attached standalone or **composed together** (`--profile design-tokens,figma` or `ai-core profile add\|remove`) without pulling unrelated domains. |
| **3. Composite / Umbrella Profiles** | `full-frontend`, `all` | Pre-bundled multi-domain profiles for convenience (`full-frontend` extends `web-components` with full Figma, DevTools QA, CI/CD, security, and core SDD; `all` mounts the entire hub). |

- **`minimal`** *(default)*: Governance, Git workflows, PR/code review, refactoring, memory, `security-review`, `filesystem` + `typescript-lsp` MCP.
- **`design-tokens`**: Extends `minimal` with W3C DTCG 2025.10 tokens, `figma-use` + `figma-generate-library`, Figma variables (`cc-figma-tokens`, `sync-figma-token`), contrast audits, ADRs, npm OIDC releases, and `figma` MCP.
- **`accessibility`**: Extends `minimal` with WCAG 2.2 AA/AAA auditing across any framework: `wai-aria-apg` (WAI-ARIA 1.2/1.3 & APG), `aria-specialist`, keyboard/modal/form/table/chart/i18n specialists, token contrast, `accessibility`/`accessibility-runtime-tester` agents, and `playwright`/`chrome-devtools` MCP.
- **`figma`**: Extends `minimal` with Figma-to-code and code-to-Figma workflows (`figma-use`, `figma-generate-library`, `figma-generate-design`, `figma-design-to-code`, `figma-code-connect`, `cc-figma-*`, `sync-figma-token`, FigJam/Slides/Motion/3D/Shaders/SwiftUI, `design-tokens`, and `figma` MCP).
- **`web-components`**: Extends `minimal` with Lit 3, Shadow DOM accessibility (WCAG 2.2, `wai-aria-apg`), tokens, Vitest, Playwright E2E/a11y, and `playwright`/`chrome-devtools` MCP.
- **`qa-testing`**: Extends `minimal` with Playwright E2E/a11y, Chrome DevTools regression debugging (`devtools-regression-investigator`), Vitest, `test-gap-audit`, and `playwright`/`chrome-devtools` MCP.
- **`docs-writing`**: Extends `minimal` with prose clarity/AI-pattern auditing (`writing-clearly-and-concisely`, `humanizer`, `avoid-ai-writing`, `communication-coach`), `llms.txt`, codebase onboarding, diagrams, `markdown-accessibility-assistant`, and `markdown-gfm`/`markdown-accessibility`.
- **`cicd-security`**: Extends `minimal` with GitHub Actions CI/CD, supply-chain hardening, Dependabot, CodeQL, secret scanning, deep `security-audit`, and npm OIDC releases (designed to be added on demand via `ai-core profile add cicd-security`).
- **`sdd`**: Extends `minimal` with the complete 13-resource Spec-Driven Development & Architecture suite (`intent-driven-development`, `product-capability`, `story-lifecycle`, `tdd-workflow`, `verification-loop`, `contract-first`, `architecture-decision-records`, `change-impact`, `living-docs-governance`, `blueprint`, `create-specification`, `update-specification`, `spec-miner`).
- **`full-frontend`** *(composite)*: Extends `web-components` with full Figma design-to-code/Code Connect (`figma-use`), DevTools regression diagnostics, CI/CD, security scanning, and core SDD workflows.
- **`all`** *(composite)*: Mounts all hub resources without filtering.

**Multi-Profile Composition (`attach`, `profile add|remove|list`):**
```bash
# Attach multiple atomic profiles at once (union of resources, shared base deduplicated)
ai-core attach --profile design-tokens,figma

# Add or remove profiles incrementally on an already-attached repository
ai-core profile add accessibility
ai-core profile remove figma          # Automatically prunes figma-only assets while keeping design-tokens
ai-core profile list                 # Inspect active profiles on the current repository
```
*(Removing the last remaining active profile is blocked—use `ai-core detach` to unmount `ai-frontend-core` completely.)*

**Local MCP Overlay (`.agents/mcp.local.json`) & Safety Guarantees on Existing Repositories:**
- Optional `<target>/.agents/mcp.local.json` (`{"mcpServers": {...}}`) is automatically merged into generated target MCP adapters (`.mcp.json`, `.vscode/mcp.json`, `opencode.json`, `.qwen/settings.json`) during `attach` / `pull` without modifying the shared hub and is preserved on `detach`.
- If the repository already has a Git-tracked `AGENTS.md`, `attach` **never overwrites or excludes it**; your private hub rules are mounted at `.agents/CORE-AGENTS.md`.
- `.vscode/settings.json`, `.vscode/extensions.json`, and `.vscode/tasks.json` are **never touched**; only `.vscode/mcp.json` is written and locally excluded.
- If the repository uses `core.hooksPath` (e.g., `.husky/`), `attach` **never edits tracked `.husky/` files** so public diffs stay spotless.
- **`npm pack` / `npm publish` protection**: `npm` reads `.gitignore` and `.npmignore` (or `"files"` in `package.json`), **not** `.git/info/exclude`. Always prefer defining a `"files"` allowlist (e.g. `"files": ["dist"]`) in publishable `package.json` files so `.agents/` and AI adapters are never bundled. When a publishable `package.json` lacks `"files"` (and `.npmignore` is not tracked in Git), `ai-core attach` / `ai-core pull` automatically writes/updates a managed exclusion block in `.npmignore` (covering `.agents/`, `AGENTS.md`, root adapters, ignore files, MCP configs, and vendor AI directories) and hides `.npmignore` in `.git/info/exclude`; `ai-core status` also checks for `[NPM LEAK RISK]`.

---

## 5. Synchronization Workflows (Downstream, Upstream & Registry Sync)

### A. Downstream Sync (Hub → Target Projects)

Use this when you pulled new updates into `ai-frontend-core` (or edited skills on another computer) and want target projects updated:

| Mode | Command | What Happens |
| :--- | :--- | :--- |
| **`symlink` mode (same machine)** | Automatic for existing skills/agents; run `ai-core pull` after adding **new** instruction files, updating MCP/ignore, or moving the hub folder | Refreshes new `.agents/instructions/*.md` symlinks, regenerates `.mcp.json` / `.vscode/mcp.json` / `.cursorignore` / `.claudeignore`, and auto-repairs broken symlinks. |
| **`symlink` mode (from another machine)** | `ai-core pull --git-pull` | Runs `git pull --ff-only` inside `ai-frontend-core` first, then refreshes adapters & symlinks in the target repo. |
| **`copy` mode (remote / agent runner)** | `ai-core pull --git-pull` | Pulls latest commits into the hub clone and copies updated skills, agents, instructions, hooks, scripts, shims, and MCP configs into the target repo. |
| **Switch mode on an attached repo** | `ai-core pull --mode copy` or `ai-core pull --mode symlink` | Migrates the target repo cleanly between `symlink` and `copy` without losing project-local memory or exclusions. |

### B. Upstream Sync (Target Project → Hub)

Use this when you create or improve a skill, agent, instruction, prompt, script, or hook while working inside a target project:

- **If attached in `symlink` mode**:
  1. Editing an existing shared skill or agent modifies `ai-frontend-core` **directly in real time**.
  2. Validate, update the catalog if needed, and commit in your private hub:
     ```bash
     cd /path/to/ai-frontend-core
     python3 .agents/scripts/agents-manager.py sync
     python3 .agents/scripts/agents-manager.py verify
     # Update docs/agent-resources-catalog.md if a resource was added/removed
     git add . && git commit -m "feat(skills): improve <skill-name>" && git push
     ```
  3. All other local projects in `symlink` mode receive the update immediately.

- **If attached in `copy` mode** (or if you created a **brand-new** resource locally inside `.agents/` of a target repo):
  1. From inside the target repo, run `promote`:
     ```bash
     ai-core promote <resource-name>
     # Optional flags:
     #   --type skill|agent|instruction|prompt|hook|plugin|script|schema
     #   -y / --yes  (skip interactive confirmation)
     ```
  2. `promote` locates the resource, prints a **unified diff / file preview**, asks for confirmation, copies it into `ai-frontend-core`, runs `sync` (updating `.agents/registry.json`), and executes `verify`.
  3. Update `docs/agent-resources-catalog.md` in `ai-frontend-core`, commit, and push to your private remote.

> **Project-Local Memory Rule**: `.agents/instructions/<domain>-memory.md` is intentionally kept **local** to each project. Only promote a generalizable rule into a shared instruction or skill after removing project-specific or confidential client details.

### C. Internal Hub Maintenance Sync (`sync`, `mcp sync`, `ignore sync`, `update`)

Run these **inside** `ai-frontend-core` (or via `ai-core <cmd>`):

```bash
# Register any manually created local files into .agents/registry.json
ai-core sync

# Sync .agents/mcp.json -> .vscode/mcp.json, .mcp.json, opencode.json, and .qwen/settings.json
ai-core mcp sync

# Export MCP servers for global-only assistants (e.g., ~/.hermes/config.yaml)
ai-core mcp export --format hermes

# Sync .agents/aiignore -> .cursorignore, .claudeignore, and .qwenignore
ai-core ignore sync

# Pull latest upstream versions for remote GitHub skills tracked in registry.json
ai-core update [resource-name]

# Audit all workspace invariants (frontmatter, permissions, registry, schemas, core.json, MCP/ignore parity, path leaks)
ai-core verify [--fix] [--run-core-hooks]

# Run environment & architecture diagnostics
ai-core doctor

# Record or sync Keep a Changelog entries under CHANGELOG.md [Unreleased]
ai-core changelog add --type changed --scope docs "Update guide"
ai-core changelog sync
```

---

### D. Automatic Downstream Sync (macOS hub machine)

Attached repos can follow the hub without manual `ai-core pull`:

- **Hub hooks:** `.husky/post-commit` and `.husky/post-merge` run `auto_pull.py --quiet` in the background after each local hub commit or merge.
- **Scheduler:** a LaunchAgent `com.ai-core.auto-pull` runs `auto_pull.py --git-pull --quiet` every 900 seconds. It fast-forwards the hub only when the hub is clean and behind its upstream, then pulls the attached repos that are behind.

The LaunchAgent is installed on the machine, not by the repository. Setup, verification and removal commands are in [.agents/skills/auto-core-pull/SKILL.md](../.agents/skills/auto-core-pull/SKILL.md#scheduler-setup-macos). Logs: `/tmp/ai-core-auto-pull.log`.

## 6. Remote / Agent-Only Machine Bootstrap

On a fresh computer, container, or remote agent-only machine with SSH/token access to your private core repo:

```bash
./.agents/scripts/bootstrap-core.sh \
  --repo git@github.com:<your-user>/ai-frontend-core.git \
  --hub-dir "$HOME/.ai-frontend-core" \
  --target /path/to/target-repo \
  --mode copy
```

Or using environment variables:

```bash
export AI_CORE_REPO="git@github.com:<your-user>/ai-frontend-core.git"
export AI_CORE_HOME="$HOME/.ai-frontend-core"
```

---

## 7. Complete Command Reference

| Command | Purpose | Key Flags / Examples |
| :--- | :--- | :--- |
| `install-cli` | Install global `ai-core` launcher in `PATH` and register hub as default | `python3 .agents/scripts/agents-manager.py install-cli [--core-name frontend] [--bin-dir ~/.local/bin]` |
| `register` | Register a named core hub in `~/.config/ai-core/config.json` | `ai-core register --core-name backend --path ~/code/ai-backend-core [--default]` |
| `cores` | List all registered core profiles and check disk health | `ai-core cores` |
| `profiles` | List selective injection profiles and optional context token budgets | `ai-core profiles [--tokens]` |
| `attach` | Inject core layer into target repo + `.git/info/exclude` + IP guard hook + local MCP overlay merge | `ai-core [--core <name>] attach [target] [--profile <name[,name2]\|auto>] [--add-profile <p>] [--remove-profile <p>] [--mode symlink\|copy] [--force] [--no-hook] [--allow-non-git]` |
| `profile` | Add, remove (with automatic pruning), or list active profiles on an attached repo | `ai-core profile <add\|remove\|list> [names] [target] [--mode symlink\|copy]` |
| `status` | Inspect single-repo attachment or full fleet drift/leak status (`--all`) | `ai-core status [target] [--all]` |
| `pull` | Downstream sync from hub to a target repo or entire attached fleet (`--all`) | `ai-core pull [target] [--all] [--git-pull] [--profile <name[,name2]\|auto>] [--mode symlink\|copy]` |
| `promote` | Upstream sync of a resource from target repo back into hub with diff preview & `verify` | `ai-core [--core <name>] promote <name> [target] [--type <type>] [-y]` |
| `detach` | Cleanly remove managed AI files, `.git/info/exclude` block, and `pre-commit` IP guard | `ai-core detach [target] [--purge]` |
| `verify` | Audit all hub invariants, permissions, registry, schemas, core.json, MCP/ignore parity, and hooks | `ai-core verify [--fix] [--run-core-hooks]` |
| `doctor` | Check Python, Git, adapters, schemas, MCP, ignore sync, and secret leaks | `ai-core doctor` |
| `sync` | Register untracked local `.agents/` files into `.agents/registry.json` | `ai-core sync [--author "<name>"]` |
| `update` | Check upstream commit parity (`--check`) or update remote GitHub-sourced resources | `ai-core update [name] [--check]` |
| `mcp` | Manage, sync, and export MCP servers across VS Code, Cursor, Claude Code, OpenCode, Qwen Code, and Hermes Agent | `ai-core mcp list \| templates \| add-template <preset> \| add \| remove \| sync \| export --format hermes` |
| `ignore` | Synchronize `.agents/aiignore` to `.cursorignore`, `.claudeignore`, and `.qwenignore` | `ai-core ignore sync \| check` |
| `discover` | Scan a remote GitHub repo and recommend skills/agents to import | `ai-core discover <github-url> [--import-recommended]` |
| `create` / `add` | Scaffold a new user resource or import one from GitHub | `ai-core create skill my-skill` / `ai-core add skill my-skill --url <url>` |
| `analyze` | Inspect token footprint, line count, layer summary (`--summary`), and cross-agent compatibility | `ai-core analyze [name] [--summary]` |
| `export` | Package one resource or the full `.agents/` library into `.tar.gz` or `.zip` | `ai-core export [name] [--format tar.gz\|zip]` |
| `changelog` | Manage Keep a Changelog entries in `CHANGELOG.md` and bump `.agents/core.json` on release | `ai-core changelog show \| add --type <sec> [--scope <s\>] "<msg>" \| sync \| release <ver> [--bump-core]` |

---

## 8. IP Protection Defense in Depth & Troubleshooting

### Three Layers of IP Protection

1. **Layer 1 — Invisible Local Exclusions (`<git-dir>/info/exclude`)**: Managed block added by `attach` and removed by `detach`. Never appears in public `.gitignore` or `git status`.
2. **Layer 2 — Pre-Commit IP Guardrail (`.agents/hooks/prevent-ai-ip-leak`)**: Installed into `<git-dir>/hooks/pre-commit` (chaining safely with existing local hooks). Hard-blocks commits even after an accidental `git add -f`.
3. **Layer 3 — Tracked File & Husky Safety**: Checks `git ls-files` before touching any root file and never modifies tracked `core.hooksPath` (e.g., `.husky/`) files.

### Quick Troubleshooting

- **I accidentally ran `git add -f .agents/...` and the hook blocked my commit**:
  Run the unstage command printed by the hook (`git reset HEAD -- .agents ...`) and retry your commit.
- **I moved `ai-frontend-core` to a new folder and symlinks broke**:
  Run `python3 /new/path/.agents/scripts/agents-manager.py register --core-name frontend --default`, then run `ai-core pull` in each attached repo.
- **My target repo uses `.husky` (`core.hooksPath`)**:
  `.git/info/exclude` still hides all AI files from `git status` and `git add .`. To double-check before pushing, run `ai-core status` (or `.agents/hooks/prevent-ai-ip-leak` manually).
- **I want to completely remove everything including project-local memory**:
  Run `ai-core detach --purge`.
