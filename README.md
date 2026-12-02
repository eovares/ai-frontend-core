# AI Frontend Core (`ai-frontend-core`)

A private, canonical **AI Orchestration Hub & Multi-Project Injection Core** for universal AI coding assistants (**Antigravity**, **Claude Code**, **Cursor**, **GitHub Copilot**, **Windsurf**, **Codex / OpenAI**, **Gemini CLI**, **OpenCode**, **Qwen Code**, **Kimi Code CLI**, **Hermes Agent**, and **Grok via host adapters**), engineered for Frontend, Design Tokens (W3C DTCG), Web Components (Lit 3), Figma MCP, and Playwright QA workflows.

> 🔒 **Zero-Leak IP Protection**: Inject your private `.agents/` skills, agents, instructions, hooks, and MCP configs into any public or private repository via the global **`ai-core`** CLI — invisible to Git via `.git/info/exclude` and guarded by an automated `pre-commit` IP-leak blocker.
> 📖 See **[AI Frontend Core Guide](./docs/ai-frontend-core-guide.md)** for full multi-machine (`symlink` / `copy`) and bidirectional sync (`pull` / `promote`) workflows.

---

## Architecture Overview

This template implements a **Single Source of Truth (SSOT)** model to coordinate multiple AI tools without duplicating configuration, prompts, or instruction files.

```text
.
├── AGENTS.md                  # Canonical rules and architecture (SSOT)
├── CLAUDE.md                  # Claude Code adapter -> AGENTS.md
├── GEMINI.md                  # Antigravity & Gemini CLI adapter -> AGENTS.md
├── QWEN.md                    # Qwen Code adapter -> AGENTS.md
├── .cursorrules               # Cursor adapter -> AGENTS.md
├── .windsurfrules             # Windsurf (Cascade) adapter -> AGENTS.md
├── .cursorignore              # Cursor ignore adapter -> .agents/aiignore
├── .claudeignore              # Claude Code ignore adapter -> .agents/aiignore
├── .qwenignore                # Qwen Code ignore adapter -> .agents/aiignore
├── opencode.json              # OpenCode MCP adapter -> .agents/mcp.json
├── .qwen/
│   └── settings.json          # Qwen Code MCP adapter -> .agents/mcp.json
├── .editorconfig              # Cross-editor formatting standards (SSOT)
├── .github/
│   ├── copilot-instructions.md# GitHub Copilot adapter -> AGENTS.md
│   └── workflows/             # CI automated validation
├── .agents/                   # Universal agent resources directory
│   ├── aiignore               # Universal AI assistant ignore rules (SSOT)
│   ├── agents/                # Custom agent personas and subagents
│   ├── hooks/                 # Lifecycle execution hooks
│   ├── instructions/          # Extended modular instructions
│   ├── plugins/               # Namespaced plugin bundles
│   ├── prompts/               # Reusable prompt templates
│   ├── schemas/               # JSON Schemas for registry and MCP validation
│   ├── scripts/               # Automation scripts (agents-manager.py)
│   ├── skills/                # Reusable procedural skills
│   ├── mcp.json               # Canonical MCP server definitions
│   ├── profiles.json          # Selective injection profiles (minimal, tokens, web-components, etc.)
│   └── registry.json          # Source & provenance registry
├── templates/                 # Optional starter boilerplate for target repos
├── tests/                     # Automated unit & IP-protection tests (unittest)
└── docs/                      # Architectural strategy and guides
```

---

## Multi-Configuration Architecture

This workspace orchestrates multiple AI assistants, toolsets, and environments through standardized **Multi-Configuration Patterns**:

```text
                               ┌────────────────────────────────────────────────────────┐
                               │               Universal SSOT: AGENTS.md                │
                               │               (.agents/ Architecture)                  │
                               └───────────────────────────┬────────────────────────────┘
                                                           │
          ┌─────────────────────┬──────────────────────────┼──────────────────────────┬─────────────────────┐
          ▼                     ▼                          ▼                          ▼                     ▼
┌──────────────────┐  ┌──────────────────┐       ┌──────────────────┐       ┌──────────────────┐  ┌──────────────────┐
│   Antigravity /  │  │   Claude Code    │       │      Cursor      │       │     Windsurf     │  │  GitHub Copilot  │
│    Gemini CLI    │  │   (CLAUDE.md)    │       │  (.cursorrules)  │       │ (.windsurfrules) │  │ (.github/copilot)│
│   (GEMINI.md)    │  └──────────────────┘       └──────────────────┘       └──────────────────┘  └──────────────────┘
└──────────────────┘            ▲                          ▲                          ▲
                                │                          │                          │
                                └──────────────────────────┴──────────────────────────┘
                                                           │
                                ┌──────────────────────────┴──────────────────────────┐
                                │          Canonical MCP: .agents/mcp.json            │
                                └──────────────────────────┬──────────────────────────┘
                                                           │ (python3 agents-manager.py mcp sync)
                                ┌──────────────────────────┴──────────────────────────┐
                                ▼                                                     ▼
                     ┌─────────────────────┐                               ┌─────────────────────┐
                     │  .vscode/mcp.json   │                               │      .mcp.json      │
                     │  (VS Code / Copilot)│                               │    (Claude Code)    │
                     └─────────────────────┘                               └─────────────────────┘
```

