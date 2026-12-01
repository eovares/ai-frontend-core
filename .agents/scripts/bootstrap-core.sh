#!/usr/bin/env bash
# bootstrap-core.sh - Multi-machine and remote-agent bootstrapper for ai-frontend-core.
# Clones or updates your private ai-frontend-core hub, installs the global `ai-core` CLI,
# and optionally attaches it to a target repository with invisible .git/info/exclude IP protection.
set -euo pipefail

HUB_REPO="${AI_CORE_REPO:-}"
HUB_DIR="${AI_CORE_HOME:-$HOME/.ai-frontend-core}"
BIN_DIR="${AI_CORE_BIN_DIR:-$HOME/.local/bin}"
TARGET_DIR=""
MODE="copy"

usage() {
  cat <<'EOF'
Usage: bootstrap-core.sh [options]

Options:
  --repo <git-url>      Private Git URL for ai-frontend-core (or set AI_CORE_REPO)
  --hub-dir <path>      Local directory for the core hub (default: $AI_CORE_HOME or ~/.ai-frontend-core)
  --bin-dir <path>      Directory to install global `ai-core` CLI (default: ~/.local/bin)
  --target <path>       Optional target repository to attach immediately
  --mode <symlink|copy> Injection mode when --target is provided (default: copy)
  -h, --help            Show this help message
EOF
}

while [ $# -gt 0 ]; do
  case "$1" in
    --repo)
      HUB_REPO="$2"
      shift 2
      ;;
    --hub-dir)
      HUB_DIR="$2"
      shift 2
      ;;
    --bin-dir)
      BIN_DIR="$2"
      shift 2
      ;;
    --target)
      TARGET_DIR="$2"
      shift 2
      ;;
    --mode)
      MODE="$2"
      shift 2
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      echo "❌ Unknown option: $1" >&2
      usage
      exit 1
      ;;
  esac
done

if [ -d "$HUB_DIR/.git" ]; then
  echo "🔄 Updating existing ai-frontend-core hub in $HUB_DIR..."
  git -C "$HUB_DIR" pull --ff-only
else
  if [ -z "$HUB_REPO" ]; then
    echo "❌ Hub directory not found at $HUB_DIR and no --repo URL (or AI_CORE_REPO) was provided." >&2
    exit 1
  fi
  echo "📥 Cloning private ai-frontend-core hub into $HUB_DIR..."
  git clone --depth 1 "$HUB_REPO" "$HUB_DIR"
fi

echo "🔧 Registering hub and installing global 'ai-core' CLI into $BIN_DIR..."
python3 "$HUB_DIR/.agents/scripts/agents-manager.py" install-cli --bin-dir "$BIN_DIR"

if [ -n "$TARGET_DIR" ]; then
  echo "🔗 Attaching ai-frontend-core ($MODE mode) to $TARGET_DIR..."
  python3 "$HUB_DIR/.agents/scripts/agents-manager.py" attach "$TARGET_DIR" --mode "$MODE"
fi

echo "✅ Bootstrap complete."
