# Development Orchestra Architecture

## 1. Shared State & Conflict Prevention (`.orchestra/`)

All specialists coordinate through deterministic workspace state files managed via `tools/orchestra_state.py`:

- `.orchestra/GOAL.md` — Owned by `@goal`. Holds problem statement, measurable objectives, `AC-*` acceptance criteria, and `Out of Scope` exclusions.
- `.orchestra/TASKS.json` — Task DAG with explicit `depends_on` edges and disjoint `files` ownership lists.
- `.orchestra/LOCKS.json` — Active file-path write locks preventing two specialists from overwriting each other's changes concurrently.
- `.orchestra/STATE.md` — Current phase, active parallel streams, and architectural conflict resolutions adjudicated by `@orchestrator` + `@solution-architect` + `@technical-lead`.
- `.orchestra/HANDOFFS.md` — Append-only structured handoffs citing exact files modified and verification commands observed.

## 2. Antigravity Native Packaging

`scripts/build-antigravity-plugin.py` compiles the repository into a strict-validated Antigravity plugin (`dist/antigravity-plugin/`) containing:
- `plugin.json` + `assets/logo.svg`
- `rules/AGENTS.md` (loaded by Antigravity when plugin is active)
- `agents/<agent>.md` (all 92 specialist agents)
- `skills/<skill>/SKILL.md` (12 custom skills + 20 `/orchestra-*` workflow skills)

## 3. Website & Codebase Reverse Engineering Pipeline

`/reverse-engineer` supports two authorized modes:
1. **Website Mode (`@website-reverse-engineer`):** Uses `tools/website_recon.py` plus Playwright/Chrome DevTools MCP to fingerprint frameworks, extract CSS design tokens (`design-tokens.json`), reconstruct redacted XHR/GraphQL/WebSocket API schemas (`api-contract.openapi.yaml`), and emit a clean-room rebuild blueprint (`WEBSITE_RE_REPORT.md`).
2. **Codebase / Binary Mode (`@reverse-engineer`, `@codebase-analyst`, `@architecture-discovery-engineer`):** Maps modules, dependency graphs, protocols, and characterization tests (`CODEBASE_INTELLIGENCE.md`).