### 1. Cross-Assistant Adapter Matrix (SSOT)
Instead of maintaining fragmented vendor rules (`.cursor/`, `.claude/`, `.gemini/`), all assistants share a single source of truth:

| AI Coding Assistant | Configuration Entrypoint | Pattern | MCP & Exclusions |
| :--- | :--- | :--- | :--- |
| **Antigravity** | [`GEMINI.md`](./GEMINI.md) | Lightweight Shim | Reads `.agents/` & workspace MCP |
| **Claude Code** | [`CLAUDE.md`](./CLAUDE.md) | Lightweight Shim | `.mcp.json` & `.claudeignore` |
| **Cursor** | [`.cursorrules`](./.cursorrules) | Lightweight Shim | `.mcp.json` & `.cursorignore` |
| **GitHub Copilot** | [`.github/copilot-instructions.md`](./.github/copilot-instructions.md) | Lightweight Shim | `.vscode/mcp.json` |
| **Windsurf** (Cascade) | [`.windsurfrules`](./.windsurfrules) | Lightweight Shim | Standard workspace MCP |
| **Codex / OpenAI** | [`AGENTS.md`](./AGENTS.md) | Native Standard | Direct consumption |
| **Gemini CLI** | [`GEMINI.md`](./GEMINI.md) | Lightweight Shim | Reads `AGENTS.md` & `.agents/` |
| **OpenCode** | [`AGENTS.md`](./AGENTS.md) + [`opencode.json`](./opencode.json) | Native + MCP Adapter | `opencode.json` (`mcp` schema) & `.agents/skills/` |
| **Qwen Code** | [`QWEN.md`](./QWEN.md) | Lightweight Shim | [`.qwen/settings.json`](./.qwen/settings.json) (`httpUrl`) & [`.qwenignore`](./.qwenignore) |
| **Kimi Code CLI** | [`AGENTS.md`](./AGENTS.md) | Native Standard | `.agents/skills/` natively; configure MCP via `/mcp-config` |
| **Hermes Agent** | [`AGENTS.md`](./AGENTS.md) | Native Standard | Export global `~/.hermes/config.yaml` via `mcp export --format hermes` |
| **Grok (xAI)** | [`AGENTS.md`](./AGENTS.md) (via host) | Host-Adapter | No official standalone CLI config; route Grok models via OpenCode, Cursor, or Windsurf |

### 2. Autonomous MCP Tool Synchronization
Model Context Protocol (MCP) servers are configured once in [`.agents/mcp.json`](./.agents/mcp.json). Running the syncer mirrors this configuration in lockstep to all client-specific adapters:
* **VS Code & GitHub Copilot**: Synchronized into `.vscode/mcp.json`.
* **Claude Code & Cursor**: Synchronized into `.mcp.json`.
* **OpenCode**: Translated into `opencode.json` (`local`/`remote` schema).
* **Qwen Code**: Translated into `.qwen/settings.json` (`httpUrl` for remote HTTP servers).
* **Hermes Agent**: Export YAML block for `~/.hermes/config.yaml` via `python3 .agents/scripts/agents-manager.py mcp export --format hermes`.

```bash
python3 .agents/scripts/agents-manager.py mcp sync
```

### 3. Unified AI Context Exclusions (`aiignore`)
Security credentials, build outputs, and large data dumps are excluded across all tools simultaneously:
* **Canonical SSOT**: [`.agents/aiignore`](./.agents/aiignore)
* **Client Adapters**: Auto-synced to `.cursorignore`, `.claudeignore`, and `.qwenignore` via:
```bash
python3 .agents/scripts/agents-manager.py ignore sync
```

