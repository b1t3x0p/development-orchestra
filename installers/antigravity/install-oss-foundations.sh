#!/usr/bin/env bash
set -euo pipefail

GEMINI_CONFIG="${GEMINI_CONFIG_DIR:-$HOME/.gemini/config}"
CACHE_DIR="${XDG_CACHE_HOME:-$HOME/.cache}/development-orchestra-oss"
mkdir -p "$CACHE_DIR" "$GEMINI_CONFIG/plugins" "$GEMINI_CONFIG/skills"

echo "[info] Installing curated open-source skill foundations (MIT / Apache-2.0)..."

install_git_repo() {
  local name="$1"
  local url="$2"
  local dest="$CACHE_DIR/$name"
  if [[ -d "$dest/.git" ]]; then
    echo "[update] $name"
    git -C "$dest" pull --ff-only --quiet || true
  else
    echo "[clone] $name <- $url"
    git clone --depth 1 --quiet "$url" "$dest"
  fi
}

# 1. obra/superpowers (MIT) — native .antigravity-plugin
install_git_repo "superpowers" "https://github.com/obra/superpowers.git"
if command -v agy >/dev/null 2>&1; then
  rm -rf "$GEMINI_CONFIG/plugins/superpowers"
  mkdir -p "$GEMINI_CONFIG/plugins/superpowers"
  cp -a "$CACHE_DIR/superpowers/.antigravity-plugin/plugin.json" "$GEMINI_CONFIG/plugins/superpowers/plugin.json"
  cp -a "$CACHE_DIR/superpowers/skills" "$GEMINI_CONFIG/plugins/superpowers/skills"
  mkdir -p "$GEMINI_CONFIG/plugins/superpowers/rules"
  cp -a "$CACHE_DIR/superpowers/AGENTS.md" "$GEMINI_CONFIG/plugins/superpowers/rules/AGENTS.md"
  cp -a "$CACHE_DIR/superpowers/LICENSE" "$GEMINI_CONFIG/plugins/superpowers/LICENSE"
  agy plugin validate "$GEMINI_CONFIG/plugins/superpowers" --json >/dev/null && echo "[ok] superpowers plugin installed"
fi

# 2. nextlevelbuilder/ui-ux-pro-max-skill (MIT)
install_git_repo "ui-ux-pro-max-skill" "https://github.com/nextlevelbuilder/ui-ux-pro-max-skill.git"
mkdir -p "$GEMINI_CONFIG/plugins/ui-ux-pro-max"
cat > "$GEMINI_CONFIG/plugins/ui-ux-pro-max/plugin.json" <<'JSON'
{
  "name": "ui-ux-pro-max",
  "version": "2.0.0",
  "description": "Design intelligence skills adapted from nextlevelbuilder/ui-ux-pro-max-skill (MIT)",
  "license": "MIT",
  "repository": "https://github.com/nextlevelbuilder/ui-ux-pro-max-skill"
}
JSON
rm -rf "$GEMINI_CONFIG/plugins/ui-ux-pro-max/skills"
cp -a "$CACHE_DIR/ui-ux-pro-max-skill/.claude/skills" "$GEMINI_CONFIG/plugins/ui-ux-pro-max/skills"
cp -a "$CACHE_DIR/ui-ux-pro-max-skill/LICENSE" "$GEMINI_CONFIG/plugins/ui-ux-pro-max/LICENSE"
echo "[ok] ui-ux-pro-max plugin installed"

# 3. addyosmani/agent-skills (MIT)
install_git_repo "addyosmani-agent-skills" "https://github.com/addyosmani/agent-skills.git"
mkdir -p "$GEMINI_CONFIG/plugins/addyosmani-agent-skills"
cp -a "$CACHE_DIR/addyosmani-agent-skills/plugin.json" "$GEMINI_CONFIG/plugins/addyosmani-agent-skills/plugin.json"
rm -rf "$GEMINI_CONFIG/plugins/addyosmani-agent-skills/skills"
cp -a "$CACHE_DIR/addyosmani-agent-skills/skills" "$GEMINI_CONFIG/plugins/addyosmani-agent-skills/skills"
cp -a "$CACHE_DIR/addyosmani-agent-skills/LICENSE" "$GEMINI_CONFIG/plugins/addyosmani-agent-skills/LICENSE"
echo "[ok] addyosmani-agent-skills plugin installed"

echo "[done] Curated open-source foundations installed cleanly with original LICENSE files preserved."
