# Hybrid-Hierarchical AI Platform Blueprint

> **Core Thesis**: *You are not building a collection of agents; you are building a software-coordinated organization of agents.*

This document is the expert-level technical architecture reference for a **Level 2 Hybrid-Hierarchical Multi-Model AI Platform** built on top of `ai-frontend-core`. It establishes the organizational structure, orchestration engine design, internal services, model routing policy, context engineering, runtime security, observability, and ISO/IEC 25010 quality alignment.

---

## 1. Executive Thesis & Architectural Principles

Treating multi-agent systems as unstructured group chats leads to infinite loops, runaway token bills, context degradation, and unpredictable side effects. A production-grade AI laboratory operates instead as a **software-coordinated organization** governed by deterministic state machines, explicit permission boundaries, and targeted memory retrieval.

### Core Architectural Principles

1. **Decoupled Orchestration Engine (`REQ-007`)**: The orchestrator is strictly decoupled from the Model Gateway, tool registry (`.agents/mcp.json`), memory layers, and execution sandboxes. Specific baseline technologies (e.g., LangGraph, LiteLLM, Ollama, FastAPI, PostgreSQL, Redis, Langfuse) are replaceable implementations behind clean interfaces—never hardwired into agent logic.
2. **Bounded Collaboration Over Free-Form Chat**: Agents communicate through structured handoffs (`.agents/schemas/handoff.schema.json`) and explicit iteration caps rather than open-ended conversational loops.
3. **Zero Host Privilege & Defense in Depth**: No agent ever holds administrative permissions on the host machine. Code execution is isolated in ephemeral, non-privileged sandboxes.
4. **Cross-Agent & `ai-core` Alignment**:
   - Specification: [spec-architecture-multi-model-sandbox-orchestration.md](../../spec/architecture-multi-model-sandbox-orchestration/spec.md)
   - Decision Record: [ADR-0001: Hybrid-Hierarchical Sandbox Orchestration](../adr/0001-hybrid-hierarchical-sandbox-orchestration.md)
   - Quality Standard: [quality-iso25010.md](../../.agents/instructions/quality-iso25010.md)
   - Sandbox Rules: [sandbox.md](../../.agents/instructions/sandbox.md)

---

## 2. Logical Agent Organization & RBAC Permission Matrix

The platform organizes **8 core logical roles** across four functional teams. Importantly, **managers act as orchestration nodes** (routing, decomposing, and aggregating state); they do not all need to run as separate OS processes or consume dedicated LLM instances.

### 2.1 Core Role Matrix (A0–A7)

| ID | Role | Primary Responsibility | Read Data | Write Files | Execute Code | Approve Actions |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **A0** | **Chief Supervisor** | Decompose objectives, route workflows, enforce budgets | Yes | No | No | Request |
| **A1** | **Research Manager** | Scope and coordinate parallel research tasks | Yes | No | No | No |
| **A2** | **Researcher** | Investigate sources, gather evidence, produce briefs | Yes | No | No | No |
| **A3** | **Engineering Manager** | Coordinate technical planning and developer specialists | Yes | No | No | No |
| **A4** | **Developer** | Implement solutions and prototypes inside sandbox | Yes | Workspace | Sandbox | No |
| **A5** | **Analyst** | Analyze alternatives, trade-offs, and technical risks | Yes | No | No | No |
| **A6** | **Critic** | Challenge assumptions, review code/outputs, report defects | Yes | No | Authorized tests | No |
| **A7** | **Validator** | Independently verify requirements, test evidence, and quality | Yes | Reports | Authorized tests | No |

> **Hard Rule**: No agent ever holds administrative permissions over the host machine.

### 2.2 Departmental Capacity & Concurrency Target

When expanding `A4 Developer` into the full Engineering Department subgraph (Section 8), the platform defines **14 logical roles** across five layers, while keeping **5–10 agents active concurrently** in the initial configuration to protect local RAM/VRAM and free-tier quotas:

| Level | Department / Layer | Logical Agent Count | Activation Strategy |
| :--- | :--- | :---: | :--- |
| **A0** | Chief Supervisor | 1 | Always active as workflow root |
| **A1** | Research Department (`Research Manager` + `Researcher`) | 2 | Active during discovery/research phases |
| **A2** | Engineering Department (`Engineering Manager` + 8 specialists) | 9 | Subgraph invoked on demand; only required specialists activate |
| **A3** | Analysis Department (`Analyst`) | 1 | Active for trade-off and risk evaluation |
| **A4** | Quality Department (`Critic` / `Validator`) | 1+ | Independent review and acceptance verification |
| **Total** | **Platform Organization** | **14 logical roles** | **5–10 active concurrently** |

---

## 3. Orchestration Patterns, Workflow & Crash Recovery

### 3.1 Five Orchestration Patterns

No single coordination pattern fits every problem. The platform supports five patterns and combines **Hierarchical + Sequential + Parallel + Iterative** as the Level 2 default, introducing **Dynamic** routing incrementally:

| Pattern | Mechanism | Best Used For |
| :--- | :--- | :--- |
| **A. Sequential** | Linear handoff (`Research -> Planning -> Development -> Review`) | Predictable, repeatable pipelines |
| **B. Parallel** | Concurrent fan-out (`Research A + Research B + Analysis -> Aggregation`) | Independent discovery and multi-angle analysis |
| **C. Hierarchical** | Central supervisor delegates to team managers/subgraphs | Complex multi-domain projects (primary architecture) |
| **D. Iterative** | Bounded review-fix-retest cycles (`Developer <-> Critic`) | Coding, debugging, and quality assurance |
| **E. Dynamic** | Runtime selection of agents/paths based on intermediate results | Advanced experimental workflows (adopted gradually) |

### 3.2 Primary Workflow Topology

```mermaid
flowchart TD
    U["1. User Request"] --> S["2. Chief Supervisor: Task Planning"]
    S --> R["3. Task Classification & Routing"]
    R --> RES["Research Department (Parallel Subtasks)"]
    R --> ANA["Analysis Department (Parallel Subtasks)"]
    RES --> AGG["4. Result Aggregation"]
    ANA --> AGG
    AGG --> ENG["5. Engineering / Execution (Isolated Sandbox)"]
    ENG --> CRIT["6. Critic Review"]
    CRIT -->|"Defects found (max 2 cycles)"| ENG
    CRIT -->|"Review passed"| VAL["7. Validator Verification"]
    VAL --> GATE{"8. Approval Gate (Human Review if Sensitive)"}
    GATE -->|"Approved or Auto-Allowed"| DEL["9. Final Delivery"]
    GATE -->|"Rejected"| S
```

### 3.3 End-to-End Walkthrough Example

**User Request**: *"Research a technology, build a prototype, and evaluate its results."*

1. **Chief Supervisor (`A0`)** decomposes the objective into discovery, evaluation, prototyping, and verification tasks with strict iteration/timeout budgets.
2. **Research Manager (`A1`)** assigns two independent parallel discovery subtasks.
3. **Researcher (`A2`)** gathers documentation, benchmarks, and constraints, storing a concise report in Semantic/Working memory.
4. **Analyst (`A5`)** retrieves the report and evaluates alternatives, trade-offs, and risks.
5. **Engineering Manager (`A3`)** produces the technical implementation plan from the distilled findings.
6. **Developer (`A4` / Engineering Subgraph)** implements the prototype and runs unit/integration tests inside an isolated sandbox.
7. **Critic (`A6`)** inspects the implementation and test outputs using a **distinct model family** from the Developer. If defects are found, execution loops back to `Developer` up to a hard cap of **2 revision cycles**.
8. **Validator (`A7`)** independently checks the original user requirements against test evidence and produces the verification report.
9. **Chief Supervisor (`A0`)** triggers any required human approval gates and delivers the final artifacts, test summary, and remaining caveats.

