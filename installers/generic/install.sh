#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "$SCRIPT_DIR/../.." && pwd)"
TARGET_DIR="${1:-.}"

mkdir -p "$TARGET_DIR/.agents/agents" "$TARGET_DIR/.agents/skills" "$TARGET_DIR/.agents/workflows"

for agent_file in "$REPO_ROOT"/agents/*/*.md; do
  cp -a "$agent_file" "$TARGET_DIR/.agents/agents/$(basename "$agent_file")"
done

for skill_md in "$REPO_ROOT"/skills/*/*/SKILL.md; do
  skill_dir="$(dirname "$skill_md")"
  skill_name="$(basename "$skill_dir")"
  rm -rf "$TARGET_DIR/.agents/skills/$skill_name"
  cp -a "$skill_dir" "$TARGET_DIR/.agents/skills/$skill_name"
done

cp -a "$REPO_ROOT/workflows/." "$TARGET_DIR/.agents/workflows/"
echo "[installed] Generic .agents/ bundle installed into $TARGET_DIR/.agents/"
