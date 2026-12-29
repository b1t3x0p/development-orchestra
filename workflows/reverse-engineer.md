---
description: "Authorized reverse engineering of websites (DOM, design tokens, bundles, network APIs) OR codebases/binaries."
---

# /reverse-engineer

> **Workflow:** `/reverse-engineer` | **Primary Specialists:** `@website-reverse-engineer`, `@reverse-engineer`, `@api-reverse-engineer`, `@architecture-discovery-engineer`, `@binary-analysis-specialist`

## Input

Target / Task Description: **`{{input}}`**

If `{{input}}` is empty, inspect `.orchestra/GOAL.md` and `.orchestra/STATE.md` if present, or ask the user to state the target in one sentence before proceeding.

## Authorization Gate (Mandatory)

Confirm the target URL, HAR capture, codebase, or binary is owned by the user or explicitly authorized. Never bypass CAPTCHAs, WAF challenges, paywalls, or auth walls.

## Mode A — Website Reverse Engineering (`--mode website` or `--mode frontend` for Frontend Replica)

1. **`@website-reverse-engineer` Rendered Snapshot:** Run `python3 tools/website_recon.py <url> --render --out .orchestra/website-snapshot` (plus Antigravity `browser` subagent / `chrome-devtools-plugin` for desktop `1440px` + mobile `390px` visual checks) to capture `rendered.html`, `styles/*.css`, `design-tokens.json`, layout sections, headings outline, SVGs/media, and security headers.
2. **Frontend Replica Mode (`--mode frontend` — No Backend Required):**
   - `@ui-ux-designer` + `@design-system-engineer` map extracted `design-tokens.json` (palette, typography, spacing, `@keyframes`) and `layout_sections` into clean Tailwind/CSS variables and components.
   - `@frontend-developer` / `@nextjs-specialist` rebuilds the faithful responsive frontend UI using clean components and local mock JSON data (without needing backend, database, or private APIs).
   - `@cross-browser-tester` / `browser` subagent verifies desktop + mobile layout parity.
3. **Full Architecture Blueprint Mode (`--mode website`):** `@api-reverse-engineer` also reconstructs observed XHR/Fetch/GraphQL/WebSocket flows (cookies/tokens redacted) into `api-contract.openapi.yaml` and `WEBSITE_RE_REPORT.md` for `@solution-architect`.

## Mode B — Codebase / Protocol / Binary Reverse Engineering (`--mode codebase|binary`)

1. `@codebase-analyst` + `@architecture-discovery-engineer` map entry points, dependencies, and Mermaid C4 diagrams.
2. `@protocol-analyst` / `@binary-analysis-specialist` inspect authorized binaries/protocols with read-only tooling (`readelf`, `objdump`, Ghidra MCP).
3. Deliver `CODEBASE_INTELLIGENCE.md` distinguishing `[OBSERVED]` facts from `[INFERRED]` notes.

## Handoff & Persistence

Record completed phase outcomes, exact verification commands run, and next steps in `.orchestra/HANDOFFS.md` and `.orchestra/STATE.md`.
