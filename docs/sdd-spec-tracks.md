# SDD spec tracks: SDD lite and OpenSpec

Accepted 2026-12-10 for `design-tokens` and `design-system-web-components` (ADR 0002 in each repository, decision A21 in the tokens register). This guide is the hub reference: which track a change uses, which skills run in each step, and the workflow.

## 1. Choose the track by what the change does

| Track | Use it when | Where the spec lives |
| :--- | :--- | :--- |
| **OpenSpec** | The change alters behaviour or a contract that must stay true: a token that consumers use, the CSS contract, a component API, its states, keyboard or accessibility behaviour, or anything that crosses the two repositories | `openspec/changes/<name>/` while in progress, then `openspec/specs/<capability>/` and `openspec/changes/archive/` |
| **SDD lite** | Everything else: build or tooling work, Figma work, documentation, a one-off fix, an experiment | The Issue with its acceptance criteria, and a short spec in `spec/`. The PR and the CHANGELOG are the record |

Rules for both tracks:

1. **One truth per capability.** If a capability exists in `openspec/specs/`, a lite spec refers to it and does not redefine it.
2. **Promotion.** A lite spec that turns out to describe durable behaviour is rewritten as an OpenSpec change. Both use numbered requirements (`R1`) and acceptance criteria (`AC1`).
3. **Shared gates.** The owner accepts the Issue, a test fails before the change, the verification suite passes, and the pull request links the Issue.
4. **A fix with no behaviour change** (a typo, a build script) needs no spec: Issue and PR.
5. **A lasting reason** is an ADR in `docs/adr/`.
6. A spec is never copied into the other repository. The other repository reads it through its Issue or its published package.

Examples: the fix for `data-mode` on any element changes the CSS contract, so it is OpenSpec. The Figma page specs are lite. A new component is OpenSpec.

## 2. Where things live

| Path | Holds | Versioned |
| :--- | :--- | :--- |
| `openspec/specs/` | Current behaviour, one folder per capability (`<capability>/spec.md`) | Yes |
| `openspec/changes/` | Changes in progress; `archive/` for finished ones | Yes |
| `docs/adr/` | Decisions and their reasons, numbered, never edited afterwards | Yes |
| `spec/` | SDD lite specs and history. Present in every repository | Yes |
| `.agents/` | Skills, context, local overlay | No |

`spec/` and `openspec/` are a rule: they exist at the root of every repository that uses this utility, are versioned, and are never in `.gitignore` or `.git/info/exclude`. Only `.agents/` stays local. None of these ships in the published packages (`files` in `package.json`).

## 3. SDD lite workflow

| # | Step | Output | Skill or tool |
| :--- | :--- | :--- | :--- |
| 1 | Request | Issue with the Atomic level, the reason and acceptance criteria | Issue template |
| 2 | Accept | Label `accepted`, set by the owner only | Owner |
| 3 | Clarify (only if the request is ambiguous or risky) | Scoped, testable criteria | `intent-driven-development` |
| 4 | Spec | Short file: problem, requirements `R1..`, non-goals, design, risk, criteria `AC1..`, plan | `create-specification`, trimmed to these sections |
| 5 | Impact | What breaks if a token or API changes | `change-impact` |
| 6 | Failing tests | One test per criterion, failing for the right reason | `tdd-workflow` |
| 7 | Implement | The smallest change that turns the tests green | The repository's own test commands |
| 8 | Verify | Build, tests, lint and diff review in the three browsers where it applies | `verification-loop` |
| 9 | Close | PR that links the Issue, CHANGELOG entry, spec status set to Done | `session-commit` or `git-commit` |

A lasting reason for a decision goes to `docs/adr/` with `architecture-decision-records`.

## 4. OpenSpec workflow

OpenSpec skills are agent skills. Invocation depends on the tool: `/openspec-propose` in Claude Code, `$openspec-propose` in Codex, `/skill:openspec-propose` in Kimi Code. The router is `/openspec` (`$openspec` in Codex). Skills do not create `openspec/`: the CLI does.

