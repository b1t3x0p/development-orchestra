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

## Mode A — Website Reverse Engineering (`--mode website` or URL target)

1. **`@website-reverse-engineer` Surface Recon:** Run `python3 tools/website_recon.py <url>` (and Playwright/Chrome DevTools MCP if interactive) to fingerprint framework, rendering mode, meta/SEO tags, and security headers.
2. **Design & Layout Extraction:** Extract CSS custom properties, typography, color palette, breakpoints, and component tree into `design-tokens.json`.
3. **Network & API Reconstruction:** `@api-reverse-engineer` inspects XHR/Fetch/GraphQL/WebSocket flows (strictly redacting cookies/tokens/PII) into `api-contract.openapi.yaml`.
4. **Blueprint Synthesis:** Produce `WEBSITE_RE_REPORT.md` + Mermaid diagrams and hand off clean-room specs to `@solution-architect`.

## Mode B — Codebase / Protocol / Binary Reverse Engineering (`--mode codebase|binary`)

1. `@codebase-analyst` + `@architecture-discovery-engineer` map entry points, dependencies, and Mermaid C4 diagrams.
2. `@protocol-analyst` / `@binary-analysis-specialist` inspect authorized binaries/protocols with read-only tooling (`readelf`, `objdump`, Ghidra MCP).
3. Deliver `CODEBASE_INTELLIGENCE.md` distinguishing `[OBSERVED]` facts from `[INFERRED]` notes.

## Handoff & Persistence

Record completed phase outcomes, exact verification commands run, and next steps in `.orchestra/HANDOFFS.md` and `.orchestra/STATE.md`.
