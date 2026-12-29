# Usage Guide — All Platforms & Workflows

Development Orchestra works across **Google Antigravity**, **Claude Code**, **OpenCode**, **OpenAI Codex CLI**, **Cursor**, **Gemini CLI**, and **GitHub Copilot**.

---

## 1. Core Workflows (Website Development & Reverse Engineering)

### A. Build a Full-Stack Website or SaaS App
Invoke `/goal` (or select `@goal` + `@orchestrator` from Plugins):
```text
/goal Build a SaaS web app with authentication, Stripe subscriptions, admin dashboard, and responsive marketing pages.
```
What happens automatically:
1. `@goal` creates `.orchestra/GOAL.md` with numbered acceptance criteria (`AC-01`, `AC-02`, ...).
2. `@project-manager` + `@solution-architect` build `.orchestra/TASKS.json` and lock API/DB contracts.
3. `@ui-ux-designer` + `@design-system-engineer` create design tokens & WCAG 2.2 AA layout specs.
4. `@database-architect`, `@backend-developer`, `@frontend-developer`, and `@seo-master` execute in coordinated parallel waves with file locks (`.orchestra/LOCKS.json`).
5. `@qa-tester` -> `@security-auditor` -> `@code-reviewer` -> `@goal` verify every criterion before sign-off.

### B. Reverse-Engineer an Authorized Website (Audit / Design Tokens / API Blueprint / Rebuild)
Invoke `/reverse-engineer` or mention `@website-reverse-engineer`:
```text
/reverse-engineer https://staging.your-site.local --mode website
```
Or run the standalone recon script directly:
```bash
python3 tools/website_recon.py https://staging.your-site.local
```
Outputs produced:
- `WEBSITE_RE_REPORT.md` — Tech stack, rendering mode (SSR/SSG/CSR), routes, security headers, SEO tags
- `design-tokens.json` — Color palette, typography, spacing, breakpoints
- `api-contract.openapi.yaml` — Observed API endpoints (cookies/tokens redacted)

> **Authorization Rule:** Only inspect websites you own, local/staging environments, or targets with explicit authorization. Never bypass CAPTCHAs or login gates.

### C. Search Skills & Manage Shared State Locally
```bash
# Search 56 indexed custom + open-source skills
python3 tools/skill_registry.py reverse
python3 tools/skill_registry.py --category frontend

# Initialize .orchestra/ state and manage file locks
python3 tools/orchestra_state.py --root /path/to/project init --goal "My Web App"
python3 tools/orchestra_state.py --root /path/to/project lock --agent frontend-developer src/app/page.tsx
python3 tools/orchestra_state.py --root /path/to/project unlock --agent frontend-developer
```

---

## 2. Setup & Usage by Platform

### 1) Google Antigravity (App, IDE & `agy` CLI)
**Global Install (recommended — makes all 92 specialists appear under `@ -> Plugins` and `agy agent`):**
```bash
bash installers/antigravity/install.sh
bash installers/antigravity/install-oss-foundations.sh
```
**Project-Local Install (adds `.agents/workflows/`, `.agents/agents/`, `.agents/plugins/`):**
```bash
bash installers/antigravity/install.sh --project /path/to/your-project
```
**How to use in Antigravity:**
- **App / IDE Chat:** Type `@goal`, `@website-reverse-engineer`, `@frontend-developer`, etc. under **Plugins**, or type `/goal`, `/reverse-engineer`, `/design-website`, `/security-audit`, `/seo-audit`.
- **CLI (`agy`):**
  ```bash
  agy --agent goal
  agy --agent website-reverse-engineer
  agy plugin list --json
  ```

### 2) Claude Code
**Install into a project (or `~/.claude` manually):**
```bash
bash installers/generic/install.sh --platform claude-code --target /path/to/your-project
```
Creates `.claude-plugin/plugin.json`, `.claude/agents/*.md` (mapped to `Read`/`Write`/`Edit`/`Bash`/`Agent`), `.claude/skills/*/SKILL.md`, `.claude/commands/*.md`, and `CLAUDE.md`.
**How to use in Claude Code:**
```text
/goal Build a responsive SaaS landing page and dashboard
/reverse-engineer https://localhost:3000 --mode website
```
Or ask Claude Code to delegate to subagents (`goal`, `website-reverse-engineer`, `nextjs-specialist`, `security-auditor`).

### 3) OpenCode
**Install into a project:**
```bash
bash installers/generic/install.sh --platform opencode --target /path/to/your-project
```
For global OpenCode install, copy the generated `.opencode/{agents,skills,commands}` into `~/.config/opencode/`.
**How to use in OpenCode:**
- Invoke subagents with `@goal`, `@website-reverse-engineer`, `@frontend-developer`, or run slash commands `/goal`, `/reverse-engineer`, `/code-review`.

### 4) OpenAI Codex CLI
**Install into a project:**
```bash
bash installers/generic/install.sh --platform codex --target /path/to/your-project
```
Creates `.agents/skills/` (skills + workflow skills), `.codex/agents/`, and `AGENTS.md`.
**How to use in Codex CLI:**
- Reference skills with `$goal-control-and-scope`, `$website-reverse-engineering`, `$orchestra-goal`, or ask Codex to follow `AGENTS.md` and delegate to `@goal` / `@website-reverse-engineer`.

### 5) Cursor
**Install into a project:**
```bash
bash installers/generic/install.sh --platform cursor --target /path/to/your-project
```
Creates `.cursor/agents/`, `.cursor/skills/`, `.cursor/commands/`, and `.cursor/rules/development-orchestra.mdc`.
**How to use in Cursor:**
- Use `/goal`, `/reverse-engineer`, or `@` mention agents/skills in Cursor Agent chat.

### 6) Gemini CLI
**Install into a project (or link as Gemini CLI extension):**
```bash
bash installers/generic/install.sh --platform gemini-cli --target /path/to/your-project
```
Creates `gemini-extension.json`, `GEMINI.md`, `.gemini/agents/`, `.gemini/skills/`, and `.gemini/commands/*.toml`.
**How to use in Gemini CLI:**
```bash
gemini extensions link /path/to/your-project
# Then run slash commands /goal, /reverse-engineer, /security-audit inside Gemini CLI
```

### 7) GitHub Copilot (VS Code & CLI)
**Install into a project:**
```bash
bash installers/generic/install.sh --platform copilot --target /path/to/your-project
```
Creates `.github/agents/*.agent.md`, `.github/skills/*/SKILL.md`, and `.github/copilot-instructions.md`.
**How to use in Copilot:**
- Select any specialist agent (`goal`, `website-reverse-engineer`, etc.) in the VS Code Copilot Chat agent dropdown or invoke `/` workflow skills.
