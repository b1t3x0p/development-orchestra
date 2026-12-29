---
description: "Comprehensive technical SEO, on-page metadata, Schema.org JSON-LD, Core Web Vitals, and GEO/AEO audit."
---

# /seo-audit

> **Workflow:** `/seo-audit` | **Primary Specialists:** `@seo-master`, `@technical-seo-specialist`, `@on-page-seo-specialist`, `@schema-specialist`, `@website-audit-specialist`, `@accessibility-seo-specialist`

## Input

Target / Task Description: **`{{input}}`**

If `{{input}}` is empty, inspect `.orchestra/GOAL.md` and `.orchestra/STATE.md` if present, or ask the user to state the target in one sentence before proceeding.

## Protocol

1. `@technical-seo-specialist` verifies `robots.txt`, `sitemap.xml`, canonicals, SSR HTML, and status codes.
2. `@on-page-seo-specialist` + `@schema-specialist` audit titles, meta descriptions, headings, Open Graph, and JSON-LD.
3. `@website-audit-specialist` + `@accessibility-seo-specialist` emit prioritized `SEO_AUDIT_REPORT.md`.

## Handoff & Persistence

Record completed phase outcomes, exact verification commands run, and next steps in `.orchestra/HANDOFFS.md` and `.orchestra/STATE.md`.
