# Development Orchestra

A complete, open-source-first **multi-agent AI engineering organization** for **website development**, **full-stack web apps**, and **authorized website & codebase reverse engineering** — built natively for **Google Antigravity** and ready for **Claude Code**, **OpenCode**, **OpenAI Codex CLI**, **Cursor**, **Gemini CLI**, and **GitHub Copilot**.

Give `@goal` a project idea — or point `/reverse-engineer` at an authorized website or codebase — and coordinate **94 specialist agents across 11 departments**, **57 indexed skills**, **20 workflows**, shared `.orchestra/` state, and MCP tool integrations.

---

## Easiest Setup: Download ZIP + Paste Prompt to Your AI

### Step 1 — Download the ZIP
Download the repository archive directly from GitHub:
- **Direct ZIP Download:** `https://github.com/b1t3x0p/development-orchestra/archive/refs/heads/main.zip`

*(Or clone with `git clone https://github.com/b1t3x0p/development-orchestra.git`.)*

### Step 2 — Give This Prompt to Any AI Assistant
Whether you are using **Google Antigravity**, **Claude Code**, **OpenCode**, **Codex CLI**, **Cursor**, **Gemini CLI**, or **GitHub Copilot**, paste this prompt (adjust the path or URL if needed):

```text
Download or unzip https://github.com/b1t3x0p/development-orchestra/archive/refs/heads/main.zip into a temporary folder (or use my downloaded development-orchestra-main.zip), inspect install.sh first, and install all Development Orchestra agents, skills, plugins, and workflows for my current platform (<antigravity | claude-code | opencode | codex | cursor | gemini-cli | copilot>). Verify the installation and report the active agents, skills, and slash workflows.
```

> **What `install.sh` does when unzipped:**
> - **Antigravity:** Backs up `~/.gemini/config/`, builds & strict-validates the `development-orchestra` plugin + all `94` standalone per-agent plugins (`@goal`, `@website-reverse-engineer`, `@threejs-specialist`, etc.), and installs workflows.
> - **Claude Code / OpenCode / Codex / Cursor / Gemini CLI / Copilot:** Automatically translates tool names, agent frontmatter, skills, rules, and slash commands into that platform's native folder structure.

---

## Manual / CLI Installation (All Platforms)

```bash
# From extracted ZIP or git clone:
cd development-orchestra

# Auto-detect platform and install
bash install.sh

# Or target a specific platform explicitly:
bash install.sh --platform antigravity
bash install.sh --platform antigravity --with-oss                  # Also installs superpowers, ui-ux-pro-max, addyosmani/agent-skills
bash install.sh --platform antigravity --target /path/to/project   # Project-local .agents/
bash install.sh --platform claude-code --target /path/to/project
bash install.sh --platform opencode --target /path/to/project
bash install.sh --platform codex --target /path/to/project
bash install.sh --platform cursor --target /path/to/project
bash install.sh --platform gemini-cli --target /path/to/project
bash install.sh --platform copilot --target /path/to/project
bash install.sh --platform all --target ./dist/platforms           # Export all platforms at once
```

### Build Per-Platform Release ZIPs Locally
If you want pre-built, ready-to-unzip platform archives (`development-orchestra-<platform>.zip` for Antigravity, Claude Code, OpenCode, Codex, Cursor, Gemini CLI, Copilot), download them directly from **GitHub Releases** (`v1.2.0`+) or build locally:

```bash
python3 scripts/build-release-zips.py --out ./dist/zips
```
Then unzip the matching `<platform>.zip` straight into your project root (or `~/.gemini/config/` for Antigravity global).

### Install via GitHub Packages (`npm`)
```bash
npm install -g @b1t3x0p/development-orchestra --registry=https://npm.pkg.github.com
development-orchestra --version
```

---

## Platform Usage Reference

| Platform | Generated Files | How to Invoke |
| :--- | :--- | :--- |
| **Google Antigravity** | `~/.gemini/config/plugins/{development-orchestra,<94-agents>}`, `~/.gemini/config/agents/`, `.agents/workflows/` | Mention `@goal`, `@website-reverse-engineer`, etc. under **Plugins**, run `/goal` or `/reverse-engineer`, or CLI `agy --agent goal` |
| **Claude Code** | `.claude-plugin/`, `.claude/{agents,skills,commands}`, `CLAUDE.md` | Run `/goal`, `/reverse-engineer`, or delegate to subagents |
| **OpenCode** | `.opencode/{agents,skills,commands}`, `AGENTS.md` | Invoke `@goal`, `@website-reverse-engineer`, `/goal` (copy `.opencode/` to `~/.config/opencode/` for global use) |
| **OpenAI Codex CLI** | `.codex/agents/`, `.agents/skills/`, `AGENTS.md` | Reference skills with `$goal-control-and-scope`, `$website-reverse-engineering` |
| **Cursor** | `.cursor/{agents,skills,commands,rules}` | Use `/goal`, `/reverse-engineer`, or `@` agents in Cursor Agent chat |
| **Gemini CLI** | `gemini-extension.json`, `.gemini/{agents,skills,commands/*.toml}`, `GEMINI.md` | Link with `gemini extensions link /path/to/project` and run `/goal` |
| **GitHub Copilot** | `.github/{agents/*.agent.md,skills,copilot-instructions.md}` | Select specialist agents in VS Code Copilot Chat dropdown |

