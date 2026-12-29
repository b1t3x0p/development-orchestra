#!/usr/bin/env bash
set -euo pipefail

# Universal Development Orchestra installer (works from git clone or extracted GitHub ZIP)
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PLATFORM="auto"
TARGET_DIR=""
INSTALL_OSS="false"

while [[ $# -gt 0 ]]; do
  case "$1" in
    --platform)
      PLATFORM="$2"
      shift 2
      ;;
    --target|--project)
      TARGET_DIR="$2"
      shift 2
      ;;
    --with-oss)
      INSTALL_OSS="true"
      shift
      ;;
    -h|--help)
      cat <<'EOF'
Development Orchestra Universal Installer

Usage:
  bash install.sh [--platform <auto|antigravity|claude-code|opencode|codex|cursor|gemini-cli|copilot|generic|all>] [--target <dir>] [--with-oss]

Examples:
  bash install.sh                                         # Auto-detect installed platform (defaults to Antigravity if agy/gemini present)
  bash install.sh --platform antigravity                  # Global Antigravity install (main plugin + 92 agent plugins)
  bash install.sh --platform claude-code --target .       # Install into current project for Claude Code
  bash install.sh --platform opencode --target .          # Install into current project for OpenCode
  bash install.sh --platform codex --target .             # Install into current project for OpenAI Codex CLI
  bash install.sh --platform cursor --target .            # Install into current project for Cursor
  bash install.sh --platform gemini-cli --target .        # Install into current project for Gemini CLI
  bash install.sh --platform copilot --target .           # Install into current project for GitHub Copilot
EOF
      exit 0
      ;;
    *)
      echo "Unknown option: $1" >&2
      exit 1
      ;;
  esac
done

detect_platform() {
  if command -v agy >/dev/null 2>&1 || [[ -d "$HOME/.gemini/config" ]]; then
    echo "antigravity"
  elif [[ -n "$TARGET_DIR" && -d "$TARGET_DIR/.claude" ]] || command -v claude >/dev/null 2>&1; then
    echo "claude-code"
  elif command -v opencode >/dev/null 2>&1 || [[ -d "$HOME/.config/opencode" ]]; then
    echo "opencode"
  elif command -v codex >/dev/null 2>&1; then
    echo "codex"
  elif command -v gemini >/dev/null 2>&1; then
    echo "gemini-cli"
  else
    echo "generic"
  fi
}

if [[ "$PLATFORM" == "auto" ]]; then
  PLATFORM="$(detect_platform)"
  echo "[auto-detect] Selected platform: $PLATFORM"
fi

case "$PLATFORM" in
  antigravity)
    if [[ -n "$TARGET_DIR" ]]; then
      bash "$SCRIPT_DIR/installers/antigravity/install.sh" --project "$TARGET_DIR"
    else
      bash "$SCRIPT_DIR/installers/antigravity/install.sh"
    fi
    if [[ "$INSTALL_OSS" == "true" ]]; then
      bash "$SCRIPT_DIR/installers/antigravity/install-oss-foundations.sh"
    fi
    ;;
  claude-code|opencode|codex|cursor|gemini-cli|copilot|generic|all)
    DEST="${TARGET_DIR:-.}"
    bash "$SCRIPT_DIR/installers/generic/install.sh" --platform "$PLATFORM" --target "$DEST"
    ;;
  *)
    echo "Unsupported platform: $PLATFORM" >&2
    exit 1
    ;;
esac
