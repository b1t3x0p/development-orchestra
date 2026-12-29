---
name: website-reverse-engineering
description: >-
  Use this skill when analyzing an authorized website or web application to
  reconstruct its tech stack, rendering pipeline, DOM/component structure,
  CSS design tokens, client routes, and REST/GraphQL/WebSocket API contracts.
---

# Website Reverse Engineering Skill

> **Category:** `reverse-engineering` | **Origin:** Custom (Development Orchestra, MIT)

## Activation Conditions

Activate when the user or `@orchestrator` requests:
- Reverse-engineering an existing or authorized website (`/reverse-engineer <url-or-har>`)
- Extracting a site's design tokens, typography, layout grid, or responsive patterns
- Mapping an authorized web app's network requests, API endpoints, GraphQL schemas, or WebSocket events
- Producing a clean-room architectural blueprint to rebuild or modernize a site

## Safety, Legal & Technical Boundaries (Honest Scope)

1. **Authorized Targets Only:** Verify the target is user-owned, a local/staging instance, or explicitly authorized for inspection/migration.
2. **No Anti-Bot / Auth / Paywall Bypass:** Never bypass CAPTCHAs, Cloudflare Turnstile, WAF challenges, paywalls, or login boundaries. Stop and report if gated.
3. **What Can vs Cannot Be Reconstructed From a URL:**
   - **Observable & Reconstructable:** Rendered DOM, layout geometry, CSS custom properties, typography, colors, `@keyframes` animations, public client routes, and browser-observed XHR/Fetch/GraphQL/WebSocket API schemas.
   - **NOT Obtainable From a URL:** Server-side backend code, private databases, secrets, or proprietary business logic — these must be designed cleanly from reconstructed API contracts (`api-contract.openapi.yaml`).
4. **Clean-Room Rebuild & Redaction:** Strip `Authorization`, `Cookie`, `Set-Cookie`, CSRF tokens, and PII from all reports. Never pirate copyrighted copy, trademarks, or proprietary assets for impersonation.

## Required Tools

- Rendered Recon CLI: `python3 tools/website_recon.py <url> --render` (uses local headless Chromium when installed, plus stylesheet/token/API-hint parsing)
- Interactive Browser Inspection: Antigravity `browser` subagent, `chrome-devtools-plugin`, or Playwright MCP
- Workspace analysis: `read_file`, `run_command`, `write_file`

## Step-by-Step Methodology

### Phase 1 — Reconnaissance & Tech Stack Fingerprinting
1. Inspect HTTP response headers (`Server`, `X-Powered-By`, `Cache-Control`, `Content-Security-Policy`, `Strict-Transport-Security`, `Set-Cookie` flags).
2. Inspect initial HTML (`view-source` / SSR output vs empty SPA shell):
   - Check framework markers: `__NEXT_DATA__`, `/_next/static/`, `__NUXT__`, `data-reactroot`, `ng-version`, `astro-island`, `svelte-`.
   - Check meta tags: `<title>`, `<meta name="description">`, Open Graph, Twitter cards, canonical link, `application/ld+json` schemas.
   - Check `/robots.txt` and `/sitemap.xml` (publicly advertised crawl surface).

### Phase 2 — Design System & Layout Extraction
1. Capture computed styles across desktop (`1440x900`), tablet (`768x1024`), and mobile (`390x844`) viewports:
   - CSS custom properties (`:root` variables)
   - Font families, weights, sizes, line heights (`h1`–`h6`, `body`, `code`)
   - Color palette (background, surface, primary, accent, border, semantic states)
   - Layout containers, CSS Grid/Flexbox breakpoints, spacing cadence
   - Motion/transition timings and `prefers-reduced-motion` handling
2. Emit a normalized `design-tokens.json` (W3C Design Tokens format) and component inventory table.

### Phase 3 — Client Bundle & Route Discovery
1. List loaded JS/CSS chunks and check for public `.map` files only on owned/authorized builds.
2. Map client-side routes, lazy-loaded chunks, state management patterns (React Query/TanStack, Redux, Zustand, Pinia), and third-party SDKs (analytics, payments, auth providers).

### Phase 4 — Network & API Contract Reconstruction
1. Record observed XHR/Fetch/GraphQL/WebSocket calls during normal navigation:
   - HTTP method, path template (normalize IDs to `{id}`), query params, request JSON shape, response JSON shape, status codes, pagination model.
   - Identify GraphQL endpoint, operation names, query/mutation signatures (respecting disabled introspection).
   - Identify WebSocket URLs, framing format (JSON, Socket.IO, GraphQL-WS), and heartbeat/event types.
2. Redact all credentials/tokens and emit a draft `api-contract.openapi.yaml`.

### Phase 5 — Zero-Omission Fidelity, 3D Scrollytelling & Visual Parity Verification
1. Produce a Mermaid architecture & data-flow diagram (`flowchart LR` + `sequenceDiagram` for auth/checkout/core flows).
2. **Scroll Choreography & Sticky Beat Mapping:** If the reference site uses pinned/scrollytelling transitions (or video walkthrough evidence), map every vertical beat threshold (`0% -> 45% -> 100%`) to tall `.sticky-track` wrappers (`200vh–280vh`) with `height: 100vh; overflow: hidden` pinned `.sticky-viewport` inner stages (`height: auto` on `< 768px` mobile; always `overflow-x: clip` — never `overflow: hidden` — on `html, body`).
3. **3D / WebGL Studio Fidelity (When Three.js / WebGL Is Present):**
   - Drive 3D stages from live DOM section offsets (`getBoundingClientRect`) and damped camera interpolation rather than fragile hardcoded page fractions.
   - Use triplanar / cylindrical UVs on curved bevel walls (`|normal.y| < 0.55`) to prevent radial texture stretching, compute physical rotation/flip clearance offsets above floor geometry, keep interactive DOM regions (`#testimonies`, `#sustainability`, `#footer`) transparent over WebGL, and gate solid backdrops strictly behind `html.no-webgl` (never nulling 2D `<canvas>` HUDs).
4. **Section & Interaction Parity Matrix + Clean-Room Visuals:** Every section, badge, counter, carousel slide, modal, form validation state, and studio prop observed on the reference MUST be implemented; replace proprietary photos/videos with original procedural `<canvas>` or SVG artwork (`posters.ts` pattern) rather than plain text boxes or hotlinks.
5. **Screenshot Comparison Loop:** Capture desktop (`1440x900`) and mobile (`390x844`) Playwright screenshots of Hero, sticky mid-beats, 3D close-ups, interactive controls, and Footer, inspect every image with `read_file`, fix any overlap, clipping, or UV defect, and re-verify before sign-off.

## Example Usage

```text
/reverse-engineer https://staging.myapp.local --mode website
```

## Output Expectations

Deliver:
1. `WEBSITE_RE_REPORT.md` (Stack, Rendering, Routes, Auth/Security, SEO, Gaps)
2. `design-tokens.json` (Colors, Typography, Spacing, Radii, Breakpoints)
3. `api-contract.openapi.yaml` (Reconstructed endpoint schemas, redacted)
4. Handoff summary in `.orchestra/HANDOFFS.md`
