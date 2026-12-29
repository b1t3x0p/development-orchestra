---
description: "Evaluate system architecture, scalability, data flows, and ADRs for risks and coupling."
---

# /architecture-review

> **Workflow:** `/architecture-review` | **Primary Specialists:** `@solution-architect`, `@technical-lead`, `@database-architect`, `@security-auditor`

## Input

Target / Task Description: **`{{input}}`**

If `{{input}}` is empty, inspect `.orchestra/GOAL.md` and `.orchestra/STATE.md` if present, or ask the user to state the target in one sentence before proceeding.

## Protocol

1. Inspect codebase or proposed `ARCHITECTURE.md` and ADRs.
2. `@solution-architect` reviews scalability, failure modes, and service boundaries.
3. `@database-architect` checks data modeling & hot paths; `@security-auditor` checks trust boundaries.
4. Emit `ARCHITECTURE_REVIEW.md` with Critical/Warning findings and updated ADRs.

## Handoff & Persistence

Record completed phase outcomes, exact verification commands run, and next steps in `.orchestra/HANDOFFS.md` and `.orchestra/STATE.md`.
