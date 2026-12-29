---
description: "Systematic root-cause debugging with minimal reproduction and permanent regression tests."
---

# /debug-application

> **Workflow:** `/debug-application` | **Primary Specialists:** `@debugging-engineer`, `@regression-tester`, `@qa-tester`

## Input

Target / Task Description: **`{{input}}`**

If `{{input}}` is empty, inspect `.orchestra/GOAL.md` and `.orchestra/STATE.md` if present, or ask the user to state the target in one sentence before proceeding.

## Protocol

1. `@debugging-engineer` reproduces the failure deterministically and isolates the failing boundary using `superpowers/systematic-debugging`.
2. Write a failing regression test first (`@regression-tester`), apply the minimal root-cause fix, and verify the entire test suite passes.

## Handoff & Persistence

Record completed phase outcomes, exact verification commands run, and next steps in `.orchestra/HANDOFFS.md` and `.orchestra/STATE.md`.
