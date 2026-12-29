---
description: "Design normalized schemas, indexing strategies, caching, and zero-downtime migrations."
---

# /database-design

> **Workflow:** `/database-design` | **Primary Specialists:** `@database-architect`, `@postgresql-specialist`, `@redis-specialist`, `@database-performance-engineer`, `@data-migration-engineer`

## Input

Target / Task Description: **`{{input}}`**

If `{{input}}` is empty, inspect `.orchestra/GOAL.md` and `.orchestra/STATE.md` if present, or ask the user to state the target in one sentence before proceeding.

## Protocol

1. `@database-architect` models entities, relationships, and multi-tenant isolation.
2. Engine specialist (`@postgresql-specialist`, `@mysql-specialist`, `@mongodb-specialist`) + `@redis-specialist` refine indexes, RLS, and cache TTLs.
3. `@data-migration-engineer` writes expand-and-contract migrations with verified rollback SQL.

## Handoff & Persistence

Record completed phase outcomes, exact verification commands run, and next steps in `.orchestra/HANDOFFS.md` and `.orchestra/STATE.md`.