### 3.4 Orchestration Engine Internals & Crash Recovery

To satisfy production reliability across long-running coding or research workflows, the orchestration engine implements five internal modules:

1. **Shared State Schema**: Typed workflow state holding `task_id`, active node, artifact pointers (not raw blobs), iteration counters, pending approval tokens, and budget telemetry.
2. **Model Gateway Client**: Profile-based interface (`reasoning`, `research`, `coding`, `review`, `lightweight`) abstracting local and cloud endpoints.
3. **Specialized Agent Nodes**: Stateless execution wrappers binding role instructions, scoped MCP tools, and memory namespaces.
4. **Supervisor & Main Graph**: Conditional router enforcing `max_iterations`, timeouts, and Level 2 approval pauses.
5. **Durable Checkpointing & Replay-Based Crash Recovery**:
   - **State Persistence**: Serialize workflow state (active graph node, artifact pointers, scratchpad refs, retry counts) into durable storage (SQLite/PostgreSQL/Redis) at every state transition and tool boundary.
   - **Replay-Based Recovery**: On backend restart, network drop, or rate-limit failure, reconstruct the trace context and resume from the **last valid checkpoint boundary** rather than restarting from scratch.
   - **Telemetry-Driven Healing**: Inspect recorded failure telemetry (`error.type`, timeout, OOM) to adjust retry strategy or escalate to the Supervisor instead of repeating identical failing calls.

---

## 4. Internal Software Architecture (7 Logical Services) & Control API

The platform separates responsibilities into **seven logical services** (deployable as lightweight local processes or containers):

| # | Logical Service | Core Responsibility |
| :--- | :--- | :--- |
| **1** | **API** | Receive user objectives, serve status/artifacts, handle human approvals |
| **2** | **Orchestrator** | Coordinate agents, graph transitions, iteration limits, and checkpoints |
| **3** | **Model Gateway** | Provide unified OpenAI-compatible routing across Ollama and optional cloud APIs |
| **4** | **Task Queue** | Manage asynchronous background jobs, retries, and concurrency limits |
| **5** | **Database** | Persist workflow state, checkpoints, episodic summaries, and audit logs |
| **6** | **Observability** | Capture OpenTelemetry traces, token metrics, cost attribution, and failure logs |
| **7** | **Execution** | Provision and clean up isolated Docker/Devcontainer/OS sandboxes |

### 4.1 Control API Surface

| Method & Endpoint | Purpose |
| :--- | :--- |
| `POST /api/v1/runs` | Submit a new user objective with optional profile, budget, and privacy flags |
| `GET /api/v1/runs/{run_id}` | Inspect current workflow state, active agent, iteration count, and cost-to-date |
| `GET /api/v1/runs/{run_id}/artifacts` | Retrieve structured handoffs, reports, diffs, and validation verdicts |
| `GET /api/v1/approvals/pending` | List paused workflows awaiting Level 2 human sign-off (with intent and diff payload) |
| `POST /api/v1/approvals/{approval_id}` | Approve or reject a paused action (`decision`, `reason`, `reviewer`) and resume graph |
| `POST /api/v1/runs/{run_id}/control` | Pause, resume from checkpoint, or cancel an active workflow |
| `GET /api/v1/telemetry/summary` | Query tokens per model, error rates, latency, and **cost per completed task** |
| `WS /ws/runs/{run_id}` | Stream real-time agent state transitions, logs, and approval prompts to Control Center |

### 4.2 Infrastructure Configuration

- **Containers / Sandboxes**: Rootless, non-privileged container definitions (`sandbox/Dockerfile`) with `ai-core attach --profile sandbox --mode copy`.
- **Environment Variables**: Template-driven (`.env.example`) for `OLLAMA_API_BASE`, `OPENAI_BASE_URL`, virtual keys, and optional cloud credentials—never committed with real secrets.
- **Model Gateway**: Central configuration (`sandbox/litellm/config.yaml`) managing timeouts, retries, and virtual-key rate limits.