---

## Core Workflows & Tools

### 1. Build a Full-Stack Website / SaaS App
```text
/goal Build a SaaS web app with authentication, Stripe subscriptions, admin dashboard, and responsive marketing pages.
```
`@goal` locks acceptance criteria in `.orchestra/GOAL.md` -> `@project-manager` & `@solution-architect` build `.orchestra/TASKS.json` -> `@ui-ux-designer`, `@database-architect`, `@backend-developer`, `@frontend-developer`, `@seo-master` build in file-locked parallel waves (`.orchestra/LOCKS.json`) -> `@qa-tester`, `@security-auditor`, `@code-reviewer`, and `@goal` verify completion.

### 2. Reverse-Engineer an Authorized Website
```text
/reverse-engineer https://staging.your-site.local --mode website
```
Or run the read-only recon tool directly:
```bash
python3 tools/website_recon.py https://staging.your-site.local
```
Produces `WEBSITE_RE_REPORT.md`, `design-tokens.json`, and `api-contract.openapi.yaml` (cookies/tokens redacted). Only inspect owned, local, staging, or explicitly authorized targets; never bypass CAPTCHAs or login gates.

### 3. Pre-Built Starter Templates (1-Command Scaffolding)
Jump-start new 3D websites, configurators, SaaS apps, studio portfolios, and docs portals without boilerplate setup:

| Template ID | Stack | Best For |
| :--- | :--- | :--- |
| `scrollytelling-astro-three` | Astro 5 + Three.js + Tailwind v4 | Pinned 3D product launches & scroll-coupled WebGL showcases |
| `3d-product-configurator` | Vite + Three.js + `OrbitControls` + PBR | Interactive 3D hardware/product viewers & material switchers |
| `webgl-shader-backdrop` | Vite + WebGL/GLSL + `<shader-backdrop>` | Fullscreen pointer-reactive GLSL ambient backgrounds (MIT `learosema/webgl-templates`) |
| `webgl-fluid-gallery` | Vite + Three.js + Custom GLSL | Kinetic scroll-inertia & hover ripple lookbooks / portfolio grids |
| `webgl-particle-hero` | Vite + Three.js + GLSL `Points` | 4,000-particle GPU morphing hero with floating HUD switcher |
| `webgl-bento-globe` | Vite + Three.js + CSS Bento Grid | Interactive 3D orbital globe inside a responsive glass Bento Grid (Webflow/Awwwards pattern) |
| `webgl-creative-agency` | Vite + Three.js + GLSL Displacement | Split creative studio hero with iridescent orb & case-study index |
| `saas-nextjs-app` | Next.js 15 + React 19 + Tailwind v4 | Full-stack SaaS landing, pricing toggle, dashboard & `/api/health` |
| `agency-portfolio-motion` | Astro 5 + Tailwind v4 + IO Motion | Editorial dark-mode studio/agency portfolio sites |
| `docs-blog-mdx` | Astro 5 Content Collections | Zero-JS documentation portals, changelogs & technical blogs |

```bash
python3 tools/scaffold_site.py --list
python3 tools/scaffold_site.py --template scrollytelling-astro-three --name my-3d-site --dest ./my-3d-site
# Or via the npm package CLI:
development-orchestra scaffold -t webgl-bento-globe -n spatial-cloud -d ./spatial-cloud
```

### 4. Local Utilities & Verification
```bash
python3 tools/skill_registry.py reverse          # Search 57 indexed custom + OSS skills
python3 tools/scaffold_site.py --list            # List 10 starter site templates
python3 tools/orchestra_state.py validate        # Validate .orchestra/ DAG, locks & evidence
python3 tools/website_recon.py <url> --render --scroll-frames 20 --inspect-webgl
python3 tools/video_storyboard.py <video.mp4>    # Scene-change beat storyboard (ffmpeg)
python3 tools/visual_diff.py --ref <r> --local <l> --min-ssim 0.70
python3 tools/har_to_openapi.py <capture.har>    # Redacted OpenAPI 3.1 reconstruction
python3 tools/tokens_to_tailwind.py <tokens.json> # Emit Tailwind v4 @theme + CSS vars
python3 mcp/orchestra_mcp.py                     # Stdio MCP server for orchestra tools
python3 scripts/bump-version.py --check          # Read single-source VERSION manifest
python3 tests/verify_orchestra.py                # Verify agents, skills, TOML/JSON & exports
bash scripts/security-scan.sh                    # Pre-publish secret & hygiene scan
bash installers/antigravity/uninstall.sh         # Uninstall from Antigravity global config
```

---

## Catalogs, MCP & Attribution

- [Agent Catalog (94 Specialists across 11 Departments)](documentation/AGENT_CATALOG.md)
- [Skill Catalog (13 Custom + 44 Curated OSS Skills)](documentation/SKILL_CATALOG.md)
- [MCP Integrations Catalog](mcp/mcp-catalog.md) & [MCP Config Template](mcp/mcp_config.template.json)
- [Open-Source Registry & Attribution](sources/open-source-registry.md)

## License

MIT License — see [LICENSE](LICENSE). All adapted upstream agents and indexed open-source skills preserve their original author attribution and licenses in [sources/open-source-registry.md](sources/open-source-registry.md).
