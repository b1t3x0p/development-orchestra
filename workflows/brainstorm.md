---
description: "Structured ideation and trade-off exploration before committing to architecture or code."
---

# /brainstorm

> **Workflow:** `/brainstorm` | **Primary Specialists:** `@goal`, `@product-manager`, `@business-analyst`, `@solution-architect`

## Input

Target / Task Description: **`{{input}}`**

If `{{input}}` is empty, inspect `.orchestra/GOAL.md` and `.orchestra/STATE.md` if present, or ask the user to state the target in one sentence before proceeding.

## Protocol

1. Invoke `@goal` and `@business-analyst` to frame the problem, target users, constraints, and non-goals.
2. Apply `superpowers/brainstorming` to generate 2–4 distinct architectural/product options with explicit pros, cons, and cost/complexity trade-offs.
3. Select the winning approach with user confirmation, then hand off to `/plan-project` (`@project-manager`).

## Handoff & Persistence

Record completed phase outcomes, exact verification commands run, and next steps in `.orchestra/HANDOFFS.md` and `.orchestra/STATE.md`.
