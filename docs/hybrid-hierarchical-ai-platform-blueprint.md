# Hybrid-Hierarchical AI Platform Blueprint

> **Core Principle**: *You are not building a collection of agents; you are building a software-coordinated organization of agents.*

This document captures the target architecture, organizational model, permission boundaries, memory strategy, and observability design for a **Level 2 Hybrid-Hierarchical AI Platform** built on top of `ai-frontend-core`.

*(Note: Specific technologies such as LangGraph, LiteLLM, Ollama, FastAPI, PostgreSQL, Redis, or Langfuse are baseline examples and can be swapped independently without rewriting agents, tools, or memory.)*

---

## 1. Logical Agent Organization (8 Core Roles)

Managers act as orchestration nodes and do not all require independent processes or dedicated models:

| ID | Role | Responsibility | Read Data | Write Files | Execute Code | Approve Actions |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **A0** | **Chief Supervisor** | Coordinate and distribute work | Yes | No | No | Request |
| **A1** | **Research Manager** | Manage research tasks | Yes | No | No | No |
| **A2** | **Researcher** | Investigate and gather evidence | Yes | No | No | No |
| **A3** | **Engineering Manager** | Coordinate technical development | Yes | No | No | No |
| **A4** | **Developer** | Implement solutions | Yes | Workspace | Sandbox | No |
| **A5** | **Analyst** | Analyze alternatives and risks | Yes | No | No | No |
| **A6** | **Critic** | Review results and challenge assumptions | Yes | No | Authorized tests | No |
| **A7** | **Validator** | Verify requirements and quality | Yes | Reports | Authorized tests | No |

> **Hard Rule**: No agent ever holds administrative permissions over the host machine.

---

## 2. Orchestration Workflow

1. **User Request** → **Supervisor: Task Planning** → **Task Classification & Routing**
2. **Parallel Execution**: `Research` and `Analysis` run independent subtasks in parallel.
3. **Result Aggregation** → **Engineering / Execution** (inside isolated sandbox).
4. **Critic & Validator**: Review implementation and verify requirements (maximum **2** Critic ↔ Developer revision cycles to prevent infinite loops).
5. **Approval Gate**: Human review when required.
6. **Final Delivery**: Supervisor presents results and remaining issues.

---

## 3. Internal Software Architecture (7 Logical Services)

1. **API**: Receive requests and expose status/results.
2. **Orchestrator**: Coordinate agents, state, routing, and checkpoints.
3. **Model Gateway**: Unified access to local and optional cloud models.
4. **Task Queue**: Manage asynchronous jobs.
5. **Database**: Persist workflow states and checkpoints.
6. **Observability**: Traceability, metrics, and audit logs.
7. **Execution**: Isolated sandboxes.

---

## 4. Model Routing Policy (By Profile, Not Fixed Per Agent)

Assign model **profiles** rather than hardcoding a single model per agent:

| Profile | Purpose | Strategy |
| :--- | :--- | :--- |
| `reasoning` | Planning & architecture | Highest-capacity local model |
| `research` | Information synthesis | General-purpose model |
| `coding` | Implementation | Coding-specialized model |
| `review` | Critical evaluation | Distinct model family from `coding` |
| `lightweight` | Classification & routing | Small, fast local model |

> **Explicit Cloud Policy**: Cloud usage must be explicit. Never automatically send private documents to external cloud providers on a local model error.

---

## 5. Semi-Autonomous Execution & 3-Tier Permissions

- **Level 1 — Allowed (Automatic)**: Read authorized docs, summarize, generate plans, write reports inside workspace, run authorized tests.
- **Level 2 — Supervised (Human Approval Required)**: Install new dependencies, access additional external sources, modify files outside workspace, use cloud providers with sensitive data.
- **Level 3 — Prohibited (Blocked by Default)**: Access host credentials, privileged containers, modify critical configs, external deployments without explicit authorization.

```mermaid
flowchart TD
    A["Agent proposes action"] --> B["Policy Engine"]
    B --> C{"Action allowed?"}
    C -->|Yes| D["Execute in sandbox"]
    C -->|No| E{"Approval eligible?"}
    E -->|No| F["Reject and log"]
    E -->|Yes| G["Pause workflow"]
    G --> H["Human reviews request"]
    H --> I{"Approved?"}
    I -->|Yes| D
    I -->|No| F
    D --> J["Record result"]
    F --> K["Return to supervisor"]
    J --> K
```

---

## 6. Shared Memory & Context Hygiene

To **minimize token consumption and prevent context pollution**, agents do **not** share raw conversation histories. They query targeted artifacts through a memory interface:

- **Working Memory**: Current task context.
- **Episodic Memory**: Project and execution history.
- **Semantic Memory**: Retrievable documents and knowledge.

---

## 7. Observability & Initial Acceptance Criteria

Track per-execution traces, supervisor decisions, task duration, errors/retries, **tokens per model**, estimated cloud cost, **cost per completed task**, and pending human approvals.

**Initial MVP Acceptance Criteria**:
1. Core agents collaborate end-to-end.
2. At least two different models can be selected.
3. State survives backend restarts.
4. Sensitive operations pause for human approval.
5. Errors do not cause infinite loops.
6. Results are queryable via API.

---

## 8. Engineering Department Specialization (On-Demand Subgraph)

Instead of a single `A4 Developer`, `A3 Engineering Manager` coordinates **8 on-demand specialists** (14 logical agents total across the platform, with **5–10 active simultaneously**):

- **A4.1 Software Architect**: Architecture, design patterns, tech selection, specs.
- **A4.2 Backend Developer**: APIs, auth, business logic, services.
- **A4.3 Frontend Developer**: UI components, responsive design, API integration.
- **A4.4 Database Engineer**: Schemas, SQL optimization, migrations.
- **A4.5 DevOps Engineer**: Docker, CI/CD, automation, observability.
- **A4.6 QA Engineer**: Unit, integration, E2E, regression (kept inside Engineering).
- **A4.7 Security Engineer**: Code review, dependencies, threat modeling.
- **A4.8 Integration Engineer**: Frontend/backend integration, API contracts, cross-system tests.

> **Architectural Rule**: Keep `QA Engineer` inside Engineering for development testing, while keeping `A7 Validator` independent at the top level for objective global verification.
