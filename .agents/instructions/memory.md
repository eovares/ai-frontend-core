## SDD Artifact Locations & Git Exclusion Rules
- **Canonical SDD paths**: Specifications in `spec/spec-<purpose>-<name>.md` (e.g. `spec/spec-architecture-multi-model-sandbox-orchestration.md`), ADRs in `docs/adr/`, and implementation plans in `plan/`.
- **In `ai-frontend-core` (private hub)**: Version `spec/`, `docs/adr/`, and `plan/` in Git as official hub documentation.
- **In attached target repositories**: Always version `docs/adr/` in the target repo's Git; keep `.agents/` (including `.agents/context/` and `*-memory.md`) excluded via `.git/info/exclude` and `prevent-ai-ip-leak`; exclude `spec/` and `plan/` via `.git/info/exclude` only if they contain private AI plans rather than team-facing specs.
