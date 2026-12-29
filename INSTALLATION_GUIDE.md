# Installation Guide

## Prerequisites

- **Google Antigravity** (`agy` CLI / IDE)
- **Python 3.10+** (`python3`)
- **Git** (`git`)
- Optional for MCPs & testing: `node` / `npx`, `uv` / `uvx`, `docker`, `playwright`

## Option 1 — Global Antigravity Installation (Recommended)

Installs the strict-validated `development-orchestra` plugin (`~/.gemini/config/plugins/development-orchestra`) and registers all 92 specialist agents (`~/.gemini/config/agents/`) after backing up existing `~/.gemini/config/` files to `~/.gemini/backups/`.

```bash
bash installers/antigravity/install.sh
```

Verify installation:
```bash
agy plugin list --json
agy agent
```

## Option 2 — Project-Local Antigravity Installation

Installs `.agents/plugins/development-orchestra/`, `.agents/agents/`, and `.agents/workflows/` directly into a target project repository:

```bash
bash installers/antigravity/install.sh --project /path/to/your/project
```

## Option 3 — Install Curated Open-Source Foundations

Clones and installs `obra/superpowers`, `nextlevelbuilder/ui-ux-pro-max-skill`, and `addyosmani/agent-skills` (with original `LICENSE` files preserved):

```bash
bash installers/antigravity/install-oss-foundations.sh
```

## Option 4 — Generic Harness Installation (Claude Code / Codex / Cursor / Gemini CLI)

```bash
bash installers/generic/install.sh /path/to/your/project
```

## Optional MCP Configuration

1. Copy `.env.example` to `.env` (gitignored) or export tokens in your shell.
2. Merge entries from `mcp/mcp_config.template.json` into `~/.gemini/config/mcp_config.json` without hardcoding raw secrets in version-controlled files.

## Uninstall

```bash
bash installers/antigravity/uninstall.sh
```
