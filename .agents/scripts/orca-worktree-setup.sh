#!/usr/bin/env bash
# Prepares a new Orca worktree of a project that uses ai-frontend-core.
#
# Run it as the Orca setup command for the repository (Settings > Repository,
# command source "Local only"), so nothing about the hub is committed:
#
#   "$ORCA_ROOT_PATH/.agents/scripts/orca-worktree-setup.sh"
#
# It does two things, and only when the primary checkout is attached:
#   1. Links the worktree's .agents/context/ to the primary checkout's, so every
#      worktree of the project reads and writes the same local AI context.
#   2. Attaches the same profiles and mode as the primary checkout.
# It never deletes anything. Running it twice gives the same result.
set -euo pipefail

root="${ORCA_ROOT_PATH:?ORCA_ROOT_PATH is not set; run this from an Orca setup script}"
worktree="${ORCA_WORKTREE_PATH:?ORCA_WORKTREE_PATH is not set; run this from an Orca setup script}"
state="$root/.agents/.core-state.json"

if [ "$root" = "$worktree" ]; then
  echo "[orca-setup] Primary checkout; nothing to do."
  exit 0
fi
if [ ! -f "$state" ]; then
  echo "[orca-setup] $root is not attached to ai-frontend-core; nothing to do."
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

shared="$root/.agents/context"
link="$worktree/.agents/context"
mkdir -p "$shared" "$worktree/.agents"
if [ -L "$link" ]; then
  echo "[orca-setup] .agents/context already linked."
elif [ -e "$link" ]; then
  echo "[orca-setup] $link already exists and is not a link; left as is (not shared)." >&2
else
  ln -s "$shared" "$link"
  echo "[orca-setup] Linked .agents/context to $shared"
fi

echo "[orca-setup] Attaching profiles '$profiles' ($mode mode)"
ai-core attach "$worktree" --profile "$profiles" --mode "$mode"
