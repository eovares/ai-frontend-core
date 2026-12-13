#!/usr/bin/env bash
# Prepares a new Orca worktree of a project that uses ai-frontend-core.
#
# Run it as the Orca setup command for the repository (Settings > Project Settings >
# project > Hooks & cleanup, command source "Local only"), so nothing about the hub is committed:
#
#   "$ORCA_ROOT_PATH/.agents/scripts/orca-worktree-setup.sh"
#
# In a project attached to ai-frontend-core it:
#   1. Links the worktree's .agents/context/ to the primary checkout's, so every
#      worktree of the project reads and writes the same local AI context.
#   2. Attaches the same profiles and mode as the primary checkout.
# In the ai-frontend-core hub itself it only does step 1: everything else is
# already tracked by Git.
# It never deletes user files. Running it twice gives the same result.
set -euo pipefail

root="${ORCA_ROOT_PATH:?ORCA_ROOT_PATH is not set; run this from an Orca setup script}"
worktree="${ORCA_WORKTREE_PATH:?ORCA_WORKTREE_PATH is not set; run this from an Orca setup script}"
state="$root/.agents/.core-state.json"

if [ "$root" = "$worktree" ]; then
  echo "[orca-setup] Primary checkout; nothing to do."
  exit 0
fi
is_hub=0
if [ -f "$root/.agents/core.json" ] && [ -f "$root/.agents/scripts/agents-manager.py" ] && [ ! -L "$root/.agents/scripts" ]; then
  is_hub=1
fi
if [ "$is_hub" -eq 0 ] && [ ! -f "$state" ]; then
  echo "[orca-setup] $root is not attached to ai-frontend-core; nothing to do."
  exit 0
fi

shared="$root/.agents/context"
link="$worktree/.agents/context"
mkdir -p "$shared" "$worktree/.agents"
if [ -L "$link" ]; then
  echo "[orca-setup] .agents/context already linked."
elif [ -d "$link" ] && [ -z "$(find "$link" -mindepth 1 ! -name .gitkeep -print -quit)" ]; then
  # Only a tracked placeholder: hide it from this worktree's index, then link.
  if git -C "$worktree" ls-files --error-unmatch .agents/context/.gitkeep >/dev/null 2>&1; then
    git -C "$worktree" update-index --skip-worktree .agents/context/.gitkeep
  fi
  rm -f "$link/.gitkeep"
  rmdir "$link"
  ln -s "$shared" "$link"
  echo "[orca-setup] Linked .agents/context to $shared"
elif [ -e "$link" ]; then
  echo "[orca-setup] $link has its own files; left as is (not shared)." >&2
else
  ln -s "$shared" "$link"
  echo "[orca-setup] Linked .agents/context to $shared"
fi

if [ "$is_hub" -eq 1 ]; then
  echo "[orca-setup] ai-frontend-core hub: rules and resources are tracked; nothing to attach."
  exit 0
fi
if ! command -v ai-core >/dev/null 2>&1; then
  echo "[orca-setup] ai-core is not on PATH. Install it with: agents-manager.py install-cli" >&2
  exit 1
fi

read -r profiles mode < <(python3 - "$state" <<'PY'
import json, sys
state = json.load(open(sys.argv[1], encoding="utf-8"))
profiles = state.get("profiles") or [state.get("profile") or "minimal"]
print(",".join(profiles), state.get("mode") or "symlink")
PY
)

echo "[orca-setup] Attaching profiles '$profiles' ($mode mode)"
ai-core attach "$worktree" --profile "$profiles" --mode "$mode"
