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
   - `@ui-ux-designer` + `@motion-designer` + `@design-system-engineer` map extracted `design-tokens.json`, `sticky_rules_count`, and video/screenshot choreography into CSS variables, pinned `100vh` sticky scroll beats, and procedural `<canvas>`/SVG clean-room artwork.
   - `@frontend-developer` / `@nextjs-specialist` rebuilds the faithful responsive frontend UI (plus damped Three.js camera, triplanar cork/material shaders, and transparent 3D windows when WebGL is used) with local mock data (without needing backend or private APIs).
   - `@qa-tester` / `@cross-browser-tester` / `browser` subagent verifies 5-viewport responsiveness (`1440px` to `320px`), sticky beat screenshots (`read_file` visual check), WebGL fallback (`html.no-webgl`), and `prefers-reduced-motion`.
3. **Full Architecture Blueprint Mode (`--mode website`):** `@api-reverse-engineer` also reconstructs observed XHR/Fetch/GraphQL/WebSocket flows (cookies/tokens redacted) into `api-contract.openapi.yaml` and `WEBSITE_RE_REPORT.md` for `@solution-architect`.

## Mode B — Codebase / Protocol / Binary Reverse Engineering (`--mode codebase|binary`)

1. `@codebase-analyst` + `@architecture-discovery-engineer` map entry points, dependencies, and Mermaid C4 diagrams.
2. `@protocol-analyst` / `@binary-analysis-specialist` inspect authorized binaries/protocols with read-only tooling (`readelf`, `objdump`, Ghidra MCP).
3. Deliver `CODEBASE_INTELLIGENCE.md` distinguishing `[OBSERVED]` facts from `[INFERRED]` notes.

## Handoff & Persistence

Record completed phase outcomes, exact verification commands run, and next steps in `.orchestra/HANDOFFS.md` and `.orchestra/STATE.md`.
