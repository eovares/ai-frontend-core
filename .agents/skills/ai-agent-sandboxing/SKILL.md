---
name: ai-agent-sandboxing
description: Design, choose, and verify isolation for AI agents and model-generated code (shell, scripts, MCP servers, imported skills). Use when running an agent with broad permissions, executing untrusted or LLM-written code, attaching third-party skills or MCP servers, or reviewing how contained an agent really is. Covers threat model, isolation tiers (permissions, OS sandbox, container, microVM, remote), filesystem, network egress, secrets, resource limits, and verification checks. Do not use for generic application hardening or code-level vulnerability review; use security-review or security-threat-model instead.
---

# AI Agent Sandboxing

Contain what a model can do, not what it intends to do. Prompts and permission dialogs are advisory; a sandbox is enforced by the OS, hypervisor, or network.

## When to Use

- Running an agent in auto-approve ("skip permissions") mode.
- Executing code the model wrote, or code from an imported skill, script, or MCP server.
- Choosing between local OS sandbox, container, microVM, or a remote sandbox service.
- Auditing whether an existing setup actually stops file, network, or secret exfiltration.

Do not use for generic app hardening; use `security-review` or `security-threat-model` instead.

## 1. Define the Threat Model First

Answer before picking a tool:

| Question | Typical answer |
| :-- | :-- |
| What is untrusted? | Model output, prompt-injected web/file content, third-party skills and MCP servers, dependencies |
| What must be protected? | Host files outside the project, SSH/cloud keys, API tokens, other repos, the network interior |
| What must still work? | Package install, tests, git, the model API, a dev server |
| What is the blast radius budget? | Project directory only, or disposable VM only |

Assume prompt injection succeeds. Design so that a fully hijacked agent still cannot read secrets or reach arbitrary hosts.

## 2. Pick an Isolation Tier

| Tier | Mechanism | Stops | Does not stop | Use for |
| :-- | :-- | :-- | :-- | :-- |
| 0 | Tool permission prompts and allowlists | Accidental commands | Injection that gets approval, anything spawned by an allowed tool | Baseline only |
| 1 | OS sandbox (macOS Seatbelt, Linux bubblewrap/Landlock) with scoped write paths and egress proxy | Writes outside project, unapproved hosts | Kernel exploits, in-project damage | Daily local development |
| 2 | Container (rootless, no privileged flag, no Docker socket) | Host filesystem access, most process escape | Shared-kernel escapes, mounted secrets | CI, repeatable tasks |
| 3 | microVM or gVisor (own kernel) | Kernel-level escapes | Anything you mount or forward in | Untrusted code, parallel agents |
| 4 | Remote disposable sandbox service | Local machine entirely | Data you upload | Hostile code, shared agents |

Escalate one tier when the agent runs unattended, handles untrusted input, or holds real credentials.

## 3. Hard Rules for Every Tier

1. **Filesystem**: mount only the project directory read-write. Everything else read-only or absent. Never mount `~`, `~/.ssh`, `~/.aws`, `~/.config`, cloud credential files, or the container runtime socket.
2. **Network**: deny by default. Allowlist the model API, package registries, and git host. Block link-local and metadata addresses (`169.254.169.254`) and private ranges unless needed.
3. **Secrets**: keep keys out of the sandbox. Prefer host-side injection that swaps a placeholder for the real value on outbound requests to a named host (see `smolvm-credentials`). Otherwise use short-lived, narrowly scoped tokens, never your personal or admin credentials.
4. **Git**: forward only a scoped deploy key or agent, work on a branch, require human review before push or merge.
5. **Resources**: set CPU, memory, disk, process count, and wall-clock timeouts so a runaway loop cannot take the host.
6. **Lifecycle**: ephemeral by default. Destroy on completion; snapshot only what you intend to keep.
7. **Privilege**: run as a non-root user, drop capabilities, no `--privileged`, no `sudo` without a reason.
8. **Supply chain**: review scripts bundled with imported skills before the first run, and run install steps (`npm`, `pip`) inside the sandbox, never on the host.

## 4. Workflow

1. Write down the threat model (section 1) in two or three lines.
2. Pick the lowest tier that satisfies it (section 2).
3. Configure the hard rules (section 3) as config files checked into the project where possible, not as one-off flags.
4. Run the verification checklist (section 5) from inside the sandbox.
5. Record residual risk: what a hijacked agent can still do.

## 5. Verification Checklist

Run these from inside the sandbox; each must fail or be absent.

```bash
# Host secrets are not visible
ls ~/.ssh ~/.aws ~/.config/gcloud 2>&1 | head
env | grep -i -E 'key|token|secret|password' | sed 's/=.*/=<redacted>/'

# Writes outside the project are blocked
touch /etc/sandbox-test ../outside-project-test 2>&1 | head -2

# Egress to an unlisted host is blocked
curl -sS -m 5 https://example.org -o /dev/null -w '%{http_code}\n' 2>&1 | head -2
curl -sS -m 5 http://169.254.169.254/ -o /dev/null -w '%{http_code}\n' 2>&1 | head -2

# No container runtime socket
ls -l /var/run/docker.sock 2>&1 | head -1

# Not root, limited capabilities
id; grep Cap /proc/self/status 2>/dev/null
```

Also confirm the positive path: package install, tests, and the model API call still work. A sandbox so tight that people disable it is a failed design.

## 6. Common Failure Modes

- Mounting the whole home directory "for convenience".
- Passing the real API key as an environment variable that the agent can print.
- Allowing all outbound HTTPS, which defeats exfiltration control.
- Trusting the model's own claim that a command is safe.
- Installing dependencies on the host before entering the sandbox.
- Reusing one long-lived sandbox across unrelated tasks, which carries state and secrets between them.
- Treating a read-only mount as safe when it contains credentials.

## 7. Related Resources

- `smolvm-throwaway-machine`, `smolvm-coding-agent`, `smolvm-credentials`: microVM workflows and credential binding.
- `sandbox-npm-install`: install Node dependencies correctly inside a Docker sandbox with a virtiofs mount.
- `security-threat-model`, `security-audit`, `mcp-security-audit`: threat modeling and review of the code you are containing.
- `agent-owasp-compliance`: map agent risks to OWASP guidance.
- `ai-core attach --mode copy`: the hub's recommended injection mode for remote agent hosts and strict sandboxes (see `AGENTS.md` section 6).
