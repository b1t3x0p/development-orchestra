---
name: technical-seo-and-schema
description: >-
  Use this skill when auditing or implementing technical SEO, SSR metadata,
  XML sitemaps, robots.txt, canonicals, JSON-LD Schema.org, Core Web Vitals,
  and GEO/AEO visibility.
---

# Technical SEO, Structured Data & GEO/AEO

> **Category:** `seo` | **Origin:** Custom (Development Orchestra, MIT)
> **Complements:** `SNLabat/SEO-GEO-AEO-Skill`, `chrome-devtools/debug-optimize-lcp`, `wshobson/seo-technical-optimization`

## Activation Conditions

Activate during `/seo-audit` or whenever building public-facing web pages, landing pages, docs sites, or blogs.

## Tool Requirements

- `view_file`, `write_file`, `replace_file_content`, `run_command`, Chrome DevTools MCP

## Step-by-Step Methodology

1. **Crawlability & Indexation:** Verify `robots.txt` rules, dynamic `sitemap.xml`, self-referencing `<link rel="canonical">`, and `noindex` on private/auth/admin routes.
2. **SSR & Metadata:** Ensure public routes render full content, unique `<title>` (50–60 chars), `<meta name="description">` (140–160 chars), Open Graph, and Twitter tags on initial HTTP response.
3. **Structured Data (JSON-LD):** Emit valid `application/ld+json` (`Organization`, `WebSite`, `SoftwareApplication`, `FAQPage`, `BreadcrumbList`) matching visible page text.
4. **Core Web Vitals & Accessibility SEO:** Optimize LCP (`fetchpriority="high"` hero image, preloaded fonts), CLS (`width`/`height` on media), semantic `<main>/<nav>/<article>`, single `<h1>`, and descriptive `alt` text.

## Output Expectations

Deliver `SEO_AUDIT_REPORT.md` plus updated metadata, `sitemap.xml`, `robots.txt`, and validated JSON-LD snippets.

## Safety Rules

- Never inject hidden keyword text, cloaked content, or misleading Schema.org claims not visible to users.
