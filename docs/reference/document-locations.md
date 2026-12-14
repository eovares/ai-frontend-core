# Document locations

Where documents, specs, plans and AI context files belong in this repository. Agents and skills must write to these paths and nowhere else.

## Where each kind of document goes

| Kind | Path | Versioned | Created by |
| :--- | :--- | :-------- | :--------- |
| Guides | `docs/guides/<name>.md` | Yes | `documentation-writer`, `create-readme` |
| Reference | `docs/reference/<name>.md` | Yes | `documentation-writer`, `create-readme` |
| Architecture | `docs/architecture/<name>.md` | Yes | `architecture-blueprint-generator` |
| Decisions (ADR) | `docs/adr/NNNN-<title>.md` | Yes, never edited afterwards | `architecture-decision-records` |
| Product notes | `docs/product/<name>.md` | Yes | `product-capability` |
| Archived docs | `docs/archive/<name>.md` | Yes | Maintainers |
| SDD lite specs | `spec/<feature>/spec.md` | Yes | `create-specification` |
| OpenSpec capabilities | `openspec/specs/<capability>/spec.md` | Yes | OpenSpec skills |
| OpenSpec changes | `openspec/changes/<change>/` (archive in `openspec/changes/archive/`) | Yes | OpenSpec skills |
| Implementation plans | `spec/<feature>/plan.md`, next to its `spec.md` | Yes | `create-implementation-plan`, `update-implementation-plan`, `breakdown-plan` |
| Codebase maps and AI context | `.agents/context/<topic>.md` | No (local, excluded from Git) | `acquire-codebase-knowledge` |

> **Note:** the planning and codebase skills (`create-implementation-plan`, `update-implementation-plan`, `breakdown-plan`, `acquire-codebase-knowledge`) are remote-origin and still write to their upstream paths. Their files are not edited here because `ai-core pull` would overwrite them. Until the upstream changes, the paths above apply to new documents written by hand or by user-origin skills.

## Rules

1. **Only these top-level folders may hold project documents:** `docs/`, `spec/`, `openspec/`, `.agents/`, plus the source folders of the project itself. Any other new top-level folder needs a reason recorded in an ADR.
2. **Every document under `docs/` lives in a type folder** (`guides/`, `reference/`, `architecture/`, `adr/`, `product/`, `archive/`, or `tutorials/` if needed) and is listed in its folder's `README.md` index. Do not create `docs/codebase/`, `docs/ways-of-work/` or `plan/` at the root.
3. **One folder per feature in `spec/`.** A feature's `spec.md` (what must hold) and `plan.md` (how and in what order) live together in `spec/<feature>/`. When the feature is done, move the whole folder to `spec/archive/`.
4. **Local AI context stays local.** Codebase maps and operational notes go to `.agents/context/`, which is excluded from Git. Anything the team must read goes to `docs/`.
5. **Names are lowercase kebab-case.** `name-for-document.md`, with the fixed names from `AGENTS.md` rule 12 (`README.md`, `PROJECT.md`, `CHANGELOG.md`, `SKILL.md`, and so on).
6. **Do not create output folders for temporary work.** Use the scratchpad or `.agents/context/`.

The check `python3 .agents/scripts/check-document-locations.py` lists top-level folders and Markdown files outside these rules. CI runs it on every push and pull request as a blocking check.

See also [SDD spec tracks](./sdd-spec-tracks.md) for when to use `spec/` or `openspec/`.