---

## 5. Hybrid Model Routing Policy & Privacy-Preserving Gateway

### 5.1 Profile-Based Routing (Decoupled from Agent Names)

Agents never hardcode vendor model IDs. Instead, each agent requests a **capability profile** resolved by the Model Gateway:

| Model Profile | Target Workload | Selection Strategy |
| :--- | :--- | :--- |
| `reasoning` | Task planning, architecture, complex synthesis | Highest-capacity local reasoning model |
| `research` | Evidence synthesis, summarization, documentation | Strong general-purpose instruction model |
| `coding` | Code generation, refactoring, test authoring | Coding-specialized model |
| `review` | Critical review, defect hunting, assumption checks | **Distinct model family** from `coding` to avoid shared blind spots |
| `lightweight` | Classification, routing, schema formatting | Small, fast local model (`3B–7B`) |

### 5.2 Explicit Cloud & Data-Privacy Policy

> **Privacy Hard Rule**: Cloud inference must be **explicitly authorized per task or data classification**. The gateway must **never** automatically fail over private repositories, credentials, or sensitive documents to external cloud providers simply because a local model errored or timed out.

### 5.3 Local Inference Best Practices (Ollama + Gateway)

- **Always use `ollama_chat/`**: Target Ollama's `/api/chat` endpoint rather than legacy `/api/generate` (`ollama/`) so multi-turn histories and structured JSON tool-calling work reliably without looping.
- **Explicit Context Sizing**: Set `num_ctx` deliberately (e.g., `16384`) to fit multi-agent prompts within available VRAM without silent truncation.
- **Concurrency & Rate-Limit Guardrails**: Use per-agent **Virtual Keys** with Requests-Per-Minute (RPM) and Tokens-Per-Minute (TPM) caps to prevent runaway loops from causing CUDA/RAM OOM or Denial-of-Wallet on cloud tiers.

---

## 6. Context Engineering, Shared Memory & Token Optimization

Treat the LLM context window as **scarce managed RAM**. Shoveling raw conversation histories, entire files, or verbose tool dumps between agents causes **context pollution**, "lost-in-the-middle" degradation, and 10–15× token inflation.

### 6.1 Four Pillars of Context Engineering

1. **Write (External Offloading)**: Agents write large intermediate outputs (search dumps, full file contents, long test logs) to an external workspace file, scratchpad, or state store—passing only **artifact pointers and concise summaries** into prompts (achieving up to 100:1 context compression).
2. **Select (Just-in-Time Retrieval)**: Retrieve only the exact paragraphs, diffs, or requirements needed for the current step.
3. **Compress (Schema-Contracted Handoffs)**: Replace verbose prose handoffs with strict JSON contracts (`.agents/schemas/handoff.schema.json`), cutting inter-agent wrapper tokens by 40–60%.
4. **Isolate (Context Boundaries)**: Run exploratory tasks (deep research, repo-wide searches) inside ephemeral sub-agent windows that return only synthesized conclusions to the lead coordinator.

### 6.2 Three-Tier Shared Memory Architecture

| Memory Tier | Scope & Lifetime | Storage Strategy | Access Pattern |
| :--- | :--- | :--- | :--- |
| **Working Memory** | Current task state, active artifact pointers, scratchpads | In-memory / checkpoint state | Scoped per active workflow run; pruned after step completion |
| **Episodic Memory** | Past executions, error lessons, user preferences | Structured DB / session logs (`.agents/instructions/*-memory.md`) | Distilled summaries queried on demand before planning |
| **Semantic Memory** | Domain specs, ADRs, API contracts, codebase docs | Hybrid search (Vector HNSW + BM25) | Decoupled from chat history; queried just-in-time via RAG |