### 4. Lightweight Workspace Profile Isolation
Prevent extension bloat and CPU/RAM overhead by isolating project-specific extensions into dedicated VS Code profiles.
* 📖 See **[VS Code Profiles Setup Guide](./docs/vscode-profiles.md)** for step-by-step instructions.

---

## Quick Start

### 1. Install the Global `ai-core` CLI (One-Time per Machine)

```bash
python3 .agents/scripts/agents-manager.py install-cli
```

Ensure `~/.local/bin` is in your `PATH`. This registers your private `ai-frontend-core` clone in `~/.config/ai-core/config.json` (overridable via `AI_CORE_HOME`).

### 2. Inject Into Any Public or Private Repository

```bash
cd /path/to/your-frontend-repo

# Local workstation (live symlinks + invisible .git/info/exclude + pre-commit IP guard)
ai-core attach

# Selective injection by project type (reduces token overhead)
ai-core profiles
ai-core attach --profile web-components

# Remote agent machine / strict sandbox (self-contained copy mode)
ai-core attach --mode copy

# Verify zero Git exposure and sync parity
ai-core status
```

### 3. Bidirectional Sync & Cleanup

```bash
# Downstream: pull latest core skills, adapters, and MCP configs into target repo
ai-core pull --git-pull

# Upstream: promote a new/improved skill or instruction from target repo back into ai-frontend-core
ai-core promote <resource-name>

# Cleanly remove all managed AI files, .git/info/exclude rules, and IP guard hook
ai-core detach
```

> All adapters (`CLAUDE.md`, `GEMINI.md`, `QWEN.md`, `.cursorrules`, `.windsurfrules`, `.github/copilot-instructions.md`) automatically reference [`AGENTS.md`](./AGENTS.md). Edit only `AGENTS.md` to update global governance rules.

---

## Managing Agent Resources

The bundled utility `.agents/scripts/agents-manager.py` manages the entire lifecycle of agent resources across all 9 types (skills, agents, instructions, plugins, prompts, schemas, scripts, hooks, and MCP servers).

> 📖 **Detailed Lifecycle Guide:** See the **[Agent Resources Lifecycle & Provenance Guide](./docs/agent-resources-lifecycle.md)** for architecture, schema specifications, and workflow examples.

```bash
# 🚀 Init: Initialize workspace context and project goals in AGENTS.md
python3 .agents/scripts/agents-manager.py init [--name <name>] [--stack <stack>]

# 🩺 Doctor: Deep diagnostic health check on environment, adapters & security
python3 .agents/scripts/agents-manager.py doctor

# 🛡️ Ignore: Synchronize .agents/aiignore SSOT to .cursorignore & .claudeignore
python3 .agents/scripts/agents-manager.py ignore sync

# 🧭 Discover: Scan a remote repo and get intelligent import recommendations
python3 .agents/scripts/agents-manager.py discover <github-url> [--import-recommended]

# 🔌 MCP: Configure & sync Model Context Protocol servers across assistants
python3 .agents/scripts/agents-manager.py mcp templates
python3 .agents/scripts/agents-manager.py mcp add-template filesystem
python3 .agents/scripts/agents-manager.py mcp sync

# 🛠️ Creator: Scaffold standardized user resource (skill, agent, hook, instruction, plugin, prompt, schema, script, mcp)
python3 .agents/scripts/agents-manager.py create <type> <name>

# 🔍 Verifier: Audit integrity, frontmatter, permissions, and structure
python3 .agents/scripts/agents-manager.py verify [--fix]

# 📊 Analyzer: Token consumption and cross-agent compatibility matrix
python3 .agents/scripts/agents-manager.py analyze [name]

# 🌐 Importer: Import external resources from GitHub with provenance tracking & neutralization
python3 .agents/scripts/agents-manager.py add <type> <name> --url <github-url>

# 📦 Exporter: Package resource(s) into portable .tar.gz or .zip bundles
python3 .agents/scripts/agents-manager.py export [name] [--format tar.gz|zip]

# 🔄 Updater: Update tracked remote resources from GitHub (skills, agents, hooks, mcp, etc.)
python3 .agents/scripts/agents-manager.py update [name]

# 🗃️ Syncer: Index untracked workspace files into registry.json
python3 .agents/scripts/agents-manager.py sync

# ℹ️ Inspector: Display detailed metadata card of a resource
python3 .agents/scripts/agents-manager.py info <name>
```

---

## License

This project is licensed under the terms described in the [LICENSE](./LICENSE) file.
