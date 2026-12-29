---
description: "Measure-first frontend Core Web Vitals, backend latency, and database query plan optimization."
---

# /performance-audit

> **Workflow:** `/performance-audit` | **Primary Specialists:** `@web-performance-specialist`, `@database-performance-engineer`, `@monitoring-engineer`

## Input

Target / Task Description: **`{{input}}`**

If `{{input}}` is empty, inspect `.orchestra/GOAL.md` and `.orchestra/STATE.md` if present, or ask the user to state the target in one sentence before proceeding.

## Protocol

1. Capture baseline metrics (Lighthouse/LCP/INP/CLS, bundle sizes, API p95 latency, SQL `EXPLAIN ANALYZE`).
2. Optimize top bottlenecks (code splitting, image/font loading, N+1 elimination, Redis caching, composite indexes).
3. Re-measure and report verified before/after deltas in `PERFORMANCE_REPORT.md`.

## Handoff & Persistence

Record completed phase outcomes, exact verification commands run, and next steps in `.orchestra/HANDOFFS.md` and `.orchestra/STATE.md`.
