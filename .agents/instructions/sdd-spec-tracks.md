# SDD spec tracks: SDD lite and OpenSpec

Hub reference for any repository that uses this utility, and for pairs such as a tokens repository and a components repository. It says which track a change uses, which skills run in each step, and the workflow. Each repository adopts it with its own ADR.

## 1. Choose the track by what the change does

| Track | Use it when | Where the spec lives |
| :--- | :--- | :--- |
| **OpenSpec** | The change alters behaviour or a contract that must stay true: a token that consumers use, the CSS contract, a component API, its states, keyboard or accessibility behaviour, or anything that crosses the two repositories | `openspec/changes/<name>/` while in progress, then `openspec/specs/<capability>/` and `openspec/changes/archive/` |
| **SDD lite** | Everything else: build or tooling work, Figma work, documentation, a one-off fix, an experiment | The Issue with its acceptance criteria, and a short spec in `spec/<feature>/spec.md`. The PR and the CHANGELOG are the record |

Rules for both tracks:

1. **One truth per capability.** If a capability exists in `openspec/specs/`, a lite spec refers to it and does not redefine it.
2. **Promotion.** A lite spec that turns out to describe durable behaviour is rewritten as an OpenSpec change. Both use numbered requirements (`R1`) and acceptance criteria (`AC1`).
3. **Shared gates.** The owner accepts the Issue, a test fails before the change, the verification suite passes, and the change reaches `main` through one pull request per repository and per stage (the spec, then the implementation) that links the Issue (no direct push; see `AGENTS.md`, rule 11).
4. **A fix with no behaviour change** (a typo, a build script) needs no spec: Issue and PR.
5. **A lasting reason** is an ADR in `docs/adr/`.
6. A spec is never copied into the other repository. The other repository reads it through its Issue or its published package.

Examples: a change to how a theme or mode attribute applies changes the CSS contract, so it is OpenSpec. A spec for Figma page layout is lite. A new component is OpenSpec.

## 2. Where things live

| Path | Holds | Versioned |
| :--- | :--- | :--- |
| `openspec/specs/` | Current behaviour, one folder per capability (`<capability>/spec.md`) | Yes |
| `openspec/changes/` | Changes in progress; `archive/` for finished ones | Yes |
| `docs/adr/` | Decisions and their reasons, numbered, never edited afterwards | Yes |
| `spec/` | SDD lite specs and history. Present in every repository | Yes |
| `.agents/` | Skills, context, local overlay | No |

`spec/` and `openspec/` are a rule: they exist at the root of every repository that uses this utility, are versioned, and are never in `.gitignore` or `.git/info/exclude`. Only `.agents/` stays local. None of these ships in the published packages (`files` in `package.json`).

## 3. Decision flow

```mermaid
flowchart TD
    A([Issue accepted by the owner]) --> B{Does it change behaviour or a contract<br/>that must stay true?}
    B -- "Yes: token, CSS contract, component API,<br/>states, keyboard, a11y, cross-repo" --> O[OpenSpec track]
    B -- "No: tooling, Figma, docs, fix, experiment" --> C{Does it need a spec at all?}
    C -- "No: typo, build script" --> P[Issue + PR only]
    C -- Yes --> L[SDD lite track]
    L -. "turns out to be durable" .-> O
    O --> V
    L --> V
    P --> V
    V[[Shared gates: failing test first, verification, PR links the Issue]]
```

## 4. OpenSpec workflow

OpenSpec skills are agent skills. Invocation depends on the tool: `/openspec-propose` in Claude Code, `$openspec-propose` in Codex, `/skill:openspec-propose` in Kimi Code. The router is `/openspec`. The skills do not create `openspec/`; the CLI does (`openspec init`, already done by hand in both repositories).

```
/openspec-explore         map the problem and understand the codebase
/openspec-propose         draft proposal.md, specs/, design.md, tasks.md
/openspec-apply-change    implement tasks from the specification
/openspec-verify-change   check the implementation matches the spec
/openspec-archive-change  archive completed changes
```

```mermaid
flowchart LR
    I([Issue accepted]) --> E["/openspec-explore<br/>think, no files"]
    E --> P["/openspec-propose<br/>proposal, specs, design?, tasks"]
    P --> R{Owner review}
    R -- revise --> U["/openspec-update-change"]
    U --> R
    R -- approve --> AP["/openspec-apply-change<br/>red test, code, green, tick box"]
    AP --> VF["/openspec-verify-change<br/>scorecard, report only"]
    VF -- gaps --> AP
    VF --> CI[["CI gate: tests, a11y, lint,<br/>openspec validate --strict"]]
    CI --> S["/openspec-sync-specs<br/>optional"]
    S --> AR["/openspec-archive-change<br/>to openspec/changes/archive/"]
    CI --> AR
    AR --> PR([PR links the Issue + CHANGELOG])
```

