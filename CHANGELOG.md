# Changelog

## [1.3.2] - 2026-12-29

### Added
- **2 Additional WebGL Starter Templates (now 10 total in `templates/CATALOG.json`)**:
  - `webgl-bento-globe`: Interactive Three.js wireframe 3D globe with regional camera tweening inside a CSS Bento Grid (Webflow/Awwwards pattern).
  - `webgl-creative-agency`: Split editorial studio hero with GLSL noise-displaced iridescent orb and case-study index rows.
- Updated `3d-webgl-scrollytelling/SKILL.md`, `@threejs-specialist`, `@astro-specialist`, and `/build-frontend` workflow to reference the 10-template scaffolder catalog directly.

## [1.3.1] - 2026-12-29

### Added
- **3 Additional WebGL / Creative Starter Templates (now 8 total in `templates/CATALOG.json`)**:
  - `webgl-shader-backdrop`: Zero-dependency `<shader-backdrop>` Web Component with pointer/DPR GLSL uniforms and `html.no-webgl` fallback (MIT-attributed to `learosema/webgl-templates`).
  - `webgl-fluid-gallery`: Vite + Three.js + GLSL scroll-inertia & cursor-ripple card distortion grid.
  - `webgl-particle-hero`: Vite + Three.js + 4,000-particle GPU morphing hero (Sphere -> Torus -> Helix) with floating HUD.

## [1.3.0] - 2026-12-29

### Added
- **5 Pre-Built Starter Site Templates (`templates/CATALOG.json`)**:
  - `scrollytelling-astro-three`: Full runnable Astro 5 + Three.js + Tailwind CSS v4 3D scrollytelling starter (upgraded with `manualChunks`, `SceneCanvas.ts`, and `html.no-webgl` fallback).
  - `3d-product-configurator`: Vite + TypeScript + Three.js PBR viewer with `OrbitControls`, `RoomEnvironment`, material swatch controls, and camera preset tweening.
  - `saas-nextjs-app`: Next.js 15 App Router + React 19 + Tailwind CSS v4 landing, pricing toggle, dashboard overview, and `/api/health`.
  - `agency-portfolio-motion`: Astro 5 + Tailwind v4 editorial portfolio with reduced-motion-safe reveal choreography.
  - `docs-blog-mdx`: Zero-JS Astro Content Collections documentation and blog starter.
- **`tools/scaffold_site.py` + `site_scaffold` MCP tool + `development-orchestra scaffold` CLI subcommand**: 1-command scaffolding with placeholder substitution (`{{PROJECT_NAME}}`, `{{PROJECT_TITLE}}`).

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
