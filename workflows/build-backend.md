---
description: "Implement scalable backend services, business logic, workers, and integrations."
---

# /build-backend

> **Workflow:** `/build-backend` | **Primary Specialists:** `@backend-developer`, `@nodejs-specialist`, `@python-developer`, `@go-developer`, `@java-developer`, `@integration-engineer`

## Input

Target / Task Description: **`{{input}}`**

If `{{input}}` is empty, inspect `.orchestra/GOAL.md` and `.orchestra/STATE.md` if present, or ask the user to state the target in one sentence before proceeding.

## Protocol

1. Read `.orchestra/GOAL.md`, schema contracts, and `openapi.yaml`; acquire write locks on `src/backend/**`.
2. Dispatch the matching language specialist (`@nodejs-specialist`, `@python-developer`, `@go-developer`, `@java-developer`, `@php-developer`).
3. Enforce input validation, structured logging, graceful shutdown, and integration tests before releasing locks.

## Handoff & Persistence

Record completed phase outcomes, exact verification commands run, and next steps in `.orchestra/HANDOFFS.md` and `.orchestra/STATE.md`.
