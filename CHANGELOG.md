# Changelog

## [1.0.0] - 2026-12-29

### Added
- Complete 11-department multi-agent organization (**92 specialist agents** including `@goal`, `@orchestrator`, and `@website-reverse-engineer`).
- **52 adapted open-source specialist agents** (MIT-attributed from `VoltAgent/awesome-claude-code-subagents`, `wshobson/agents`, and `addyosmani/agent-skills`) + **40 original custom agents**.
- **12 custom Antigravity `SKILL.md` packages** (including `website-reverse-engineering`) + **44 curated open-source skills** indexed in `skills/REGISTRY.json` and searchable via `tools/skill_registry.py`.
- **20 Antigravity workflows** (`/goal`, `/brainstorm`, `/plan-project`, `/reverse-engineer`, `/security-audit`, `/seo-audit`, etc.).
- Shared state & file-lock coordinator (`tools/orchestra_state.py`) and read-only authorized website recon utility (`tools/website_recon.py`).
- Strict Antigravity plugin builder (`scripts/build-antigravity-plugin.py`), Antigravity/generic installers with automatic configuration backup, and pre-publish security scanner (`scripts/security-scan.sh`).
- Full documentation suite (`AGENT_CATALOG.md`, `SKILL_CATALOG.md`, `OPEN_SOURCE_SOURCES.md`, `INSTALLATION_GUIDE.md`, `GITHUB_PUBLISHING_GUIDE.md`, `SETUP_REPORT.md`).
