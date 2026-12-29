# Changelog

## [1.2.0] - 2026-12-29

### Added
- **94 specialist agents** (added `@threejs-specialist` and `@astro-specialist`, plus Blender MCP `.glb` provenance & WebGL performance rules).
- **13 custom skills** / **57 indexed skills** (extracted `3d-webgl-scrollytelling/SKILL.md`).
- Deep reverse-engineering & visual QA CLI suite: `website_recon.py --scroll-frames --inspect-webgl`, `tools/video_storyboard.py`, `tools/visual_diff.py` (SSIM), `tools/har_to_openapi.py`, `tools/tokens_to_tailwind.py`.
- Machine-enforced DAG & done-task evidence validator (`tools/orchestra_state.py validate`), stdio MCP wrapper (`mcp/orchestra_mcp.py`), starter template (`templates/scrollytelling-astro-three/`), GitHub Actions CI (`.github/workflows/ci.yml`), and single-source `VERSION` sync (`scripts/bump-version.py`).

## [1.0.0] - 2026-12-29

### Added
- Complete 11-department multi-agent organization (**92 specialist agents** including `@goal`, `@orchestrator`, and `@website-reverse-engineer`).
- **52 adapted open-source specialist agents** (MIT-attributed from `VoltAgent/awesome-claude-code-subagents`, `wshobson/agents`, and `addyosmani/agent-skills`) + **40 original custom agents**.
- **12 custom Antigravity `SKILL.md` packages** (including `website-reverse-engineering`) + **44 curated open-source skills** indexed in `skills/REGISTRY.json` and searchable via `tools/skill_registry.py`.
- **20 Antigravity workflows** (`/goal`, `/brainstorm`, `/plan-project`, `/reverse-engineer`, `/security-audit`, `/seo-audit`, etc.).
- Shared state & file-lock coordinator (`tools/orchestra_state.py`) and read-only authorized website recon utility (`tools/website_recon.py`).
- Strict Antigravity plugin builder (`scripts/build-antigravity-plugin.py`), Antigravity/generic installers with automatic configuration backup, and pre-publish security scanner (`scripts/security-scan.sh`).
- Full documentation suite (`AGENT_CATALOG.md`, `SKILL_CATALOG.md`, `OPEN_SOURCE_SOURCES.md`, `INSTALLATION_GUIDE.md`, `GITHUB_PUBLISHING_GUIDE.md`, `SETUP_REPORT.md`).
