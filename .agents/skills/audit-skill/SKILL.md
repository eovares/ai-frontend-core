---
name: audit-skill
description: >
  Audits existing, newly created, or imported AI Agent Skills against the open Agent Skills
  specification (agentskills.io) and Cross-Agent Neutrality rules across Antigravity, Claude Code,
  Cursor, GitHub Copilot, Windsurf, Codex, Gemini CLI, OpenCode, Qwen Code, Kimi Code CLI,
  Hermes Agent, and Grok (via host adapters). Preserves original upstream folder
  structure and prose on imported remote skills for clean Git updates, while enforcing Standard
  Directory Anatomy on local user-created skills and strict frontmatter/body neutrality on all skills.
  Use when creating, importing, reviewing, or auditing skills in .agents/skills/. Do not use for
  auditing application source code, Figma canvas designs, or security vulnerabilities.
compatibility: Python 3.9+
metadata:
  author: workspace-architect
  version: "1.4"
---

# Agent Skill Auditor (`audit-skill`)

> **Vendor-Agnostic Skill Auditor & Dual-Origin Cross-Agent Neutrality Enforcer** for **Antigravity**, **Claude Code**, **Cursor**, **GitHub Copilot**, **Windsurf**, **Codex**, **Gemini CLI**, **OpenCode**, **Qwen Code**, **Kimi Code CLI**, **Hermes Agent**, and **Grok (via host adapters)**.

---

## 1. Reference Specifications

This skill enforces the open industry standard and multi-agent implementation specifications:

