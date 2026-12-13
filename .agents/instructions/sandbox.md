---
description: 'Containment rules for running AI agents and model-generated code: threat model, isolation tiers, filesystem, egress, secrets, third-party skills and MCP servers, and verification.'
applyTo: '**'
---

# AI Sandbox & Hybrid Execution Rules

These rules govern how AI agents and model-generated code execute across local workstations, Docker/Devcontainers, and remote runners in `ai-frontend-core` and attached target repositories.

## 1. Threat Model

Assume prompt injection succeeds. A hijacked agent must still be unable to read host secrets or reach arbitrary hosts. Permission prompts and instructions (including this file) are advisory; only the OS, hypervisor, or network enforces containment.

Untrusted by default: model output, web and file content, imported skills and their scripts, MCP servers, and dependency install hooks.

## 2. Isolation Tiers

| Tier | Mechanism | Does not stop | Use for |
| :-- | :-- | :-- | :-- |
| 0 | Permission prompts and allowlists | Approved injections, child processes | Baseline only |
| 1 | OS sandbox (macOS Seatbelt, Linux bubblewrap) with egress proxy | Kernel exploits, damage inside the project | Daily local work |
| 2 | Rootless container, no `--privileged` | Shared-kernel escapes, mounted secrets | CI and remote runners |
| 3 | microVM or gVisor | Anything mounted or forwarded in | Unreviewed code, unattended agents |
| 4 | Remote disposable sandbox service | Exposure of uploaded data | Hostile code only |

- Go up one tier when the agent runs unattended, processes untrusted input, or holds real credentials.
- Fail closed: if the sandbox cannot start, do not run the command unsandboxed. Enable the tool's strict option where one exists.

## 3. Containment Hard Rules
1. **Filesystem**: Mount only the target project directory read-write. Never mount `~`, `~/.ssh`, `~/.aws`, `~/.config`, or `/var/run/docker.sock`.
2. **Network Egress**: Deny outbound traffic by default; allowlist only the Model Gateway (`localhost:4000` or configured proxy), package registries, and git hosts. Block link-local/metadata IPs (`169.254.169.254`).
3. **Secrets**: Never store real API keys in `.agents/mcp.json`, `Dockerfile`, or `litellm` configs. Use `.agents/mcp.local.json` or host-injected environment variables.
4. **Concurrency & Capacity**: Target **5–10 active agents** per project (5 core roles + up to 5 specialists) with bounded iteration cycles (`max_iterations: 2`) to protect local RAM/VRAM and free-tier quotas.
5. **Human Approval Gate**: Require explicit human approval before merging, force-push, pushing to `main` or to another remote, deleting remote branches, destructive file deletions, or deployments. Pushing a new branch of an accepted task needs no approval (`AGENTS.md`, rule 11).

## 4. Third-Party Skills, Scripts, and MCP Servers
- Read bundled scripts before their first run, and run unreviewed ones at tier 3.
- Run dependency installs inside the sandbox, never on the host.
- Pin MCP server package versions; avoid `@latest` in new or updated entries.
- Treat tools that execute arbitrary code (for example browser "run code" tools) as shell access.
- Give each MCP server the narrowest filesystem scope and token that works.

## 5. Git, Resources, and Lifecycle
- Use short-lived, narrowly scoped tokens or a deploy key, never personal or admin credentials.
- Run as a non-root user with CPU, memory, process, and wall-clock limits.
- Keep sandboxes ephemeral; destroy them when the task ends.

## 6. Verification
Run `bash .agents/scripts/verify-sandbox.sh` inside any sandboxed environment. It checks that:
- `~/.ssh`, `~/.aws`, and the Docker socket are absent or unreadable.
- Writing outside the project fails.
- No environment variable name looks like a key, token, secret, password, or credential (values are never printed).
- An allowlisted host is reachable, an unlisted host is blocked, and `169.254.169.254` does not answer.
- The Git workspace works.

Adjust it with `SANDBOX_ALLOWED_URL`, `SANDBOX_DENIED_URL`, and `SANDBOX_ALLOWED_ENV` (space-separated names that are expected, such as a scoped gateway key). Run it with Bash from inside the project.

A pass covers only these probes. Record what a hijacked agent could still do in the chosen setup.

## 7. Hybrid `ai-core` Distribution
- **Local workstation**: `ai-core attach <target> --profile sandbox --mode symlink`
- **Containers / Devcontainers / Remote runners**: `ai-core attach <target> --profile sandbox --mode copy` (zero host-path dependencies)
- **IP-Leak Protection**: Never commit `.agents/`, `AGENTS.md` overlays, or `*-memory.md` into target repositories. Keep them excluded via `.git/info/exclude` and guarded by `.agents/hooks/prevent-ai-ip-leak`.
