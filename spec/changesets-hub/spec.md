---
title: Changesets and versioned releases for the hub
status: In progress
date_created: 2026-12-13
plan: spec/changesets-hub/plan.md
---

# Specification

## Problem

The hub has no tags and no release step. Everything since 1.0.0 is under `Unreleased`, and it works differently from the repositories that use it.

## Requirements

- **R1** A private `package.json`, used only for versioning, is the single source of the version. Versioning copies it into `.agents/core.json`.
- **R2** `.changeset/config.json` sets `changelog: false` and states `privatePackages` explicitly (version and tag). Nothing is published. No prerelease mode.
- **R3** `CHANGELOG.md` stays hand-written in Keep a Changelog format.
- **R4** A workflow opens a version pull request. The same step runs `sync-version.py`, which calls `ai_core.changelog.release_changelog` directly so `Unreleased` moves under the new version and date.
- **R5** A pull request check warns when a changeset is missing. It does not block at first.
- **R6** The hub stops using `ai-core changelog sync`, which builds entries from commit messages. The command stays for other repositories.
- **R7** `.changeset/*.md` is allowed by the document naming rule and the location check.

## Non-goals

Publishing a package, release-please, and changing how other repositories release.

## Risks

- The version pull request is opened with `GITHUB_TOKEN`, so its checks wait for a manual "Approve workflows to run". The `main` ruleset requires them.
- The repository setting that lets Actions create pull requests may be off.
- The hub is Python: this adds Node for versioning only.

## Acceptance criteria

- **AC1** With a pending changeset on `main`, a version pull request appears that bumps `package.json` and `.agents/core.json` to the same version and dates the changelog.
- **AC2** Merging it creates the matching tag and publishes nothing.
- **AC3** A pull request without a changeset gets a warning and can still merge.
- **AC4** `verify --run-core-hooks` and the location check pass with changeset files present.