### 6.3 Anti-Pollution Artifact Exchange Flow

Agents never ingest the full conversation history of other agents. Each role queries only the specific artifacts it needs:

- **Researcher (`A2`)** writes a structured evidence report to the memory store.
- **Analyst (`A5`)** retrieves the evidence report and writes an options/risk matrix.
- **Developer (`A4`)** receives **only** the approved requirements and pertinent architectural findings.
- **Critic (`A6`)** retrieves **only** the code diff and test execution results.
- **Validator (`A7`)** queries the **original user requirements** and **final verification evidence**.

---

## 7. Semi-Autonomous Execution, Policy Engine & OWASP Agentic Security

Security relies on **runtime behavioral governance** aligned with the **OWASP Top 10 for Agentic Applications** (guarding against *ASI01 Goal Hijack*, *ASI02 Tool Misuse*, *ASI03 Identity Abuse*, *ASI05 Unexpected Code Execution*, and *ASI06 Memory Poisoning*).

### 7.1 Runtime Security Lifecycle: `Inspect -> Gate -> Sandbox -> Audit`

1. **Inspect**: A **Policy Engine** (Policy Enforcement Point) intercepts every proposed tool call, inspecting tool identity, arguments, SQL/path scopes, and current risk tier.
2. **Gate**: High-impact actions pause the graph and emit a contextual approval payload (intent, target resource, and exact change diff) to the human reviewer—never vague *"Allow tool X?"* prompts.
3. **Sandbox**: Code execution runs inside ephemeral, non-root sandboxes with deny-by-default network egress, CPU/memory/time caps, and short-lived just-in-time (JIT) credentials.
4. **Audit**: Every policy decision, human approval signature, and tool result is written to an immutable, append-only audit log.

### 7.2 Three-Tier Permission Model

| Tier | Policy | Permitted / Governed Operations |
| :--- | :--- | :--- |
| **Level 1 — Allowed** | **Automatic** | Read authorized documents, summarize content, generate plans, write reports inside the workspace, execute authorized tests |
| **Level 2 — Supervised** | **Human Approval Required** | Install new dependencies, access additional external sources, modify files outside the workspace, send sensitive data to cloud providers |
| **Level 3 — Prohibited** | **Blocked by Default** | Access host credentials (`~/.ssh`, `~/.aws`), run privileged containers or mount `docker.sock`, modify critical system configs, execute unauthorized external deployments |

### 7.3 Approval Gate Flowchart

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

> **Memory Poisoning Guard (`ASI06`)**: Untrusted external content (scraped web pages, external issues, third-party files) must never write directly to persistent Semantic/Episodic memory or alter system prompts without policy validation and sanitization.

---

## 8. Engineering Department Specialization (On-Demand Subgraph)

Rather than collapsing all software engineering into a single `A4 Developer`, **`A3 Engineering Manager`** leads an on-demand **Engineering Department Subgraph** composed of **8 specialized roles** activated selectively per project.

### 8.1 Specialist Roles & Deliverables (A4.1–A4.8)

| ID | Specialist | Core Responsibilities | Primary Deliverable |
| :--- | :--- | :--- | :--- |
| **A4.1** | **Software Architect** | Application architecture, design patterns, modularity, technology selection, technical diagrams | Architecture document & technical specifications |
| **A4.2** | **Backend Developer** | Business logic, REST/GraphQL APIs, authN/authZ, service integrations (Python, JS/TS, Java, etc.) | Tested backend services & API endpoints |
| **A4.3** | **Frontend Developer** | UI interfaces, reusable components, responsive design, API integration (React, Next.js, Web Components) | Tested UI components & client integration |
| **A4.4** | **Database Engineer** | Schema design, PostgreSQL/Redis modeling, SQL optimization, migrations, data integrity | Versioned schemas, migrations & query plans |
| **A4.5** | **DevOps Engineer** | Docker/Compose, CI/CD pipelines, environment automation, observability wiring | Container definitions & pipeline configs |
| **A4.6** | **QA Engineer** | Unit, integration, end-to-end, and regression testing; test coverage verification | Automated test suites & coverage report |
| **A4.7** | **Security Engineer** | Code security review, dependency auditing, auth/permissions, config hardening, threat modeling | Security findings & hardening fixes |
| **A4.8** | **Integration Engineer** | Frontend/backend wiring, service integration, API contract verification, cross-system incompatibility fixes | Verified end-to-end system integration |

