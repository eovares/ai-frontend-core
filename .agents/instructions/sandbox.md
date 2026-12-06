# AI Sandbox & Hybrid Execution Rules

These rules govern how AI agents and model-generated code execute across local workstations, Docker/Devcontainers, and remote runners in `ai-frontend-core` and attached target repositories.

## 1. Hybrid `ai-core` Distribution
- **Local workstation**: `ai-core attach <target> --profile sandbox --mode symlink`
- **Containers / Devcontainers / Remote runners**: `ai-core attach <target> --profile sandbox --mode copy` (zero host-path dependencies)
- **IP-Leak Protection**: Never commit `.agents/`, `AGENTS.md` overlays, or `*-memory.md` into target repositories. Keep them excluded via `.git/info/exclude` and guarded by `.agents/hooks/prevent-ai-ip-leak`.

## 2. Containment Hard Rules
1. **Filesystem**: Mount only the target project directory read-write. Never mount `~`, `~/.ssh`, `~/.aws`, `~/.config`, or `/var/run/docker.sock`.
2. **Network Egress**: Deny outbound traffic by default; allowlist only the Model Gateway (`localhost:4000` or configured proxy), package registries, and git hosts. Block link-local/metadata IPs (`169.254.169.254`).
3. **Secrets**: Never store real API keys in `.agents/mcp.json`, `Dockerfile`, or `litellm` configs. Use `.agents/mcp.local.json` or host-injected environment variables.
4. **Concurrency & Capacity**: Target **5–10 active agents** per project (5 core roles + up to 5 specialists) with bounded iteration cycles (`max_iterations: 2`) to protect local RAM/VRAM and free-tier quotas.
5. **Human Approval Gate**: Require explicit human approval before `git push`, destructive file deletions, or deployments.

## 3. Verification
Run `bash .agents/scripts/verify-sandbox.sh` inside any sandboxed environment to verify containment and positive-path reachability.
