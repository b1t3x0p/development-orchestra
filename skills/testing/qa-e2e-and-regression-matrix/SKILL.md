---
name: qa-e2e-and-regression-matrix
description: >-
  Use this skill when building test plans, unit/integration/E2E suites with
  Playwright or Cypress, cross-browser checks, and regression sign-off reports.
---

# QA, E2E & Regression Verification Matrix

> **Category:** `testing` | **Origin:** Custom (Development Orchestra, MIT)
> **Complements:** `obra/superpowers/test-driven-development`, `obra/superpowers/verification-before-completion`, `anthropics/webapp-testing`

## Activation Conditions

Activate during `/test-application`, `/debug-application`, or any PR/release verification gate.

## Tool Requirements

- `run_command`, `read_file`, `write_file`, Playwright MCP / `playwright` CLI, Chrome DevTools MCP

## Step-by-Step Methodology

1. **Traceability Matrix:** Map every `AC-*` in `.orchestra/GOAL.md` to at least one automated test (unit, integration, or E2E).
2. **Test Pyramid Execution:**
   - **Unit:** Pure domain logic, edge cases, error paths (`vitest`, `jest`, `pytest`, `go test`).
   - **Integration:** Real DB transactions, API status codes, auth rejection (`401`/`403`), webhook signature failures.
   - **E2E (Playwright):** Critical user journeys using accessible locators (`getByRole`, `getByLabel`), zero console/page errors, zero failed 5xx requests, horizontal overflow `<= 1px` across `1440px`, `1280px`, `768px`, `390px`, and `320px`, explicit mid-track sticky scroll checkpoints (`scrollToTrackFraction(page, selector, fraction)` with `behavior: 'instant'` + `page.mouse.move()` / `page.mouse.wheel()` before clicks so `locator.click()` doesn't undo sticky scrub positions), `prefers-reduced-motion: reduce`, WebGL-disabled (`html.no-webgl`) fallback verification, initial bundle gzip check (`<= 200 KB`), SSIM parity check (`python3 tools/visual_diff.py`), and direct PNG visual inspection.
3. **Bug Reproduction -> Regression Lock:** On failure, capture minimal reproducer, fix root cause, and keep the regression test permanently.
4. **Empirical Reporting:** Record exact command, pass/fail/skip counts, and failure traces.

## Output Expectations

Deliver `QA_REPORT.md` with traceability table, exact commands run, and observed pass/fail counts.

## Safety Rules

- NEVER report tests as passing without running them after the final edit. Never weaken assertions or skip failing tests to force green CI.
