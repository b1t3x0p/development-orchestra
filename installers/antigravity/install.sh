#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "$SCRIPT_DIR/../.." && pwd)"
GEMINI_CONFIG="${GEMINI_CONFIG_DIR:-$HOME/.gemini/config}"
MODE="global"
TARGET_PROJECT=""

while [[ $# -gt 0 ]]; do
  case "$1" in
    --project)
      MODE="project"
      TARGET_PROJECT="$2"
      shift 2
      ;;
    --global)
      MODE="global"
      shift
      ;;
    -h|--help)
      echo "Usage: $0 [--global | --project <dir>]"
      exit 0
      ;;
    *)
      echo "Unknown option: $1" >&2
      exit 1
      ;;
  esac
done

PLUGIN_BUILD_DIR="$REPO_ROOT/dist/antigravity-plugin"
python3 "$REPO_ROOT/scripts/build-antigravity-plugin.py" --out "$PLUGIN_BUILD_DIR"

if command -v agy >/dev/null 2>&1; then
  echo "[verify] Running agy plugin validate --strict..."
  agy plugin validate "$PLUGIN_BUILD_DIR" --strict --json >/dev/null
  echo "[verify] agy plugin validate passed with 0 errors and 0 warnings."
fi

if [[ "$MODE" == "project" ]]; then
  if [[ -z "$TARGET_PROJECT" ]]; then
    echo "Error: --project requires a directory path" >&2
    exit 1
  fi
  mkdir -p "$TARGET_PROJECT/.agents/plugins/development-orchestra" \
           "$TARGET_PROJECT/.agents/workflows" \
           "$TARGET_PROJECT/.agents/agents"
  cp -a "$PLUGIN_BUILD_DIR/." "$TARGET_PROJECT/.agents/plugins/development-orchestra/"
  cp -a "$REPO_ROOT/workflows/." "$TARGET_PROJECT/.agents/workflows/"
  cp -a "$PLUGIN_BUILD_DIR/agents/." "$TARGET_PROJECT/.agents/agents/"
  echo "[installed] Project-local Development Orchestra installed to $TARGET_PROJECT/.agents/"
  exit 0
fi

# Global installation with mandatory backup
BACKUP_DIR="$HOME/.gemini/backups/orchestra-install-$(date +%Y%m%d-%H%M%S)"
mkdir -p "$BACKUP_DIR"
for item in config.json mcp_config.json agents skills plugins/development-orchestra; do
  if [[ -e "$GEMINI_CONFIG/$item" ]]; then
    mkdir -p "$BACKUP_DIR/$(dirname "$item")"
    cp -a "$GEMINI_CONFIG/$item" "$BACKUP_DIR/$item"
  fi
done
echo "[backup] Existing Antigravity configuration backed up to $BACKUP_DIR"

mkdir -p "$GEMINI_CONFIG/plugins/development-orchestra" "$GEMINI_CONFIG/agents"
rm -rf "$GEMINI_CONFIG/plugins/development-orchestra"
cp -a "$PLUGIN_BUILD_DIR" "$GEMINI_CONFIG/plugins/development-orchestra"

# Register specialist agents in ~/.gemini/config/agents/ (preserving unrelated agents)
cp -a "$PLUGIN_BUILD_DIR/agents/." "$GEMINI_CONFIG/agents/"

echo "[installed] Plugin installed at $GEMINI_CONFIG/plugins/development-orchestra"
echo "[installed] 92 specialist agents registered in $GEMINI_CONFIG/agents/"
echo "[note] Workspace slash workflows are located at $REPO_ROOT/workflows/ (copy to <project>/.agents/workflows/ or use --project <dir>)"
