---
description: "Generate and verify READMEs, OpenAPI docs, architecture guides, and operational runbooks."
---

# /generate-documentation

> **Workflow:** `/generate-documentation` | **Primary Specialists:** `@technical-writer`, `@api-documentation-engineer`, `@readme-specialist`

## Input

Target / Task Description: **`{{input}}`**

If `{{input}}` is empty, inspect `.orchestra/GOAL.md` and `.orchestra/STATE.md` if present, or ask the user to state the target in one sentence before proceeding.

## Protocol

1. Inspect live codebase, scripts, env schemas, and OpenAPI definitions directly.
2. `@technical-writer`, `@api-documentation-engineer`, and `@readme-specialist` produce `README.md`, API reference, and runbooks.
3. Verify every documented command and file path against the workspace.

## Handoff & Persistence

Record completed phase outcomes, exact verification commands run, and next steps in `.orchestra/HANDOFFS.md` and `.orchestra/STATE.md`.
