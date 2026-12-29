#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "$SCRIPT_DIR/../.." && pwd)"
PLATFORM="generic"
TARGET_DIR="."

while [[ $# -gt 0 ]]; do
  case "$1" in
    --platform)
      PLATFORM="$2"
      shift 2
      ;;
    --target)
      TARGET_DIR="$2"
      shift 2
      ;;
    -h|--help)
      cat <<'EOF'
Usage: install.sh [--platform <generic|claude-code|opencode|codex|cursor|gemini-cli|copilot|all>] [--target <dir>]

Platforms:
  generic      Install portable .agents/{agents,skills,workflows} into <dir>
  claude-code  Install .claude-plugin/, .claude/{agents,skills,commands}, CLAUDE.md
  opencode     Install .opencode/{agents,skills,commands}, AGENTS.md
  codex        Install .codex/agents/, .agents/skills/, AGENTS.md
  cursor       Install .cursor/{agents,skills,commands,rules}
  gemini-cli   Install gemini-extension.json, .gemini/{agents,skills,commands}, GEMINI.md
  copilot      Install .github/{agents,skills,copilot-instructions.md}
  all          Export every platform package into <dir>/<platform>/
EOF
      exit 0
      ;;
    *)
      TARGET_DIR="$1"
      shift
      ;;
  esac
done

if [[ "$PLATFORM" == "generic" ]]; then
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
  exit 0
fi

python3 "$REPO_ROOT/scripts/build-multiplatform.py" --platform "$PLATFORM" --target "$TARGET_DIR"
