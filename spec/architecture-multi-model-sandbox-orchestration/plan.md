---
title: Implementation Plan — Level 2 Hybrid Multi-Model Sandbox & Orchestration
version: 1.0
date_created: 2026-12-06
spec: spec/architecture-multi-model-sandbox-orchestration/spec.md
adr: docs/adr/0001-hybrid-hierarchical-sandbox-orchestration.md
---

# Implementation Plan

## Phase 1: Sandbox Profile, Instructions & Verification
- **Goal**: Establish the `sandbox` profile in `.agents/profiles.json`, sandbox rules, and an automated containment verification script.
- **Deliverables**:
  - `.agents/instructions/sandbox.md` (filesystem, network egress, secrets, and `ai-core` mode rules)
  - `.agents/scripts/verify-sandbox.sh` (automated negative + positive containment checks)
  - `sandbox` profile entry in `.agents/profiles.json`
  - Lockstep updates to `.agents/registry.json` and `docs/reference/agent-resources-catalog.md`

## Phase 2: 5-Role Orchestration Agents & Contracts
- **Goal**: Define the 5 specialized roles with structured handoff contracts and iteration budgets.
- **Deliverables**:
  - `.agents/agents/orchestrator-supervisor.md`
  - Align/link `.agents/agents/task-researcher.md`, `developer` role, `critic` role, and `qa-subagent.md`
  - Structured handoff schema / contract template in `.agents/schemas/`

## Phase 3: Hybrid Model Gateway (Ollama + LiteLLM)
- **Goal**: Provide a ready-to-run, zero-cost OpenAI-compatible gateway template.
- **Deliverables**:
  - `sandbox/litellm/config.yaml` (using `ollama_chat/` prefix, timeouts, fallbacks, and virtual key / rate-limit guidance)
  - `.env.example` (no real secrets)

## Phase 4: Containerized Execution Sandbox (Docker / Devcontainer)
- **Goal**: Provide a rootless, non-privileged container template for `Developer` and `Validator` execution.
- **Deliverables**:
  - `sandbox/Dockerfile` and `.devcontainer/devcontainer.json` (or template)
  - Integration with `sandbox-npm-install` for `virtiofs` Node/Playwright builds
  - `ai-core attach --profile sandbox --mode copy` end-to-end verification

## Phase 5: Quality Gate & Release
- **Goal**: Verify all ISO/IEC 25010 attributes, run `verify --run-core-hooks`, `audit_skills.py`, `unittest`, update `CHANGELOG.md`, and commit.