### 8.2 Internal Engineering Workflow & Subgraph Integration

```mermaid
flowchart TD
    EM["A3 Engineering Manager"] --> ARCH["A4.1 Software Architect"]
    ARCH --> SPEC["Technical Architecture & Specs"]
    SPEC --> EM
    EM --> PAR["Parallel Implementation (Selective Activation)"]
    PAR --> BE["A4.2 Backend"]
    PAR --> FE["A4.3 Frontend"]
    PAR --> DB["A4.4 Database"]
    PAR --> OPS["A4.5 DevOps"]
    BE --> INT["A4.8 Integration Engineer"]
    FE --> INT
    DB --> INT
    OPS --> INT
    INT --> QA["A4.6 QA Engineer"]
    QA --> PASS{"Tests passed?"}
    PASS -->|"No"| FIX["Return to responsible developer"]
    FIX --> PAR
    PASS -->|"Yes"| SEC["A4.7 Security Engineer"]
    SEC --> REV["Engineering Manager Review"]
    REV --> OUT["Engineering Report"]
```

```mermaid
flowchart TD
    SUP["A0 Chief Supervisor"] --> SUB["Engineering Subgraph"]
    subgraph ENG["Engineering Department (On-Demand)"]
        MGR["A3 Engineering Manager"]
        MGR --> S1["Architect / Backend / Frontend"]
        MGR --> S2["Database / DevOps / Integration"]
        MGR --> S3["QA / Security"]
    end
    SUB --> ENG
    ENG --> REP["Structured Engineering Report"]
    REP --> SUP
```

### 8.3 Selective Activation & Dynamic Sub-Specialties

`A3 Engineering Manager` activates **only the specialists needed** for the task:
- **Small API**: `Architect` + `Backend` + `QA` + `Security`
- **Full Web Application**: Full department (`Architect` -> `Backend`/`Frontend`/`Database`/`DevOps` -> `Integration` -> `QA` -> `Security`)
- **Infrastructure Task**: `Architect` + `DevOps` + `Security`

Each specialist supports **dynamic sub-specialty profiles** loaded on demand (matching `ai-core` composable profiles):
- **Backend**: Python, Node.js, Java
- **Frontend**: React, Angular, Vue, Web Components / Lit
- **Database**: SQL, NoSQL, Data Engineering
- **DevOps**: Docker, Kubernetes, CI/CD
- **QA**: Automation, Performance, Regression
- **Security**: Application Security, Cloud Security
- **Architect**: Software Architecture, Cloud Architecture

### 8.4 Model Profile Assignment & Dual Quality Control

Multiple specialists can share the same underlying local model while using distinct instructions, tools, and permissions:

| Specialist | Recommended Model Profile |
| :--- | :--- |
| **Software Architect** | `reasoning` |
| **Backend Developer** | `coding` |
| **Frontend Developer** | `coding` + general instruction |
| **Database Engineer** | SQL + `reasoning` |
| **DevOps Engineer** | `coding` + technical/infra |
| **QA Engineer** | `reasoning` + `coding` |
| **Security Engineer** | Security analysis (`review`) |
| **Integration Engineer** | `coding` + `reasoning` |

