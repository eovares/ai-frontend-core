---
title: Implementation plan - AI governance
status: In progress
date_created: 2026-12-13
spec: spec/agents-governance/spec.md
---

# Implementation plan

One Issue and one pull request per task, in order. A task starts when the previous one is merged, unless marked as parallel. Each pull request records a short retrospective and updates the spec if the scope changed.

| Task | Content | Covers | Depends on |
|---|---|---|---|
| T0 | Snapshots of `attach` and `sync` output per profile and a repeatability test. First end-to-end run of the Orca flow | R20, AC3 | none |
| T1 | Governance section, rule numbering, list file with schema, `PROJECT.md` rule and allowed root file, adapter template, blocking location check | R1, R5, R6, R8-R13, R15, R16, R19, AC5, AC6 | T0, `spec/changesets-hub/` |
| T2 | Closed list of `.agents/` folders checked in CI | R7, AC4 | T1 |
| T3 | `attach` and `sync` generate `AGENTS.md`, with fingerprint and hook | R2, R3, AC1, AC2, AC7 | T1 (may run in parallel with T2) |
| T4 | Migration of existing `AGENTS.md` to `PROJECT.md` | R4 | T3 |
| T5 | `context-manage` skill, `doctor` checks, indexes | R14 | T4 |
| T6 | Pull request template with "Track" and CI warning | R17, R18 | T1 (may run in parallel) |

## Notes

- A scheduled one-shot job (18 December 2026, id `0577f5b4`) would open a pull request that makes the location check blocking. It lives only in the session that created it; cancel it when T1 starts.
- Create the `accepted` label in this repository before the first Issue. Label only the tasks of the current wave.
- Verification for every task: `python3 .agents/scripts/agents-manager.py verify --run-core-hooks`, the skills audit, the unit tests and `check-document-locations.py`.
- Order across specs: T0, changesets, T1, T2 and T3, T4 and T5, `docs-by-type`, `repo-conform`.