| # | Step | Command or skill | Output | Hub skills that help |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Request and accept | Issue template, owner label `accepted` | Accepted Issue | none |
| 2 | Explore (optional) | `/openspec-explore` | Understanding; writes nothing unless asked | `intent-driven-development`, `build-evidence-map`, `spec-miner` agent |
| 3 | Propose | `/openspec-propose` (or `/openspec-new-change` then `/openspec-continue-change`, or `/openspec-ff-change`) | `openspec/changes/<name>/` with `proposal.md`, `specs/<capability>/spec.md`, `design.md` only when needed, `tasks.md` | `change-impact` (fills `Impact`), `contract-first`, `architecture-decision-records` for a lasting reason |
| 4 | Review | Owner edits; `/openspec-update-change` revises | Approved artifacts | none |
| 5 | Apply | `/openspec-apply-change` | Code, tests, ticked boxes in `tasks.md` | `tdd-workflow` (red test first), `lit-web-components`, `web-component-specialist`, `design-tokens` |
| 6 | Verify | `/openspec-verify-change` (report only), then CI | Completeness, correctness, coherence report | `verification-loop`, `ci-accessibility`, `test-gap-audit`, `security-review`, `verify-token-sync`, `accessibility-runtime-tester` agent |
| 7 | Sync (optional) | `/openspec-sync-specs` | Deltas merged into `openspec/specs/`, change stays open | none |
| 8 | Archive | `/openspec-archive-change` (`/openspec-bulk-archive-change` for several) | Change moved to `archive/YYYY-MM-DD-<name>/` | none |
| 9 | Close | Commit and PR | PR links the Issue, CHANGELOG entry | `git-commit`, `session-commit` |

Use `design.md` only for a cross-cutting change, a new pattern or dependency, security, performance or migration complexity, or ambiguity. A change with no spec-level behaviour sets `skip_specs: true` in its `.openspec.yaml`. `/openspec-onboard` is a guided tutorial for a new developer.

### Artifact formats

- `proposal.md`: `# Proposal`, `## Why`, `## What Changes`, `## Capabilities` (`### New Capabilities`, `### Modified Capabilities`), `## Impact`.
- `specs/<capability>/spec.md`: a delta. Headers `## ADDED Requirements`, `## MODIFIED Requirements` (the full updated block), `## REMOVED Requirements` (with **Reason** and **Migration**), `## RENAMED Requirements` (`FROM:` and `TO:`). A requirement is `### Requirement: <name>` with SHALL or MUST. Each needs at least one `#### Scenario: <name>` (exactly four `#`) with `- **WHEN**` and `- **THEN**`. The first delta of a new capability starts with `## Purpose` (50 characters or more).
- `design.md`: Context, Goals / Non-Goals, Decisions, Risks / Trade-offs.
- `tasks.md`: `## 1. <group>` headings and `- [ ] 1.1 <task>` lines.
- Capability names are kebab-case; reuse an existing capability (`openspec list --specs`). A change folder sits directly under `openspec/changes/`.

### Commands

| Command | Use |
| :--- | :--- |
| `openspec validate --all --strict` | Validate every change and spec; warnings fail. Use it in CI |
| `openspec list [--specs]` | List changes or specs |
| `openspec show <name>` | Show one change or spec |
| `openspec status --change <name>` | Show artifact progress |
| `openspec archive <name> -y` | Archive from the terminal |

Configuration is `openspec/config.yaml`: `context` and `rules` per artifact. The rules apply to artifacts and never to verify.

## 4b. SDD lite workflow

SDD lite has no commands of its own. It is the same loop with plain files and the hub skills.

New specs go in `spec/<feature>/spec.md`, with `plan.md` next to it. This path overrides the `spec-<name>.md` naming that the `create-specification` and `update-specification` skills suggest. Existing `spec/spec-*.md` files stay where they are until they are migrated.

```mermaid
flowchart LR
    I([Issue accepted]) --> CL["intent-driven-development<br/>only if ambiguous"]
    CL --> SP["create-specification<br/>spec/feature/spec.md, status In progress"]
    SP --> IM["change-impact"]
    IM --> RV{Owner review}
    RV -- approve --> RD["tdd-workflow<br/>one failing test per AC"]
    RD --> IP["Implement the smallest change"]
    IP --> VL["verification-loop<br/>+ repo test commands"]
    VL -- fail --> IP
    VL --> DN["Spec status Done"]
    DN --> CM["git-commit / session-commit<br/>PR links the Issue + CHANGELOG"]
```

