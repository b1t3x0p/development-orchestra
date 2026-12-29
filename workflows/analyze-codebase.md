---
description: "Rapid brownfield codebase mapping, dependency analysis, and tech-debt discovery."
---

# /analyze-codebase

> **Workflow:** `/analyze-codebase` | **Primary Specialists:** `@codebase-analyst`, `@architecture-discovery-engineer`, `@dependency-analyst`, `@legacy-code-specialist`

## Input

Target / Task Description: **`{{input}}`**

If `{{input}}` is empty, inspect `.orchestra/GOAL.md` and `.orchestra/STATE.md` if present, or ask the user to state the target in one sentence before proceeding.

## Protocol

1. `@codebase-analyst` inventories manifests, entry points, routes, and test suites.
2. `@dependency-analyst` maps package/module graphs and flags circular imports or outdated dependencies.
3. `@architecture-discovery-engineer` produces `CODEBASE_INTELLIGENCE.md` with Mermaid diagrams and exact `file:line` citations.

## Handoff & Persistence

Record completed phase outcomes, exact verification commands run, and next steps in `.orchestra/HANDOFFS.md` and `.orchestra/STATE.md`.
