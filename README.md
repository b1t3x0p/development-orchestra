# Development Orchestra

A complete, open-source-first **multi-agent AI engineering organization** for **website development**, **full-stack web apps**, and **authorized website & codebase reverse engineering** — built natively for **Google Antigravity** and exportable to **Claude Code**, **OpenCode**, **OpenAI Codex CLI**, **Cursor**, **Gemini CLI**, and **GitHub Copilot**.

Give `@goal` a project idea — or point `/reverse-engineer` at an authorized website or codebase — and coordinate **92 specialist agents across 11 departments**, **56 indexed skills**, **20 workflows**, shared `.orchestra/` state, and MCP tool integrations.

---

## Architecture & Coordination

```text
User Request -> @goal (.orchestra/GOAL.md: AC-*) -> @orchestrator (TASKS.json DAG + LOCKS.json)
   ├── Planning & Architecture: @project-manager, @business-analyst, @solution-architect, @technical-lead
   ├── Design & Frontend:       @ui-ux-designer, @design-system-engineer, @frontend-developer, @nextjs-specialist, ...
   ├── Backend & Database:      @backend-developer, @api-engineer, @database-architect, @postgresql-specialist, ...
   ├── Reverse Engineering:     @website-reverse-engineer, @reverse-engineer, @codebase-analyst, @api-reverse-engineer, ...
   ├── QA & Security Gates:     @qa-tester, @playwright-specialist, @security-auditor, @secrets-auditor, ...
   ├── SEO, DevOps & Delivery:  @seo-master, @devops-engineer, @docker-specialist, @code-reviewer, @release-manager
   └── Final Verification:      @goal verifies every AC-* against observed test/scan evidence
```

### Shared State (`.orchestra/`)
- `.orchestra/GOAL.md` — Objectives, `AC-*` acceptance criteria, and out-of-scope boundaries (`@goal`).
- `.orchestra/TASKS.json` — Dependency DAG with disjoint `files` ownership (`@project-manager`).
- `.orchestra/LOCKS.json` — File write locks preventing concurrent overwrites (`tools/orchestra_state.py`).
- `.orchestra/STATE.md` & `.orchestra/HANDOFFS.md` — Decisions, active streams, and verified handoffs.

---

## Installation & Setup (All Platforms)

```bash
git clone https://github.com/b1t3x0p/development-orchestra.git
cd development-orchestra
```

### 1. Google Antigravity (App, IDE & `agy` CLI)
Installs the main `development-orchestra` plugin, **92 standalone per-agent plugins** (so `@goal`, `@website-reverse-engineer`, `@frontend-developer`, etc. appear under `@ -> Plugins`), and registers all 92 agents in `~/.gemini/config/agents/` (backing up `~/.gemini/config/` to `~/.gemini/backups/` first):

```bash
# Global install (plugins + agents across all projects)
bash installers/antigravity/install.sh

# Optional: install curated MIT upstream skill plugins (superpowers, ui-ux-pro-max, addyosmani/agent-skills)
bash installers/antigravity/install-oss-foundations.sh

# Project-local install (.agents/plugins, .agents/agents, .agents/workflows)
bash installers/antigravity/install.sh --project /path/to/your-project
```

**Using in Antigravity:**
- **App / IDE Chat:** Mention any specialist under **Plugins** (`@goal`, `@website-reverse-engineer`, `@ui-ux-designer`, `@nextjs-specialist`, `@security-auditor`) or run slash workflows (`/goal`, `/reverse-engineer`, `/design-website`, `/security-audit`, `/seo-audit`).
- **CLI (`agy`):** `agy --agent goal`, `agy --agent website-reverse-engineer`, `agy plugin list --json`, `agy agent`.
- **Uninstall:** `bash installers/antigravity/uninstall.sh`

### 2. Claude Code, OpenCode, Codex CLI, Cursor, Gemini CLI & Copilot
Use `installers/generic/install.sh --platform <name> --target <project-dir>`:

