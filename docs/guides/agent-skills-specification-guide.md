# AI Agent Skills Specification & Authoring Guide

> **Canonical Engineering Standard for Authoring, Optimizing, and Auditing AI Agent Skills** in `.agents/skills/`, grounded in the open **Agent Skills Specification** and **Cross-Agent Neutrality** governance.

---

## 1. Official Reference Specifications

This workspace strictly adheres to the open **Agent Skills** industry standard and multi-agent implementation patterns:

- **Agent Skills Home:** [https://agentskills.io/home](https://agentskills.io/home)
- **Formal Specification:** [https://agentskills.io/specification](https://agentskills.io/specification)
- **Skill Creation Quickstart:** [https://agentskills.io/skill-creation/quickstart](https://agentskills.io/skill-creation/quickstart)
- **Best Practices:** [https://agentskills.io/skill-creation/best-practices](https://agentskills.io/skill-creation/best-practices)
- **Optimizing Descriptions:** [https://agentskills.io/skill-creation/optimizing-descriptions](https://agentskills.io/skill-creation/optimizing-descriptions)
- **Client Implementation Guide:** [https://agentskills.io/client-implementation/adding-skills-support](https://agentskills.io/client-implementation/adding-skills-support)
- **Microsoft Agent Framework Skills:** [https://learn.microsoft.com/en-us/agent-framework/agents/skills?pivots=programming-language-csharp](https://learn.microsoft.com/en-us/agent-framework/agents/skills?pivots=programming-language-csharp)
- **Complete AI Agent Skills Guide:** [https://skillmd.com/blog/ai-agent-skills-complete-guide](https://skillmd.com/blog/ai-agent-skills-complete-guide)

---

## 2. Standard Directory Anatomy

Every skill lives inside `.agents/skills/<skill-name>/` and must contain a `SKILL.md` entrypoint alongside optional supporting directories:

```text
.agents/skills/<skill-name>/
├── SKILL.md       # [REQUIRED] YAML frontmatter + Markdown procedural instructions
├── scripts/       # [OPTIONAL] Deterministic executable code (Python, Bash, Node.js; chmod +x)
├── references/    # [OPTIONAL] Deep documentation & guides (subfolders allowed; 1-hop links from SKILL.md)
└── assets/        # [OPTIONAL] Static templates, schemas, starter configs, examples (subfolders allowed)
```

### Directory & File Reference Rules
1. **Folder Name Match:** `<skill-name>` must match the `name` field in `SKILL.md` YAML frontmatter.
2. **Root Purity & Subfolders:** At the skill root, only `SKILL.md` (plus optional `LICENSE*`) and `{scripts/, references/, assets/}` may exist. Organizational subfolders *inside* `references/`, `assets/`, or `scripts/` (e.g., `references/extensions/permissions.md` or `references/webstore/privacy-policy.md`) **are permitted**.
3. **One-Hop Reference Depth (`one level deep` from `SKILL.md`):** Per `agentskills.io/specification`, *"keep file references one level deep from `SKILL.md`"* refers to **link hops**, not disk subfolders: link directly from `SKILL.md` to `references/...` files in 1 hop rather than chaining `SKILL.md` → `overview.md` → `details.md`.
4. **Executable `scripts/`:** All scripts in `scripts/` must have executable permissions (`chmod +x`) and use relative paths or workspace-relative arguments—never hardcoded local user paths (`/Users/...` or `/home/...`).

---

## 3. `SKILL.md` Format & YAML Frontmatter Contract

Every `SKILL.md` begins with YAML frontmatter enclosed in `---` delimiters, followed by structured Markdown instructions.

### Frontmatter Fields

| Field | Required | Constraints | Purpose & Validation Rule |
| :--- | :---: | :--- | :--- |
| **`name`** | **Yes** | `string`, max `64` chars | Lowercase alphanumeric and hyphens only (`^[a-z0-9]+(-[a-z0-9]+)*$`). Must match parent directory name. |
| **`description`** | **Yes** | `string`, max `1024` chars, non-empty | Primary discovery signal read at startup. Must explain **what** the skill does, **when** to use it, and **when NOT to use it**. |
| **`compatibility`** | No | `string`, max `500` chars | Environment prerequisites (e.g., `Python 3.10+, Figma MCP, Node.js 18+`). |
| **`license`** | No | `string` | SPDX license identifier (e.g., `MIT`, `Apache-2.0`) or bundled license reference. |
| **`metadata`** | No | `map[string]string` | Arbitrary key-value pairs (e.g., `author`, `version`, `category`). |
| **`allowed-tools`** | No | `string` (space-delimited) | *Experimental:* Pre-approved tools the skill may invoke. |

> [!CAUTION]
> **Cross-Agent Neutrality (Rule 2 of `AGENTS.md`):** Never include hardcoded model locks (such as `model: claude-3-5-sonnet` or `model: gpt-4o`) or vendor-specific directory assumptions (`.claude/`, `.gemini/`, `.cursor/`) inside `SKILL.md`. Skills must execute agnostically across **Antigravity**, **Claude Code**, **Cursor**, **GitHub Copilot**, **Windsurf**, **Codex**, and **Gemini CLI**.

---

## 4. Progressive Disclosure Execution Model

To prevent context window bloat when dozens of skills are installed, compliant AI clients load skills in **three lazy stages**:

```text
 [STAGE 1: Discovery]         [STAGE 2: Activation]          [STAGE 3: Execution]
  (Session Startup)            (User Intent Matches)          (On-Demand Tooling)
┌────────────────────────┐   ┌────────────────────────┐   ┌────────────────────────┐
│ Ingests ONLY:          │   │ Loads full body of:    │   │ Reads/Runs on demand:  │
│ • name                 │──▶│ • SKILL.md Markdown    │──▶│ • scripts/...          │
│ • description          │   │ • workflows & rules    │   │ • references/...       │
│ (~40–80 tokens/skill)  │   │ (keep < 500 lines)     │   │ • assets/...           │
└────────────────────────┘   └────────────────────────┘   └────────────────────────┘
```

1. **Discovery:** At startup, the assistant only ingests `name` and `description` (~50 tokens per skill).
2. **Activation:** When a user request matches the `description`, the assistant loads the full `SKILL.md` body into context.
3. **Execution:** Supporting files in `references/` or scripts in `scripts/` are loaded or executed only when needed.

---

## 5. Optimizing `description` for High Trigger Accuracy

Because Stage 1 Discovery relies **exclusively** on `name` and `description`, poor descriptions cause **false positives** (wasting tokens) or **missed activations** (the agent ignores the skill).

### The Golden Formula
Write descriptions in the **third person**, using concrete domain keywords and explicit boundaries:

```yaml
description: >
  [WHAT the skill does in 3rd person].
  Use when [TRIGGER conditions, user intent, and exact key phrases].
  Do not use for [NEGATIVE TRIGGERS / excluded scopes].
```

### Example Comparison

❌ **Weak Description:**
```yaml
description: Helps with CSS and testing.
```

✅ **Optimized Description:**
```yaml
description: >
  Audits and fixes WCAG 2.2 accessibility issues in React and HTML components using
  axe-core and keyboard navigation checks. Use when the user asks to "audit accessibility",
  "fix ARIA roles", or "check contrast and focus traps". Do not use for backend API
  security reviews or Markdown documentation accessibility.
```

---

## 6. Authoring Best Practices

1. **Ground in Real Workflows:** Base skills on concrete operational runbooks, APIs, and project invariants—not generic LLM boilerplate.
2. **Keep `SKILL.md` Focused (< 500 lines):** Move lengthy reference tables, schemas, or examples into `references/` and link to them cleanly from `SKILL.md`.
3. **Offload Deterministic Work to `scripts/`:** Use Python/Bash/Node scripts for exact parsing, file validation, regex checks, and checksums rather than asking the LLM to perform mechanical tasks manually.
4. **English Only (Rule 3 of `AGENTS.md`):** Write all skill frontmatter, instructions, comments, and references strictly in English for optimal tokenization across all models.
5. **Define Clear Completion Criteria:** Every `SKILL.md` must specify:
   - **Preconditions / Inputs**
   - **Step-by-Step Workflow**
   - **Verification / Success Criteria**

---

## 7. Dual-Origin Policy: Local Skills vs. Imported Skills

When maintaining `.agents/skills/`, this workspace distinguishes between **User-Created Skills (`origin: "user"`)** and **Imported Upstream Skills (`origin: "remote"`)**:

| Policy Dimension | Imported Skill (`origin: "remote"`) | User-Created Skill (`origin: "user"`) |
| :--- | :--- | :--- |
| **Core Principle** | **Upstream Fidelity + Surgical Neutrality** (clean, zero-conflict `agents-manager.py update`) | **Full Open Standard Excellence** (`agentskills.io` authoring best practices) |
| **Directory Structure** | **Preserved Intact from Upstream:** Keeps upstream directories (`guides/`, `templates/`, `tools/`, etc.) per `agentskills.io` (`... # Any additional files or directories`); requires `SKILL.md` + `chmod +x` on scripts | **Standard Directory Anatomy Mandatory:** Strictly `SKILL.md` + optional `{scripts/, references/, assets/}` at root |
| **Frontmatter Neutrality** | **Mandatory:** Strip `model:`, `vendor:`, `agent:` locks & single-assistant coupling in `description` | **Mandatory:** 100% model- and vendor-agnostic frontmatter |
| **Body Model, Assistant & Tool Neutrality** | **Mandatory:** Neutralize locks to any single assistant/tool (**Antigravity**, **Claude Code**, **Cursor**, **GitHub Copilot**, **Windsurf**, **Codex**, **Gemini CLI**) and vendor paths (`.claude/`, `.gemini/`, `.cursor/`, `~/.copilot/`, `.windsurf/`, `.codex/`) | **Mandatory:** Universal cross-agent instructions and `.agents/` paths |
| **Description Style & Prose Length Rewrites** | **Do NOT modify:** Keep upstream phrasing and `SKILL.md` prose intact | **Enforced:** 3rd-person `What + When + Do not use for`, 1-hop reference links, `< 500` lines |

---

## 8. Workspace Lifecycle & Auditing (`audit-skill`)

In this workspace, every new, imported, or existing skill is governed by [`AGENTS.md`](../../AGENTS.md) and verified through our automated tooling:

```bash
# 1. Scaffold a new local skill (origin: "user")
python3 .agents/scripts/agents-manager.py create skill <skill-name> --author "<name>" --description "..."

# 2. Audit skill(s) — automatically applies remote (neutrality-only) vs. user (full-spec) rules
python3 .agents/skills/audit-skill/scripts/audit_skills.py [skill-name]

# 3. Preview and surgically neutralize detected model/vendor/tool locks (requires user confirmation)
python3 .agents/scripts/agents-manager.py neutralize <skill-name>

# 4. Verify workspace invariants and permissions
python3 .agents/scripts/agents-manager.py verify
```

### Mandatory Checklist Before Committing a Skill
- [ ] Lives canonically in `.agents/skills/<skill-name>/SKILL.md`.
- [ ] Passes `audit-skill` with **0 Frontmatter or Body Cross-Agent Neutrality violations** across Antigravity, Claude Code, Cursor, GitHub Copilot, Windsurf, Codex, and Gemini CLI.
- [ ] If `origin: "remote"`, preserves upstream content untouched outside surgical neutrality fixes (approved by the user).
- [ ] Written strictly in **English**.
- [ ] Registered in [`.agents/registry.json`](../../.agents/registry.json) (`origin: "user"` or `"remote"`).
- [ ] Documented in [`docs/reference/agent-resources-catalog.md`](../reference/agent-resources-catalog.md) under the appropriate domain category and subcategory.
