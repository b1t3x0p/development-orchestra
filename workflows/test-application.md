---
description: "Execute full unit, integration, E2E (Playwright/Cypress), and cross-browser regression verification."
---

# /test-application

> **Workflow:** `/test-application` | **Primary Specialists:** `@qa-tester`, `@test-automation-engineer`, `@playwright-specialist`, `@unit-test-engineer`, `@integration-tester`, `@e2e-tester`, `@cross-browser-tester`

## Input

Target / Task Description: **`{{input}}`**

If `{{input}}` is empty, inspect `.orchestra/GOAL.md` and `.orchestra/STATE.md` if present, or ask the user to state the target in one sentence before proceeding.

## Protocol

1. `@qa-tester` builds requirement-to-test traceability against `.orchestra/GOAL.md`.
2. Run unit (`@unit-test-engineer`), integration (`@integration-tester`), and Playwright E2E (`@playwright-specialist` / `@e2e-tester`) suites.
3. Record exact commands, exit codes, and observed pass/fail counts in `QA_REPORT.md`.

## Handoff & Persistence

Record completed phase outcomes, exact verification commands run, and next steps in `.orchestra/HANDOFFS.md` and `.orchestra/STATE.md`.
