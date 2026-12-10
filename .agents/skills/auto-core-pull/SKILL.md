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

| Trigger | Covers | Requires | How |
| :--- | :--- | :--- | :--- |
| **Hub git hooks** (`.husky/post-commit`, `.husky/post-merge`) | Commits and merges made on this machine | git, python3 | Run the script in the background; always on, no installation |
| **Manual / agent** | On demand | python3 | Run the command above, or invoke `core-sync-runner` |
| **Optional timer** | Changes pushed from another machine | An OS scheduler (cron on macOS/Linux) | Not installed by the hub; see below |

Git hooks cannot see remote changes until something runs `git pull`. Remote detection therefore needs a timer, which depends on the operating system.

### Optional timer (cron, macOS and Linux)

The hub does not install a timer. To enable one, generate the line and add it yourself:

```bash
cd "$(git rev-parse --show-toplevel)"   # run from the hub root
python3 .agents/skills/auto-core-pull/scripts/auto_pull.py --print-cron   # prints one crontab line
crontab -e                                 # paste the line, then save
```

Logs go to `/tmp/ai-core-auto-pull.log`. Remove the line with `crontab -e`. Windows has no generator yet.