> **Dual Quality Control Rule**: Keep **A4.6 QA Engineer** inside the Engineering Department to drive iterative development testing, while keeping **A7 Validator** completely independent at the top level to verify global project objectives and acceptance evidence objectively.

---

## 9. Observability, Telemetry & Control Center

Observability is built from day one using **OpenTelemetry (OTel) GenAI Semantic Conventions** (`gen_ai.*`), propagating W3C Trace Context headers across async workers, subgraphs, and MCP tool servers so traces remain vendor-neutral (compatible with Langfuse, Jaeger, Tempo, or local structured logs).

### 9.1 Required Telemetry & Control Center Signals

- **Operational State**: Active agents (`Running` / `Waiting` / `Pending`), queued tasks, active projects, and pending human approvals.
- **Hierarchical Execution Traces**: Parent `invoke_agent` spans branching into sub-agent, LLM call, and tool execution spans.
- **Decision & Fault History**: Supervisor routing decisions, task durations, error types (`error.type`), and retry counts.
- **Cost & Token Accounting**: Input/output tokens per model, estimated cloud provider spend, and **Cost per Completed Task** (which exposes multi-agent retry bloat far better than cost per single LLM call):

$$\text{Cost}_{\text{task}} = \sum_{i} \left(\text{Tokens}_{\text{in}, i} \times \text{Price}_{\text{in}, i}\right) + \left(\text{Tokens}_{\text{out}, i} \times \text{Price}_{\text{out}, i}\right)$$

---

## 10. ISO/IEC 25010 Quality Mapping, MVP Criteria & Evolution

### 10.1 ISO/IEC 25010 Compliance Matrix

| ISO/IEC 25010 Characteristic | Covered Attributes | Architectural Implementation |
| :--- | :--- | :--- |
| **Functional Suitability** | Completeness, correctness | 8 core roles + Engineering subgraph + independent `A7 Validator` |
| **Performance Efficiency** | Performance efficiency, resource utilization | Profile-based routing (`lightweight` vs `reasoning`), offloading, schema handoffs |
| **Compatibility** | Compatibility, interoperability | OpenAI-compatible Model Gateway, `.agents/` SSOT, OTel GenAI conventions |
| **Interaction Capability** | Usability | Control API, Control Center status/approval payloads, `ai-core` CLI |
| **Reliability** | Availability, reliability, robustness, recoverability | Durable checkpointing, replay recovery, fallback routing, max-2-cycle bounds |
| **Security** | Security | 3-tier Policy Engine, HITL approval gate, rootless sandbox, `prevent-ai-ip-leak` |
| **Maintainability** | Maintainability, reusability, testability, observability | Decoupled 7-service layout, composable `ai-core` profiles, OTel tracing |
| **Flexibility** | Flexibility, scalability, portability | Hybrid local/container/cloud deployment (`--mode symlink` / `--mode copy`), 5–10 active -> 14+ logical |

### 10.2 Initial MVP Acceptance Criteria

The first production-baseline version is complete when all seven criteria pass:
1. Core agents collaborate end-to-end across a structured workflow.
2. At least two distinct models (e.g., local coding + distinct review model) can be selected by profile.
3. A complete workflow executes from user request to validated delivery.
4. Workflow state and checkpoints survive a backend restart.
5. Level 2 sensitive operations pause cleanly and require human approval.
6. Model or tool errors do not trigger infinite loops.
7. Execution states, artifacts, and **cost per completed task** are queryable via the Control API.

### 10.3 Next Organizational Evolution

Once the Engineering Department pattern is validated, extend the exact same manager + on-demand specialist structure across the remaining three departments:
- **Research Department**: Scientific researchers, technical researchers, documentation specialists, and domain analysts.
- **Engineering Department**: The 8 software engineering specialists (`A4.1`–`A4.8`).
- **Analysis Department**: Business analysts, strategy analysts, data analysts, and risk analysts.
- **Quality Department**: Independent validators, security/compliance auditors, and acceptance reviewers.
