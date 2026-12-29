# Development Orchestra

A complete, open-source-first **multi-agent AI engineering organization** for **website development**, **full-stack web apps**, and **authorized website & codebase reverse engineering** — built natively for **Google Antigravity** and exportable to **Claude Code**, **OpenCode**, **OpenAI Codex CLI**, **Cursor**, **Gemini CLI**, and **GitHub Copilot**.

Give `@goal` a project idea — or point `/reverse-engineer` at an authorized website or codebase — and coordinate **92 specialist agents across 11 departments**, **56 indexed skills**, **20 workflows**, shared `.orchestra/` state, and MCP tool integrations.

## Architecture Overview

```text
User Request -> @goal (Objectives & AC-*) -> @orchestrator (DAG & File Locks)
   ├── Planning & Architecture: @project-manager, @business-analyst, @solution-architect, @technical-lead
   ├── Design & Frontend:       @ui-ux-designer, @design-system-engineer, @frontend-developer, @nextjs-specialist, ...
   ├── Backend & Database:      @backend-developer, @api-engineer, @database-architect, @postgresql-specialist, ...
   ├── Reverse Engineering:     @website-reverse-engineer, @reverse-engineer, @codebase-analyst, @api-reverse-engineer, ...
   ├── QA & Security Gates:     @qa-tester, @playwright-specialist, @security-auditor, @secrets-auditor, ...
   ├── SEO, DevOps & Delivery:  @seo-master, @devops-engineer, @docker-specialist, @code-reviewer, @release-manager
   └── Final Verification:      @goal verifies every AC-* against observed test/scan evidence
```

## Quick Start (All Platforms)

```bash
git clone https://github.com/b1t3x0p/development-orchestra.git
cd development-orchestra
```

### 1. Google Antigravity (App, IDE & `agy` CLI)
```bash
# Global install: main plugin + 92 standalone per-agent plugins (@goal, @website-reverse-engineer, ...)
bash installers/antigravity/install.sh

# Optional: install curated MIT upstream skill foundations (superpowers, ui-ux-pro-max, addyosmani/agent-skills)
bash installers/antigravity/install-oss-foundations.sh

# Project-local install (.agents/plugins, .agents/agents, .agents/workflows)
bash installers/antigravity/install.sh --project /path/to/your-project
```

### 2. Claude Code, OpenCode, Codex CLI, Cursor, Gemini CLI & Copilot
```bash
# Claude Code (.claude-plugin/, .claude/{agents,skills,commands}, CLAUDE.md)
bash installers/generic/install.sh --platform claude-code --target /path/to/project

# OpenCode (.opencode/{agents,skills,commands}, AGENTS.md)
bash installers/generic/install.sh --platform opencode --target /path/to/project

# OpenAI Codex CLI (.codex/agents/, .agents/skills/, AGENTS.md)
bash installers/generic/install.sh --platform codex --target /path/to/project

# Cursor (.cursor/{agents,skills,commands,rules})
bash installers/generic/install.sh --platform cursor --target /path/to/project

# Gemini CLI (gemini-extension.json, .gemini/{agents,skills,commands}, GEMINI.md)
bash installers/generic/install.sh --platform gemini-cli --target /path/to/project

# GitHub Copilot (.github/{agents,skills,copilot-instructions.md})
bash installers/generic/install.sh --platform copilot --target /path/to/project

# Export all platforms at once
bash installers/generic/install.sh --platform all --target ./dist/platforms
```

## How to Use

- **Build a Website / SaaS App:** Run `/goal Build a SaaS app with auth, Stripe billing, admin dashboard, and responsive design` (or attach `@goal` + `@orchestrator`).
- **Reverse-Engineer an Authorized Website:** Run `/reverse-engineer https://staging.example.local --mode website` (or attach `@website-reverse-engineer`), or run:
  ```bash
  python3 tools/website_recon.py https://staging.example.local
  ```
- **Search Skills Registry:** `python3 tools/skill_registry.py reverse`
- **Verify Everything:** `python3 tests/verify_orchestra.py && bash scripts/security-scan.sh`

## Documentation

- [Usage Guide (All Platforms & Workflows)](documentation/USAGE_GUIDE.md)
- [Installation Guide](INSTALLATION_GUIDE.md)
- [Agent Catalog (92 Specialists)](AGENT_CATALOG.md)
- [Skill Catalog & Registry](SKILL_CATALOG.md)
- [Open-Source Attribution Registry](OPEN_SOURCE_SOURCES.md)
- [Setup & Verification Report](SETUP_REPORT.md)
- [GitHub Publishing Guide](GITHUB_PUBLISHING_GUIDE.md)
- [Architecture & Coordination Protocol](documentation/ARCHITECTURE.md)

## License

MIT License — see [LICENSE](LICENSE). All adapted upstream agents and indexed open-source skills retain their original author attribution and licenses in [sources/open-source-registry.md](sources/open-source-registry.md).
