---
description: "Adversarial multi-dimensional code review across correctness, architecture, security, and performance."
---

# /code-review

> **Workflow:** `/code-review` | **Primary Specialists:** `@code-reviewer`, `@secure-code-reviewer`, `@technical-lead`

## Input

Target / Task Description: **`{{input}}`**

If `{{input}}` is empty, inspect `.orchestra/GOAL.md` and `.orchestra/STATE.md` if present, or ask the user to state the target in one sentence before proceeding.

## Protocol

1. Inspect `git diff` / changed modules and `.orchestra/GOAL.md`.
2. `@code-reviewer` + `@secure-code-reviewer` audit correctness, edge cases, abstractions, SQL/XSS/auth boundaries, and N+1 queries.
3. Emit `CODE_REVIEW.md` with `Critical` / `Required` / `Optional` / `Nit` findings and `APPROVE` or `REQUEST_CHANGES` verdict.

## Handoff & Persistence

Record completed phase outcomes, exact verification commands run, and next steps in `.orchestra/HANDOFFS.md` and `.orchestra/STATE.md`.
