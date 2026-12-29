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

## Safety & Authorization Rules

1. **Authorized Targets Only:** Verify the target is user-owned, a local/staging instance, or explicitly authorized for inspection.
2. **Respect Access Controls & Anti-Bot Gates:** Never bypass CAPTCHAs, WAF challenges, paywalls, or authentication boundaries. Stop and report if gated.
3. **Redact Secrets:** Strip `Authorization`, `Cookie`, `Set-Cookie`, CSRF tokens, and PII from every captured HAR, markdown report, or OpenAPI draft.
4. **Clean-Room Output:** Extract architectural patterns, tokens, and API schemas — never copy proprietary brand assets or copyrighted content verbatim.

## Required Tools

- Browser inspection: **Playwright MCP** or **Chrome DevTools MCP** (fallback: `curl -I` / `python3` HTML inspection for public static pages)
- Workspace analysis: `read_file`, `run_command (rg)`, `run_command`, `write_file`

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

### Phase 5 — Clean-Room Architecture Synthesis
1. Produce a Mermaid architecture & data-flow diagram (`flowchart LR` + `sequenceDiagram` for auth/checkout/core flows).
2. Document known gaps, dynamic behaviors not exercised, and a recommended clean-room implementation plan for `@solution-architect`.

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