| Platform | Install Command | Generated Output & How to Use |
| :--- | :--- | :--- |
| **Claude Code** | `bash installers/generic/install.sh --platform claude-code --target /path/to/project` | `.claude-plugin/`, `.claude/{agents,skills,commands}`, `CLAUDE.md` — run `/goal`, `/reverse-engineer`, or invoke subagents (`Read`/`Write`/`Edit`/`Bash`/`Agent` mapped) |
| **OpenCode** | `bash installers/generic/install.sh --platform opencode --target /path/to/project` | `.opencode/{agents,skills,commands}`, `AGENTS.md` (copy `.opencode/` to `~/.config/opencode/` for global use) — invoke `@goal`, `@website-reverse-engineer`, `/goal` |
| **OpenAI Codex CLI** | `bash installers/generic/install.sh --platform codex --target /path/to/project` | `.codex/agents/`, `.agents/skills/`, `AGENTS.md` — reference skills with `$goal-control-and-scope`, `$website-reverse-engineering` |
| **Cursor** | `bash installers/generic/install.sh --platform cursor --target /path/to/project` | `.cursor/{agents,skills,commands,rules}` — use `/goal`, `/reverse-engineer`, or `@` agents in Cursor Agent chat |
| **Gemini CLI** | `bash installers/generic/install.sh --platform gemini-cli --target /path/to/project` | `gemini-extension.json`, `.gemini/{agents,skills,commands/*.toml}`, `GEMINI.md` — link with `gemini extensions link /path/to/project` |
| **GitHub Copilot** | `bash installers/generic/install.sh --platform copilot --target /path/to/project` | `.github/{agents/*.agent.md,skills,copilot-instructions.md}` — select specialist agents in Copilot Chat dropdown |
| **Portable `.agents/`** | `bash installers/generic/install.sh --platform generic --target /path/to/project` | `.agents/{agents,skills,workflows}` |
| **Export All** | `bash installers/generic/install.sh --platform all --target ./dist/platforms` | Exports all 6 platform bundles at once |

---

## Core Usage Examples

### Build a Full-Stack Website / SaaS App
```text
/goal Build a SaaS web app with authentication, Stripe subscriptions, admin dashboard, and responsive marketing pages.
```
`@goal` locks acceptance criteria -> `@project-manager` & `@solution-architect` plan DAG & contracts -> `@ui-ux-designer`, `@database-architect`, `@backend-developer`, `@frontend-developer`, `@seo-master` build in lock-safe parallel waves -> `@qa-tester`, `@security-auditor`, `@code-reviewer`, and `@goal` verify completion.

### Reverse-Engineer an Authorized Website
```text
/reverse-engineer https://staging.your-site.local --mode website
```
Or run the read-only recon tool directly:
```bash
python3 tools/website_recon.py https://staging.your-site.local
```
Outputs `WEBSITE_RE_REPORT.md` (stack, routes, headers, SEO), `design-tokens.json`, and `api-contract.openapi.yaml` (cookies/tokens redacted). Only inspect owned, local, staging, or explicitly authorized targets; never bypass CAPTCHAs or login gates.

### Local Utilities & Verification
```bash
# Search 56 indexed custom + open-source skills
python3 tools/skill_registry.py reverse

# Manage .orchestra/ shared state & file locks
python3 tools/orchestra_state.py --root /path/to/project init --goal "My Web App"

# Run automated verification & pre-publish secret scan
python3 tests/verify_orchestra.py
bash scripts/security-scan.sh
```

### Optional MCP Configuration
Copy `.env.example` to `.env` (gitignored) and configure tokens for servers listed in [mcp/mcp_config.template.json](mcp/mcp_config.template.json) and [mcp/mcp-catalog.md](mcp/mcp-catalog.md).

---

## Catalogs & Attribution

- [Agent Catalog (92 Specialists across 11 Departments)](documentation/AGENT_CATALOG.md)
- [Skill Catalog (12 Custom + 44 Curated OSS Skills)](documentation/SKILL_CATALOG.md)
- [MCP Integrations Catalog](mcp/mcp-catalog.md)
- [Open-Source Registry & Attribution](sources/open-source-registry.md)

## License

MIT License — see [LICENSE](LICENSE). All adapted upstream agents and indexed open-source skills preserve their original author attribution and licenses in [sources/open-source-registry.md](sources/open-source-registry.md).
