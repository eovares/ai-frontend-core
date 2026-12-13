---
title: Multi-Model AI Sandbox and Agent Orchestration Architecture
version: 1.0
date_created: 2026-12-06
last_updated: 2026-12-13
owner: ai-frontend-core
tags:
  - architecture
  - sandbox
  - orchestration
  - multi-model
  - ai-core
---

# Introduction

This specification defines the architecture, requirements, and operational boundaries for a **hybrid, multi-model AI sandbox and multi-agent orchestration system** integrated into `ai-frontend-core` (`.agents/` and `ai-core`). It enables multiple specialized AI agents to collaborate through structured handoffs, switch between local and free-tier cloud models without vendor lock-in, and execute code safely across local workstations, Docker/Devcontainers, and remote runners.

## 1. Purpose & Scope

- **Purpose**: Provide a zero-cost, open-source, provider-agnostic multi-agent laboratory built on top of `ai-frontend-core` (`AGENTS.md`, `.agents/`, `ai-core`), avoiding heavy standalone infrastructure (such as external databases or custom web dashboards) unless explicitly required later.
- **Scope**:
  - **In Scope**: 5-role agent orchestration, structured handoff contracts, iteration/token budgets, hybrid Model Gateway (Ollama + LiteLLM + optional free-tier cloud APIs), isolated execution sandboxes (Docker/Devcontainer + OS-level), and `ai-core` profile/distribution integration.
  - **Out of Scope**: Paid enterprise SaaS orchestrators, custom web UIs, or storing credentials inside `.agents/` or versioned Git files.
- **Intended Audience**: AI coding assistants (Antigravity, Claude Code, Cursor, OpenCode, Codex, Copilot, Gemini CLI, Qwen, Hermes) and human maintainers of `ai-frontend-core`.

## 2. Definitions

| Term | Definition |
| :--- | :--- |
| **`ai-core`** | The CLI (`agents-manager.py`) that attaches, profiles, syncs, and detaches `.agents/` resources into target repositories. |
| **Model Gateway** | An OpenAI-compatible proxy (e.g., LiteLLM on port `4000`) routing agent requests to local inference (Ollama) or free-tier cloud APIs. |
| **Structured Handoff** | A bounded, schema-consistent output (requirements list, diff summary, defect list, or PASS/FAIL verdict) passed between agents instead of open-ended chat. |
| **Sandbox** | An isolated execution environment (OS sandbox, rootless Docker/Devcontainer, or ephemeral remote runner) restricting filesystem, network egress, and secrets. |
| **IP-Leak Protection** | `ai-core` mechanisms (`.git/info/exclude`, `.agents/aiignore`, and `prevent-ai-ip-leak` pre-commit hook) preventing private AI assets from entering target Git histories. |

## 3. Requirements, Constraints & Guidelines

### Functional Requirements
- **REQ-001 (5-Role Orchestration)**: The system shall define five distinct agent roles—**Supervisor**, **Researcher**, **Developer**, **Critic**, and **Validator**—coordinated via a hub-and-spoke pattern led by the Supervisor.
- **REQ-002 (Structured Handoffs & Loop Prevention)**: Agents shall exchange structured task results rather than unbounded free-form chat, enforcing `max_iterations` (default: 2 Developer–Critic cycles), per-task timeouts, and human approval before sensitive actions (merging, force-push, pushing to `main`, file or remote branch deletion, deployment). Pushing a new branch of an accepted task and opening its pull request needs no approval (`AGENTS.md`, rule 11, Push Approval).
- **REQ-003 (Provider-Agnostic Model Gateway)**: All agents and CLI tools shall connect to an OpenAI-compatible endpoint (e.g., LiteLLM Proxy) capable of routing to local models (`ollama_chat/<model>`) and optional free-tier cloud providers (e.g., Gemini, Groq, OpenRouter) with fallback policies.
- **REQ-004 (Hybrid Deployment)**: The architecture shall operate in three modes: local workstation (`ai-core attach --mode symlink`), containerized/Devcontainer (`--mode copy`), and remote/cloud runners (`--mode copy`).
- **REQ-005 (Composable `ai-core` Profile)**: Sandbox and orchestration assets shall be packaged as a composable profile (e.g., `sandbox`) in `.agents/profiles.json` so target repositories can attach them selectively.
- **REQ-006 (Automated Verification)**: A verification script shall validate sandbox containment (host secrets absent, outside writes blocked, unauthorized egress blocked, non-root execution) and positive paths (package install, tests, model gateway reachability).
- **REQ-007 (Decoupled Orchestration Engine)**: The orchestration engine shall be modular and decoupled from the Model Gateway, tools/MCP, and memory/context layers so the orchestrator can be swapped (e.g., native subagents, LangGraph, or custom state machine) without modifying models, tools, or memory.

