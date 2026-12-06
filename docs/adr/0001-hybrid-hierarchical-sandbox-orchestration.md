# ADR-0001: Level 2 Hybrid Hierarchical Multi-Model Sandbox Orchestration

- **Status**: Accepted
- **Date**: 2026-12-06
- **Deciders**: `ai-frontend-core`
- **Related Spec**: [spec-architecture-multi-model-sandbox-orchestration.md](../../spec/spec-architecture-multi-model-sandbox-orchestration.md)

## Context

`ai-frontend-core` needs a zero-cost, provider-agnostic multi-agent sandbox and orchestration architecture that works across local workstations, Docker/Devcontainers, and remote runners, while adhering to ISO/IEC 25010 quality attributes and strict IP-leak protection (`ai-core`).

## Decision

Adopt **Level 2 — Hybrid Hierarchical Orchestration** built incrementally on top of `.agents/` and `ai-core`:

1. **Decoupled Orchestration Engine (`REQ-007`)**: Keep orchestration separate from models, tools (MCP), and memory (`.agents/instructions/*-memory.md`, `.agents/context/`). Use native subagents for IDE/CLI workflows and **LangGraph** as the primary programmatic orchestrator for stateful, conditional, bounded-cycle workflows.
2. **Hierarchical + Sequential + Iterative + Parallel Patterns**: A central **Supervisor** coordinates specialized teams (**Research**, **Development**, **Analysis/Critic**, **QA/Validator**) using structured handoffs and hard iteration/timeout budgets.
3. **Hybrid Model Gateway**: Use **LiteLLM Proxy** (OpenAI-compatible) routing to **Ollama** (`ollama_chat/<model>`) for local inference and optional free-tier cloud APIs as fallbacks.
4. **Isolated Execution Sandbox**: Run code generation, package installs, and Playwright/E2E tests inside rootless Docker/Devcontainers with `ai-core attach --profile sandbox --mode copy`.

## Alternatives Considered

- **Level 1 (Simple Orchestrator)**: Too limited for specialized teams and multi-model routing.
- **Level 3 (Distributed Multi-Agent Platform)**: Excessive operational overhead (multi-node queues, Postgres/Redis) for a free local-first laboratory; violates YAGNI.

## Consequences

- **Positive**: Zero vendor lock-in, incremental complexity, full portability via `ai-core`, and clean separation of concerns.
- **Negative**: Requires maintaining a LiteLLM config and container template alongside `.agents/` profiles.
