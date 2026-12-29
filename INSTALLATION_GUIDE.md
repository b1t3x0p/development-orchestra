# Installation Guide

Development Orchestra supports **Google Antigravity** natively plus **Claude Code**, **OpenCode**, **OpenAI Codex CLI**, **Cursor**, **Gemini CLI**, and **GitHub Copilot**.

## Prerequisites

- **Python 3.10+** (`python3`)
- **Git** (`git`)
- Platform CLI/IDE (e.g. Google Antigravity `agy`, Claude Code, OpenCode, Codex CLI, Cursor, Gemini CLI, or VS Code Copilot)
- Optional for MCPs & browser/security tooling: `node`/`npx`, `uv`/`uvx`, `docker`, `playwright`

---

## 1. Google Antigravity

### Global Install (Plugins + Agents across all projects)
Installs the main `development-orchestra` plugin, **92 standalone per-agent plugins** (so `@goal`, `@website-reverse-engineer`, etc. appear under `@ -> Plugins`), and registers all 92 agents in `~/.gemini/config/agents/` after backing up `~/.gemini/config/` to `~/.gemini/backups/`:

```bash
bash installers/antigravity/install.sh
```

### Project-Local Install
Installs `.agents/plugins/`, `.agents/agents/`, and `.agents/workflows/` directly into a target project:

```bash
bash installers/antigravity/install.sh --project /path/to/your/project
```

### Install Curated Open-Source Foundations
Clones and installs `obra/superpowers` (MIT), `nextlevelbuilder/ui-ux-pro-max-skill` (MIT), and `addyosmani/agent-skills` (MIT) with original `LICENSE` files preserved:

```bash
bash installers/antigravity/install-oss-foundations.sh
```

Verify in Antigravity:
```bash
agy plugin list --json
agy agent
```

---

## 2. Other AI Coding Platforms (`installers/generic/install.sh`)

Use `--platform` to generate native agent, skill, command, and rule layouts for any supported platform:

| Platform | Install Command |
| :--- | :--- |
| **Claude Code** | `bash installers/generic/install.sh --platform claude-code --target /path/to/project` |
| **OpenCode** | `bash installers/generic/install.sh --platform opencode --target /path/to/project` |
| **OpenAI Codex CLI** | `bash installers/generic/install.sh --platform codex --target /path/to/project` |
| **Cursor** | `bash installers/generic/install.sh --platform cursor --target /path/to/project` |
| **Gemini CLI** | `bash installers/generic/install.sh --platform gemini-cli --target /path/to/project` |
| **GitHub Copilot** | `bash installers/generic/install.sh --platform copilot --target /path/to/project` |
| **Portable `.agents/`** | `bash installers/generic/install.sh --platform generic --target /path/to/project` |
| **Export All Platforms** | `bash installers/generic/install.sh --platform all --target ./dist/platforms` |

See [documentation/USAGE_GUIDE.md](documentation/USAGE_GUIDE.md) for platform-by-platform commands and usage examples.

---

## 3. Optional MCP Configuration

1. Copy `.env.example` to `.env` (gitignored) or export tokens in your shell.
2. Merge entries from [mcp/mcp_config.template.json](mcp/mcp_config.template.json) into your local MCP configuration without committing raw secrets.

## 4. Uninstall (Antigravity)

```bash
bash installers/antigravity/uninstall.sh
```