- [Agent Skills Home](https://agentskills.io/home)
- [Agent Skills Formal Specification](https://agentskills.io/specification)
- [Skill Creation Quickstart](https://agentskills.io/skill-creation/quickstart)
- [Skill Creation Best Practices](https://agentskills.io/skill-creation/best-practices)
- [Optimizing Skill Descriptions](https://agentskills.io/skill-creation/optimizing-descriptions)
- [Client Implementation: Adding Skills Support](https://agentskills.io/client-implementation/adding-skills-support)
- [Microsoft Agent Framework: Agent Skills](https://learn.microsoft.com/en-us/agent-framework/agents/skills?pivots=programming-language-csharp)
- [AI Agent Skills Complete Guide (SkillMD)](https://skillmd.com/blog/ai-agent-skills-complete-guide)

---

## 2. Dual-Origin Auditing Policy (`remote` vs. `user`)

Per `agentskills.io/specification` (`... # Any additional files or directories`), imported skills keep their **exact upstream directory layout** so internal script paths never break and `agents-manager.py update` produces clean, minimal diffs, whereas locally authored skills strictly enforce the canonical **Standard Directory Anatomy**:

| Audit Dimension | Imported Skill (`origin: "remote"`) | Local Skill (`origin: "user"`) |
| :--- | :--- | :--- |
| **Directory Structure** | **Preserves Upstream Layout** (`SKILL.md` required at root; upstream folders like `guides/`, `templates/`, `tools/` kept intact for clean `update` sync) | **Standard Directory Anatomy Mandatory (`[ERROR]`)** (`SKILL.md` + only `scripts/`, `references/`, `assets/`) |
| **Spec Contract (`name`, `description` bounds)** | **Mandatory (`[ERROR]`)** | **Mandatory (`[ERROR]`)** |
| **Frontmatter Model/Vendor Neutrality** | **Mandatory (`[ERROR]`)** | **Mandatory (`[ERROR]`)** |
| **Body Model, Assistant & Tool Neutrality** | **Mandatory (`[ERROR]` / `[WARN]`)** | **Mandatory (`[ERROR]` / `[WARN]`)** |
| **Executable Scripts (`chmod +x`) & No Home Paths** | **Mandatory (`[ERROR]`)** | **Mandatory (`[ERROR]`)** |
| **Authoring Style (`Use when` / `Do not use`, 1-hop refs, `< 500` lines)** | *Skipped* (preserves upstream prose) | **Checked (`[WARN]`)** |

---

## 3. Audit Dimensions & Checks

### A. Open Standard & Directory Rules
1. **`SKILL.md` & Frontmatter Contract (All Skills):** Valid `---` YAML frontmatter; `name` ≤ 64 chars (`^[a-z0-9]+(-[a-z0-9]+)*$`, matching folder name); non-empty `description` ≤ 1024 chars; optional `compatibility` ≤ 500 chars.
2. **Standard Directory Anatomy (`origin: "user"` Skills):** Only `SKILL.md` (and optional `LICENSE*`) plus optional `scripts/`, `references/`, and `assets/` directories may exist at the skill root (organizational subfolders *inside* `references/`, `assets/`, or `scripts/` are allowed).
3. **Executable Permissions (All Skills):** Executable scripts inside `scripts/`, `tools/`, `bin/`, or carrying a `#!` shebang must have executable permissions (`chmod +x`).

### B. Frontmatter & Body Cross-Agent Neutrality (All Skills)
Must execute agnostically across **Antigravity**, **Claude Code**, **Cursor**, **GitHub Copilot**, **Windsurf**, **Codex**, **Gemini CLI**, **OpenCode**, **Qwen Code**, **Kimi Code CLI**, **Hermes Agent**, and **Grok (via host adapters)**:
1. **Zero Frontmatter Locks:** No `model:`, `vendor:`, `agent:`, `provider:`, or single-assistant phrasing inside `description`.
2. **Zero LLM Model Locks:** No hardcoded model IDs (`claude-3`, `claude-sonnet`, `gpt-4`, `gpt-5`, `o1`, `o3`, `gemini-1.5`, `gemini-2.5`, `qwen-`, `kimi-`, `grok-`).
3. **Zero Vendor Paths:** No `.claude/`, `~/.claude/`, `.gemini/`, `.cursor/`, `.copilot/`, `.windsurf/`, `.codex/`, `.qwen/`, `.opencode/`, `.kimi-code/`, `.hermes/`, `.cursorrules`, `.windsurfrules`, `.github/prompts/`, `CLAUDE.md`, or `QWEN.md` (must use `.agents/` and `AGENTS.md`).
4. **Zero Proprietary Tool / Assistant Coupling:** Flags single-client phrasing (*"ask Copilot"*, *"in Claude Code"*, `@copilot-plugins`), vendor metadata folders (`agents/openai.yaml`), and proprietary tool mandates (`TodoWrite`, `AskUserQuestion`, `NotebookEdit`, `openSimpleBrowser`, `#codebase`, `@workspace`).

### C. Authoring Optimization Checks (`origin: "user"` Only, or `--strict-all`)
1. **Description Precision:** Third-person voice with explicit `"Use when..."` and `"Do not use for..."` boundaries.
2. **1-Hop Reference Chains (`one level deep`):** Reference files inside `references/` should be linked directly from `SKILL.md` rather than hidden behind multi-hop `reference -> reference` chains.
3. **Concise `SKILL.md`:** Warn if `SKILL.md` exceeds 500 lines.

---

## 4. Execution Workflow

```bash
# 1. Audit all skills (automatically applies remote vs. user policy)
python3 .agents/skills/audit-skill/scripts/audit_skills.py [skill-name]

# 2. Fix executable permissions (all skills) & directory anatomy ('user' skills)
python3 .agents/scripts/agents-manager.py verify --fix

# 3. Preview & apply text cross-agent neutralization (requires user confirmation)
python3 .agents/scripts/agents-manager.py neutralize <skill-name>
```

---

## 5. Verification / Success Criteria

- Local (`user`) skills strictly adhere to `Standard Directory Anatomy`; imported (`remote`) skills retain clean upstream folder structure.
- `audit_skills.py` reports **0 `[ERROR]` findings** across frontmatter and body neutrality.
- `python3 .agents/scripts/agents-manager.py verify` passes with 0 errors.
