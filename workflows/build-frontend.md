---
description: "Implement responsive, accessible frontend applications aligned with design tokens and API contracts."
---

# /build-frontend

> **Workflow:** `/build-frontend` | **Primary Specialists:** `@frontend-developer`, `@react-specialist`, `@nextjs-specialist`, `@typescript-expert`, `@tailwind-specialist`, `@web-performance-specialist`

## Input

Target / Task Description: **`{{input}}`**

If `{{input}}` is empty, inspect `.orchestra/GOAL.md` and `.orchestra/STATE.md` if present, or ask the user to state the target in one sentence before proceeding.

## Protocol

1. Read locked `design-tokens.json` and `openapi.yaml` contracts; acquire write locks on `src/frontend/**` via `orchestra_state.py lock`.
2. Select matching framework specialist (`@nextjs-specialist`, `@react-specialist`, `@vue-specialist`, `@angular-specialist`) + `@typescript-expert` + `@tailwind-specialist`.
3. Verify build, typecheck, lint, and browser rendering via `@web-performance-specialist` and release locks.

## Handoff & Persistence

Record completed phase outcomes, exact verification commands run, and next steps in `.orchestra/HANDOFFS.md` and `.orchestra/STATE.md`.
