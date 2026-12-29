---
description: "Convert approved goals into milestones, task DAGs, file-ownership locks, and verification gates."
---

# /plan-project

> **Workflow:** `/plan-project` | **Primary Specialists:** `@project-manager`, `@orchestrator`, `@solution-architect`, `@goal`

## Input

Target / Task Description: **`{{input}}`**

If `{{input}}` is empty, inspect `.orchestra/GOAL.md` and `.orchestra/STATE.md` if present, or ask the user to state the target in one sentence before proceeding.

## Protocol

1. Read `.orchestra/GOAL.md` and verify `AC-*` criteria exist.
2. `@project-manager` builds `.orchestra/TASKS.json` with explicit `depends_on` edges and disjoint `files` ownership.
3. `@orchestrator` validates zero cyclic dependencies and prepares parallel execution waves (`python3 tools/orchestra_state.py ready`).

## Handoff & Persistence

Record completed phase outcomes, exact verification commands run, and next steps in `.orchestra/HANDOFFS.md` and `.orchestra/STATE.md`.
