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

1. **`@website-reverse-engineer` Rendered & Motion Snapshot:**
   - Run `python3 tools/website_recon.py <url> --render --scroll-frames 20 --inspect-webgl --out .orchestra/website-snapshot` (plus Antigravity `browser` subagent / `chrome-devtools-plugin` for desktop `1440px` + mobile `390px` checks) to capture `rendered.html`, `styles/*.css`, `design-tokens.json`, `keyframes/*.png`, `layout_geometry`, `webgl_profile`, interactive controls, and redacted security headers.
   - If the user supplies a screen recording MP4/WebM walkthrough, run `python3 tools/video_storyboard.py <video> --out .orchestra/storyboard` to extract every scene transition beat before layout or camera design.
2. **Frontend Replica Mode (`--mode frontend` — No Backend Required):**
   - `@ui-ux-designer` + `@motion-designer` + `@design-system-engineer` map extracted `design-tokens.json` (converted via `python3 tools/tokens_to_tailwind.py design-tokens.json`), `sticky_rules_count`, and video/keyframe choreography into Tailwind `@theme`/CSS variables, pinned `100vh` sticky scroll beats, and procedural `<canvas>`/SVG clean-room artwork.
   - `@frontend-developer` / `@astro-specialist` / `@threejs-specialist` / `@nextjs-specialist` rebuild the faithful responsive UI (bootstrapped via `python3 tools/scaffold_site.py --template scrollytelling-astro-three` when WebGL + sticky scroll are detected, with dynamic `manualChunks`, triplanar UVs, and `html.no-webgl` fallback) using local mock data.
   - `@qa-tester` / `@cross-browser-tester` / `browser` subagent verify 5-viewport responsiveness (`1440px` to `320px`), `CLS <= 0.05`, sticky beat screenshots (`python3 tools/visual_diff.py` + `read_file` visual check), WebGL fallback (`html.no-webgl`), and `prefers-reduced-motion`.
3. **Full Architecture Blueprint Mode (`--mode website`):** `@api-reverse-engineer` also reconstructs observed XHR/Fetch/GraphQL/WebSocket flows (converting captured HAR logs via `python3 tools/har_to_openapi.py <capture.har>` with cookies/tokens redacted) into `api-contract.openapi.yaml` and `WEBSITE_RE_REPORT.md` for `@solution-architect`.

## Mode B — Codebase / Protocol / Binary Reverse Engineering (`--mode codebase|binary`)

1. `@codebase-analyst` + `@architecture-discovery-engineer` map entry points, dependencies, and Mermaid C4 diagrams.
2. `@protocol-analyst` / `@binary-analysis-specialist` inspect authorized binaries/protocols with read-only tooling (`readelf`, `objdump`, Ghidra MCP).
3. Deliver `CODEBASE_INTELLIGENCE.md` distinguishing `[OBSERVED]` facts from `[INFERRED]` notes.

## Handoff & Persistence

Record completed phase outcomes, exact verification commands run, and next steps in `.orchestra/HANDOFFS.md` and `.orchestra/STATE.md`.