### Quality Attributes (ISO/IEC 25010)
All components in this architecture and attached target projects shall adhere to the ISO/IEC 25010 quality model:
- **Functional Suitability**: Complete, accurate fulfillment of the 5-role workflow and sandbox boundaries.
- **Performance Efficiency**: Resource-aware model routing, iteration budgets, and fast local execution.
- **Compatibility & Interoperability**: OpenAI-compatible Model Gateway and cross-agent `.agents/` standards.
- **Interaction Capability (Usability)**: Clear CLI (`ai-core`), structured handoffs, and human-in-the-loop approval gates.
- **Reliability (Availability, Fault Tolerance, Recoverability, Robustness)**: Fallback routing, timeouts, and ephemeral/recoverable sandboxes.
- **Security**: Least-privilege filesystem/network isolation, secret hygiene, and IP-leak prevention.
- **Maintainability (Modularity, Reusability, Testability, Observability)**: Decoupled layers, composable `ai-core` profiles, automated verification, and structured logging/traces.
- **Flexibility (Adaptability, Scalability, Portability)**: Hybrid deployment across local workstations, Docker/Devcontainers, and remote runners.

### Security Requirements
- **SEC-001 (Filesystem Isolation)**: Sandboxes shall mount only the target project directory read-write and never mount `~`, `~/.ssh`, `~/.aws`, `~/.config`, or `/var/run/docker.sock`.
- **SEC-002 (Network Egress Control)**: Sandboxes shall deny outbound network traffic by default, allowlisting only the Model Gateway, package registries, and git hosts, while blocking link-local/metadata IPs (`169.254.169.254`).
- **SEC-003 (Secret & Credential Hygiene)**: Real API keys shall never be baked into `.agents/mcp.json`, `Dockerfile`, or `litellm` configs; local overrides shall use `.agents/mcp.local.json` or host-injected environment variables.
- **SEC-004 (IP-Leak Prevention)**: Target repositories shall keep `.agents/` excluded via `.git/info/exclude` and guarded by `prevent-ai-ip-leak`.

### Constraints & Guidelines
- **CON-001 (Zero-Cost Software)**: All gateway, container, and orchestration components shall use free, open-source software.
- **CON-002 (Ollama Chat Endpoint)**: LiteLLM configurations for Ollama shall use the `ollama_chat/` prefix (targeting `/api/chat`) rather than `ollama/` to preserve multi-turn history and tool-calling reliability.
- **CON-003 (Resource Guardrails)**: LiteLLM Virtual Keys or rate limits (RPM/TPM) shall be used to prevent runaway agent loops from exhausting local CPU/GPU/VRAM.
- **GUD-001 (Model-to-Role Alignment)**: Assign general reasoning models to Supervisor, general instruction models to Researcher, coding-specialized models to Developer, a different model family to Critic, and smaller/fast instruction models to Validator.
- **GUD-002 (Containerized Node/Playwright)**: Use `sandbox-npm-install` patterns when running Node builds or Playwright inside Docker with `virtiofs` mounts.

## 4. Architecture Overview

### 4.1 Agent Collaboration Flow

```text
User Objective
   │
   ▼
[1. Supervisor] ──► Decomposes objective, assigns tasks, enforces budgets
   │
   ├──► [2. Researcher] ──► Requirements, constraints, evidence summary
   │
   ├──► [3. Developer]  ──► Implements & runs tests inside isolated Sandbox
   │         ▲
   │         │ (max 2 revision cycles)
   ├──► [4. Critic]     ──► Reviews diff/assumptions (different model family)
   │
   └──► [5. Validator]  ──► Verifies requirements & test evidence (PASS/FAIL)
   │
   ▼
Supervisor delivers final summary + human approval gate for sensitive actions
```

### 4.2 Hybrid Model Gateway

- **Local Inference**: Ollama (`http://localhost:11434`) serving coding and instruction models via `ollama_chat/<model>`.
- **Gateway**: LiteLLM Proxy (`http://localhost:4000/v1`) providing a unified OpenAI-compatible API, fallback routing, and per-agent rate limits.
- **Cloud Free-Tier (Optional)**: Configured as fallback targets in LiteLLM when local VRAM is insufficient.

## 5. Verification & Acceptance Criteria

1. `python3 .agents/scripts/agents-manager.py verify --run-core-hooks` passes with 0 errors.
2. `ai-core attach <target> --profile sandbox --mode copy` produces zero `git status` entries in the target repository.
3. Sandbox verification script confirms:
   - Host credentials (`~/.ssh`, `~/.aws`) are inaccessible.
   - Writes outside the project directory fail.
   - Unauthorized egress and metadata IPs are blocked.
   - Model Gateway (`localhost:4000/v1`) and project tests succeed.
