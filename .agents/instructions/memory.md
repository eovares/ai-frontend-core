## SDD Artifact Locations & Git Exclusion Rules
- **Canonical SDD paths**: Specifications and their plans in `spec/<feature>/spec.md` and `spec/<feature>/plan.md` (e.g. `spec/architecture-multi-model-sandbox-orchestration/spec.md`), ADRs in `docs/adr/`, and implementation plans in `plan/`.
- **In `ai-frontend-core` (private hub)**: Version `spec/`, `docs/adr/`, and `plan/` in Git as official hub documentation.
- **In attached target repositories**: Always version `docs/adr/` in the target repo's Git; keep `.agents/` (including `.agents/context/` and `*-memory.md`) excluded via `.git/info/exclude` and `prevent-ai-ip-leak`; exclude `spec/` and `plan/` via `.git/info/exclude` only if they contain private AI plans rather than team-facing specs.
