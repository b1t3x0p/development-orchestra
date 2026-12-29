# Development Orchestra

A complete, open-source-first **multi-agent AI engineering organization** built natively for **Google Antigravity** (and portable to Claude Code, Codex CLI, Cursor, and Gemini CLI).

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

## Quick Start

```bash
git clone <your-repo-url> development-orchestra
cd development-orchestra

# 1. Verify agents, skills, plugin build, tools, and security hygiene
python3 tests/verify_orchestra.py
bash scripts/security-scan.sh

# 2. Install into Google Antigravity (automatically backs up ~/.gemini/config/)
bash installers/antigravity/install.sh

# 3. Optional: install curated MIT/Apache-2.0 upstream skill foundations
bash installers/antigravity/install-oss-foundations.sh
```

## Documentation

- [Installation Guide](INSTALLATION_GUIDE.md)
- [Agent Catalog (92 Specialists)](AGENT_CATALOG.md)
- [Skill Catalog & Registry](SKILL_CATALOG.md)
- [Open-Source Attribution Registry](OPEN_SOURCE_SOURCES.md)
- [Setup & Verification Report](SETUP_REPORT.md)
- [GitHub Publishing Guide](GITHUB_PUBLISHING_GUIDE.md)
- [Architecture & Coordination Protocol](documentation/ARCHITECTURE.md)

## License

MIT License — see [LICENSE](LICENSE). All adapted upstream agents and indexed open-source skills retain their original author attribution and licenses in [sources/open-source-registry.md](sources/open-source-registry.md).
