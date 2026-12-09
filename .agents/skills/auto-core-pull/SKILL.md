---
name: auto-core-pull
description: >-
  Automatically run `ai-core pull` on attached repositories when the ai-frontend-core hub
  has new commits. Deterministic script (no model reasoning needed): compares the hub HEAD
  with each attached repo's recorded hub_commit, optionally fast-forwards the hub from origin,
  and pulls only repos that are behind. Use when the user wants attached repos to stay in sync
  with the hub without running ai-core pull by hand, or wants a scheduled or hook-based sync.
  Do not use to change profiles (use repo-sync-watchdog), to promote resources upstream
  (use ai-core promote), or to push anything.
---

# Auto Core Pull (`auto-core-pull`)

Keeps every attached repository (for example `design-tokens`) current with the hub. This job is mechanical, so it runs as a **script, not as model reasoning**. Any model, including the cheapest tier, only needs to run one command and read its output.

## Command

```bash
python3 .agents/skills/auto-core-pull/scripts/auto_pull.py            # pull repos that are behind
python3 .agents/skills/auto-core-pull/scripts/auto_pull.py --check    # report only (exit 1 when behind)
python3 .agents/skills/auto-core-pull/scripts/auto_pull.py --git-pull # fast-forward hub from origin first
python3 .agents/skills/auto-core-pull/scripts/auto_pull.py --repo ~/code/design-tokens
```

Drift detection: `hub HEAD` vs `hub_commit` in each repo's `.agents/.core-state.json`. Repos come from the fleet config (`~/.config/ai-core/config.json`, or `AI_CORE_HOME`).

## Triggers

| Trigger | Covers | How |
| :--- | :--- | :--- |
| **Hub git hooks** (`.husky/post-commit`, `.husky/post-merge`) | Commits and merges made on this machine | Already versioned in the hub; run the script in the background |
| **Scheduler** | Changes pushed from another machine | `auto_pull.py --print-launchd` (macOS) or `--print-cron`; save the output yourself, nothing is installed automatically |
| **Manual / agent** | On demand | Run the command above, or invoke `core-sync-runner` |

## Safety rules

- Never runs `git push`.
- `--git-pull` runs only `git pull --ff-only`, and only when the hub working tree is clean and the branch has an upstream.
- A lock file prevents overlapping runs (stale after 10 minutes).
- A failed repo is reported and does not stop the others.
- Pull keeps each repo's profiles and mode (`ai-core pull` semantics); after a pull, confirm `[IP SAFE]` in the output.