| # | Step | Output | Hub skills |
| :--- | :--- | :--- | :--- |
| 1 | Request and accept | Accepted Issue with the Atomic level, reason and criteria | none |
| 2 | Clarify (only if ambiguous or risky) | Scoped, testable criteria | `intent-driven-development`, `product-capability` |
| 3 | Spec | `spec/<feature>/spec.md`: Problem, `R1..`, Non-goals, Design, Risk, `AC1..`; the plan goes in `plan.md` next to it; status `In progress` | `create-specification` (trimmed to these sections), `update-specification` |
| 4 | Impact | What breaks if a token or API changes | `change-impact` |
| 5 | Plan (large work only) | Steps and dependencies | `create-implementation-plan`, `breakdown-plan`, `story-lifecycle` |
| 6 | Failing tests | One test per `AC`, failing for the right reason | `tdd-workflow`, `playwright-generate-test` |
| 7 | Implement | The smallest change that turns tests green | `lit-web-components`, `design-tokens`, `create-token-foundations`, `create-token-semantics`, `create-token-themes` |
| 8 | Verify | Build, tests, lint, diff review, three browsers where it applies | `verification-loop`, `ci-accessibility`, `test-gap-audit`, `verify-token-sync` |
| 9 | Close | Spec status `Done` (or `Replaced`); PR links the Issue; CHANGELOG | `git-commit`, `session-commit`, `living-docs-governance` |

A lasting reason for a decision goes to `docs/adr/` with `architecture-decision-records`.

## 4c. Between the two repositories

```mermaid
sequenceDiagram
    participant W as components repo
    participant GH as GitHub Issues
    participant O as Owner
    participant T as tokens repo
    W->>GH: Issue in tokens: token missing (level, reason, criteria)
    O->>GH: label accepted
    GH->>T: agent picks it up
    T->>T: OpenSpec or SDD lite track
    T->>T: tests, build, changeset, publish version
    T->>GH: PR closes the Issue
    W->>W: bump the tokens package, run tests
    W->>GH: close the Issue with the version
```

A spec is never copied across. The other repository reads the Issue and the published package.

## 4d. Skills involved

| Area | Skills and agents (all in the hub) |
| :--- | :--- |
| OpenSpec | `openspec` (router), `openspec-explore`, `openspec-propose`, `openspec-new-change`, `openspec-continue-change`, `openspec-ff-change`, `openspec-apply-change`, `openspec-update-change`, `openspec-sync-specs`, `openspec-verify-change`, `openspec-archive-change`, `openspec-bulk-archive-change`, `openspec-onboard` |
| Specs and planning | `intent-driven-development`, `product-capability`, `create-specification`, `update-specification`, `create-implementation-plan`, `update-implementation-plan`, `breakdown-plan`, `story-lifecycle`, `contract-first`, `build-evidence-map`; agents `spec-miner`, `prd`, `task-researcher` |
| Decisions and impact | `architecture-decision-records`, `change-impact`, `living-docs-governance`; agents `repo-architect`, `se-system-architecture-reviewer` |
| Tests and verification | `tdd-workflow`, `verification-loop`, `test-gap-audit`, `ci-accessibility`, `playwright-generate-test`, `security-review`; agents `playwright-tester`, `accessibility-runtime-tester`, `se-security-reviewer` |
| Components (Lit example) | `lit-web-components`, `web-component-specialist`; use the equivalent skills for another framework |
| Tokens and Figma | `design-tokens`, `design-tokens-workflow`, `create-token-foundations`, `create-token-semantics`, `create-token-themes`, `verify-token-sync`, `generate-design-token-docs`, `sync-figma-token` (user-invoked only) |
| Closing | `git-commit`, `session-commit` |

## 5. What is not settled

- **Installing OpenSpec.** The CLI is installed per developer machine; see [the usage guide](../../docs/guides/openspec-usage-guide.md). The `openspec/` folders and `config.yaml` were written by hand from the documentation, so run `openspec validate --all` and fix what it reports.
- **Where its skills come from.** The 13 OpenSpec skills (`openspec`, `openspec-explore`, `openspec-propose`, `openspec-apply-change`, `openspec-archive-change` and the rest) are imported into the hub from `Fission-AI/OpenSpec` (`skills/`, commit 4c2da48) as remote resources and belong to the `sdd` profile. Mount them with `ai-core attach --profile sdd`. Do not run `openspec init` for skills, and do not run `openspec update`: it would write its own copies. The OpenSpec repository has no agents or hooks to import; its `scripts/` and `.agents/skills/` are maintainer tooling. Refresh with `agents-manager.py update`.
- **The CLI is still needed.** The skills call the `openspec` command (`allowed-tools: Bash(openspec:*)`), so install it per developer machine with a pinned version.
- **Pin the version.** OpenSpec releases about weekly and had breaking changes in 1.16, 2.0 and 2.1. Pin an exact version and disable telemetry with `OPENSPEC_TELEMETRY=0`.
- **Whether `openspec-verify-change` blocks archive** is not stated in the documentation. Treat the CI as the gate.
- **Stores** (a shared specs repository) are beta. They are not used.

## 6. Sources

- OpenSpec documentation: https://openspec.dev/docs (Quickstart, Skills, Spec-driven schema, CLI, Project config, Supported tools, Upgrade to 2.0), read 2026-12-10.
- Hub skills: `intent-driven-development`, `create-specification`, `change-impact`, `tdd-workflow`, `verification-loop`, `architecture-decision-records`, `session-commit`, `git-commit`.
