---
title: Implementation plan - shared rules
status: Draft
date_created: 2026-12-14
spec: spec/shared-rules/spec.md
---

# Implementation plan

One Issue and one pull request per task, in order.

| Task | Content | Covers | Depends on |
|---|---|---|---|
| T1 | Split the hub `AGENTS.md` into shared rules and hub `PROJECT.md`; move the document locations and spec tracks to `.agents/instructions/`; generate the hub file and check it in CI | R1, R2, R4, AC3 | none |
| T2 | `attach` and `sync` generate the child file; mount the shared files in every profile; path and size tests; `doctor` warning | R3, R5, R6, R7, AC1, AC2, AC4, AC5 | T1 |
| T3 | Migrate `design-tokens`, then `design-system-web-components`, with the owner | R8, AC6 | T2 |
| T4 | Check each available tool and record the result | R9, AC7 | T3 |
