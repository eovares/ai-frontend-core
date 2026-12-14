# How to use OpenSpec

Practical guide for any repository that uses this utility, including a tokens repository and a components repository that consume each other. It covers setup, the daily loop, a worked example and the options for how much process to apply. For which changes go through OpenSpec and which use SDD lite, see [sdd-spec-tracks.md](../../.agents/instructions/sdd-spec-tracks.md).

Facts about OpenSpec come from its documentation (https://openspec.dev/docs) and the CLI at version 2.3.0. Anything not confirmed is marked **unverified**.

## 1. What OpenSpec gives you

- `openspec/specs/<capability>/spec.md`: what is true today, one folder per capability.
- `openspec/changes/<name>/`: a change in progress, with `proposal.md`, delta specs, optional `design.md` and `tasks.md`.
- `openspec/changes/archive/YYYY-MM-DD-<name>/`: finished changes.
- A CLI (`openspec`) that validates and archives, and agent skills that draft and implement.

Specs describe **deltas** (ADDED, MODIFIED, REMOVED), so it suits an existing codebase: you never write the whole system, only what changes.

## 2. Setup (once)

1. **Install the CLI** with a pinned version and no telemetry. Node 22.20 or later:

   ```bash
   npm install -g @fission-ai/openspec@2.3.0
   ```

   Add `export OPENSPEC_TELEMETRY=0` to your shell profile.

2. **Mount the skills** from the hub. They are already imported, so attach the `sdd` profile to each repository:

   ```bash
   ai-core attach <repo-path> --profile sdd --add-profile <domain-profile>
   ```

   `<domain-profile>` is the repository's domain, for example `design-tokens` or `web-components` (`ai-core profiles` lists them). Do not run `openspec update`: it replaces skill folders with its own copies.

3. **Initialise without tool folders.** If `openspec/` does not exist yet, run:

   ```bash
   openspec init --tools none
   ```

   `--tools none` writes no `.claude/` or other vendor folders, which the hub forbids. `--scope project` writes skills to `.agents/skills/`. Whether `init` overwrites an existing `config.yaml` is **unverified**: commit first, then run it and read the diff.

4. **Validate what exists**:

   ```bash
   openspec validate --all --strict
   ```

   If `config.yaml` was written by hand, fix whatever it reports.

5. **Add it to CI** as a job that runs the same command. A non-zero exit blocks the pull request.

## 3. The daily loop

Command form depends on the tool: `/openspec-propose` in Claude Code, `$openspec-propose` in Codex, `/skill:openspec-propose` in Kimi Code. The router `/openspec` answers any question and hands off.

```
/openspec-explore         map the problem and understand the codebase
/openspec-propose         draft proposal.md, specs/, design.md, tasks.md
/openspec-apply-change    implement tasks from the specification
/openspec-verify-change   check the implementation matches the spec
/openspec-archive-change  archive completed changes
```

| Step | What happens | You do |
| :--- | :--- | :--- |
| Explore | The agent reads code and thinks. Nothing is written unless you ask | Answer its questions |
| Propose | Creates `openspec/changes/<name>/` with all artifacts. No code | Read and edit the markdown. Use `/openspec-update-change` to revise |
| Apply | Works through `tasks.md`, ticking boxes. Resumes at the first open box | Start it in a fresh session. Ask for the failing test first |
| Verify | Report only: completeness, correctness, coherence, with CRITICAL, WARNING and SUGGESTION items | Fix CRITICAL items, then run CI |
| Archive | Merges deltas into `openspec/specs/` and moves the change to `archive/` | Review the diff of `openspec/specs/` before merging the PR |

Other skills: `/openspec-new-change` (empty scaffold), `/openspec-continue-change` (next artifact only), `/openspec-ff-change` (all artifacts in one pass), `/openspec-sync-specs` (merge deltas without archiving), `/openspec-bulk-archive-change`, `/openspec-onboard` (guided tutorial).

## 4. Writing the artifacts

- **Name** the change in kebab-case after the outcome: `button-pressed-state`.
- **proposal.md**: Why, What Changes, Capabilities (new and modified), Impact. Name the Atomic level and the consumers affected, as `config.yaml` asks.
- **Delta spec** `specs/<capability>/spec.md`:

  ```markdown
  ## ADDED Requirements

  ### Requirement: Button pressed state
  The button SHALL render a distinct pressed state from design tokens.

  #### Scenario: Pressed while the pointer is down
  - **WHEN** the user presses the button
  - **THEN** its container uses the pressed container token
  ```

  Scenarios use exactly four `#`. Every requirement needs a scenario. `MODIFIED` repeats the whole requirement block. `REMOVED` needs **Reason** and **Migration**. A new capability starts with `## Purpose` of 50 characters or more.
- **design.md** only for cross-cutting changes, new patterns or dependencies, security, performance or migration risk, or real ambiguity.
- **tasks.md**: `## 1. Group` and `- [ ] 1.1 Task`. Put the failing test as the first task of each group.
- **No spec-level change** (pure refactor, tooling, docs): set `skip_specs: true` in the change's `.openspec.yaml`, or use SDD lite. Never invent a requirement to satisfy validation.

## 5. Worked example: a missing pressed state

A component variant has no pressed-state token, while the other variants do.

1. Issue `token-request` in `<tokens-repo>`: Atomic level ion (state), acceptance criteria, consumers. The owner adds `accepted`.
2. `/openspec-explore`: the agent confirms the other variants have a pressed token and this one has none.
3. `/openspec-propose button-pressed-state`: proposal, one MODIFIED delta on the existing button tokens capability, no `design.md`, three tasks.
4. You edit the delta and approve.
5. `/openspec-apply-change`: task 1.1 adds a failing token test, 1.2 adds the token, 1.3 runs the build and token tests.
6. `/openspec-verify-change`, then CI runs `openspec validate --all --strict` and the repository tests.
7. `/openspec-archive-change`, then commit and open a PR that links the Issue. Publish a version so `<components-repo>` can bump its dependency.

## 6. Options for how much process to use

Research (Thoughtworks Radar, Martin Fowler's analysis of SDD tools, OpenSpec documentation) agrees on three points: delta-based, lightweight specs suit existing code; heavier orchestration such as Spec Kit's constitution fits new projects better; and the tools that save effort give small fixes a path without a spec. No source gives a rule for when to skip a spec, so the rule here is ours.

| Option | What it is | Gain | Cost |
| :--- | :--- | :--- | :--- |
| **A. Full loop for every OpenSpec change** | explore, propose, review, apply, verify, archive, always | Uniform and easy to audit | Slow for a small token change; invites ceremony |
| **B. Core loop plus fast path (recommended)** | The five commands for new capabilities and breaking changes. `/openspec-ff-change` with no `design.md` for small deltas. SDD lite or Issue and PR for the rest | Process matches risk; matches the bug-fix and quick paths of Kiro, Spec Kit and BMAD | You must judge which path applies |
| **C. Step-by-step artifacts** | `/openspec-new-change` then `/openspec-continue-change` one artifact at a time | Most control for ambiguous work | Many round trips |

### Recommendation

Use **option B**:

1. Run the five-command loop for a new component, a new token family, a change to the CSS contract, states, keyboard or accessibility behaviour, and anything that crosses the two repositories.
2. For a small delta on an existing capability, use `/openspec-ff-change`, skip `design.md`, and keep `tasks.md` to three to six boxes.
3. Always write the failing test first, as the first task.
4. Treat `/openspec-verify-change` as a review aid. The documentation does not say that it blocks archiving, so the CI job is the gate.
5. Archive in the same pull request as the code, so `openspec/specs/` always matches the code on `main`.
6. Run `/openspec-explore` only when the request is vague. Skip it for a clear Issue.
7. Review `openspec/specs/` in every pull request. Thoughtworks warns that keeping persistent specs current takes discipline, and that review is where it happens.

## 7. Pitfalls

- A change folder must sit directly under `openspec/changes/`. Nested folders are refused.
- A delta file must be `specs/<capability>/spec.md`. Files elsewhere are never merged.
- Three `#` in a scenario fails silently. Use four.
- Reuse an existing capability (`openspec list --specs`) instead of creating a near-duplicate.
- `openspec update` replaces built-in skill folders and loses local edits. Edit hub skills through the hub instead.
- `config.yaml` rules apply to artifacts and never to verify.
- OpenSpec releases often and has had breaking changes. Pin the version and read the release notes before bumping it.
- Stores (a shared specs repository) are beta and are not used here.

## 8. Sources

- OpenSpec documentation and repository: https://openspec.dev/docs, https://github.com/Fission-AI/OpenSpec
- Thoughtworks Radar on OpenSpec and on spec-driven development: https://www.thoughtworks.com/radar/tools/openspec, https://www.thoughtworks.com/radar/techniques/spec-driven-development
- Martin Fowler, "Understanding Spec-Driven-Development: Kiro, spec-kit, and Tessl": https://www.martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html
- Augment Code, spec-driven development for brownfield codebases: https://www.augmentcode.com/guides/spec-driven-development-brownfield-codebases