| # | Step | Output | Skill or tool |
| :--- | :--- | :--- | :--- |
| 1 | Request and accept | Issue accepted by the owner | Issue template |
| 2 | Explore (optional) | Thinking only; nothing is written unless asked | `openspec-explore`, or `intent-driven-development` |
| 3 | Propose | `openspec/changes/<name>/` with `proposal.md`, `specs/<capability>/spec.md`, `design.md` only when needed, `tasks.md`. No code | `openspec-propose` |
| 4 | Impact | Filled in the proposal's `Impact` section | `change-impact` |
| 5 | Review | The owner edits the markdown or asks for a revision | `openspec-update-change` |
| 6 | Apply | Tasks done one by one, boxes checked in `tasks.md`; each task starts with the failing test | `openspec-apply-change` with `tdd-workflow` |
| 7 | Verify | Pass/fail report from the suite; an OpenSpec scorecard (completeness, correctness, coherence) on request | `verification-loop`, `openspec-verify-change` (optional, report only) |
| 8 | Sync (optional) | Deltas merged into `openspec/specs/` while the change stays open | `openspec-sync-specs` |
| 9 | Archive | Deltas merged, change moved to `openspec/changes/archive/YYYY-MM-DD-<name>/` | `openspec-archive-change` |
| 10 | Close | PR that links the Issue, CHANGELOG entry | `session-commit` or `git-commit` |

Optional skills (added through profiles): `openspec-new-change`, `openspec-continue-change`, `openspec-ff-change`, `openspec-verify-change`, `openspec-bulk-archive-change`, `openspec-onboard`.

### Artifact formats

- `proposal.md`: `# Proposal`, `## Why`, `## What Changes`, `## Capabilities` (`### New Capabilities`, `### Modified Capabilities`), `## Impact`. A change with no spec-level behaviour sets `skip_specs: true` in its `.openspec.yaml`.
- `specs/<capability>/spec.md`: a delta. Headers `## ADDED Requirements`, `## MODIFIED Requirements` (the full updated block), `## REMOVED Requirements` (with **Reason** and **Migration**), `## RENAMED Requirements` (`FROM:` and `TO:`). A requirement is `### Requirement: <name>` with SHALL or MUST. Each needs at least one `#### Scenario: <name>` (exactly four `#`) with `- **WHEN**` and `- **THEN**`. The first delta of a new capability starts with `## Purpose` (50 characters or more).
- `design.md`: only for a cross-cutting change, a new pattern or dependency, security, performance or migration complexity, or ambiguity. Sections: Context, Goals / Non-Goals, Decisions, Risks / Trade-offs.
- `tasks.md`: `## 1. <group>` headings and `- [ ] 1.1 <task>` lines.
- Capability names are kebab-case. Reuse an existing capability instead of a near-duplicate (`openspec list --specs`). A change folder sits directly under `openspec/changes/`.

### Commands

| Command | Use |
| :--- | :--- |
| `openspec validate --all --strict` | Validate every change and spec; warnings fail. Use it in CI. Exit code 1 on failure |
| `openspec list [--specs]` | List changes or specs |
| `openspec show <name>` | Show one change or spec |
| `openspec status --change <name>` | Show artifact progress |
| `openspec archive <name> -y` | Archive from the terminal |

Configuration is `openspec/config.yaml`: `context` and `rules` per artifact (`proposal`, `specs`, `design`, `tasks`). The rules apply to artifacts and never to verify.

## 5. What is not settled

- **Installing OpenSpec.** It is not installed yet. The `openspec/` folders and `config.yaml` were written by hand from the documentation, so run `openspec validate --all` after installing and fix what it reports.
- **Where its skills come from.** The 13 OpenSpec skills (`openspec`, `openspec-explore`, `openspec-propose`, `openspec-apply-change`, `openspec-archive-change` and the rest) are imported into the hub from `Fission-AI/OpenSpec` (`skills/`, commit 4c2da48) as remote resources and belong to the `sdd` profile. Mount them with `ai-core attach --profile sdd`. Do not run `openspec init` for skills, and do not run `openspec update`: it would write its own copies. The OpenSpec repository has no agents or hooks to import; its `scripts/` and `.agents/skills/` are maintainer tooling. Refresh with `agents-manager.py update`.
- **The CLI is still needed.** The skills call the `openspec` command (`allowed-tools: Bash(openspec:*)`), so install it per developer machine with a pinned version.
- **Pin the version.** OpenSpec releases about weekly and had breaking changes in 1.16, 2.0 and 2.1. Pin an exact version and disable telemetry with `OPENSPEC_TELEMETRY=0`.
- **Whether `openspec-verify-change` blocks archive** is not stated in the documentation. Treat the CI as the gate.
- **Stores** (a shared specs repository) are beta. They are not used.

## 6. Sources

- OpenSpec documentation: https://openspec.dev/docs (Quickstart, Skills, Spec-driven schema, CLI, Project config, Supported tools, Upgrade to 2.0), read 2026-12-10.
- Hub skills: `intent-driven-development`, `create-specification`, `change-impact`, `tdd-workflow`, `verification-loop`, `architecture-decision-records`, `session-commit`, `git-commit`.
