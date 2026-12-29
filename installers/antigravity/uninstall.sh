#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "$SCRIPT_DIR/../.." && pwd)"
GEMINI_CONFIG="${GEMINI_CONFIG_DIR:-$HOME/.gemini/config}"

rm -rf "$GEMINI_CONFIG/plugins/development-orchestra"

# Only remove agent files and per-agent plugins that match names shipped by development-orchestra
for agent_file in "$REPO_ROOT"/agents/*/*.md; do
  name="$(basename "$agent_file" .md)"
  rm -f "$GEMINI_CONFIG/agents/$name.md"
  rm -rf "$GEMINI_CONFIG/plugins/$name"
done

echo "[uninstalled] Removed development-orchestra plugin and specialist agents from $GEMINI_CONFIG."
